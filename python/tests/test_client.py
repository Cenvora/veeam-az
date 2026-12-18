"""The Python wrapper against a stdlib mock of the VBAZ REST API."""

from __future__ import annotations

import importlib
import json
import threading
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, ClassVar
from urllib.parse import parse_qs, urlparse

import pytest
import veeam_az
from veeam_az import ApiError, ArgumentError, SessionError, VeeamClient, models

SA = "00000000-0000-0000-0000-0000000000aa"
POLICIES = [
    {"id": f"00000000-0000-0000-0000-00000000000{i}", "name": f"policy {i}", "serviceAccountId": SA} for i in range(5)
]
POLICY_PATH = "/api/v8/policies/virtualMachines"
MISSING = "00000000-0000-0000-0000-0000000000ff"
REVOKED = "00000000-0000-0000-0000-0000000000ee"  # the mock answers 401 even after a fresh login
BROKEN = "00000000-0000-0000-0000-0000000000dd"
UNHEALTHY = {"title": "Service Unavailable", "status": 503, "checks": {"db": "Unhealthy"}}


def problem(status: int, title: str, detail: str, code: str) -> dict:
    return {"title": title, "status": status, "detail": detail, "extensions": {"errorCode": code}}


class Handler(BaseHTTPRequestHandler):
    log: ClassVar[list[tuple[str, str, dict, str]]] = []

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002  # keep pytest output quiet
        pass

    def _send(self, status: int, body: object | None = None) -> None:
        data = b"" if body is None else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode()
        self.log.append(("POST", self.path, dict(self.headers), body))
        if self.path == "/api/oauth2/token":
            self._send(200, {"access_token": "t1", "refresh_token": "r1", "expires_in": 3600})
        elif self.path == POLICY_PATH:
            self._send(201, {"id": POLICIES[0]["id"], **json.loads(body)})
        else:
            self._send(404, problem(404, "Not Found", "no route", "NotFound"))

    def do_DELETE(self) -> None:
        self.log.append(("DELETE", self.path, dict(self.headers), ""))
        self._send(204 if self.path == "/api/oauth2/token" else 404)

    def do_GET(self) -> None:
        url = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        self.log.append(("GET", self.path, dict(self.headers), ""))
        if url.path == "/api/v8/system/about":
            self._send(401, problem(401, "Unauthorized", "no token", "Unauthorized"))  # served, needs a token
        elif url.path == f"{POLICY_PATH}/{REVOKED}":
            self._send(401, problem(401, "Unauthorized", "session revoked", "Unauthorized"))
        elif url.path == f"{POLICY_PATH}/{BROKEN}":
            self._send(503, UNHEALTHY)
        elif url.path == POLICY_PATH:
            offset, limit = int(q.get("Offset", 0)), min(int(q.get("Limit", 200)), 2)  # server caps pages at 2
            page = POLICIES[offset : offset + limit]
            self._send(200, {"offset": offset, "limit": limit, "totalCount": len(POLICIES), "results": page})
        elif url.path.startswith(f"{POLICY_PATH}/"):
            policy_id = url.path.rsplit("/", 1)[1]
            policy = next((p for p in POLICIES if p["id"] == policy_id), None)
            if policy:
                self._send(200, policy)
            else:
                self._send(404, problem(404, "Not Found", f"policy {policy_id} not found", "NotFound"))
        else:
            self._send(404, problem(404, "Not Found", "no route", "NotFound"))


@pytest.fixture
def server():
    Handler.log = []
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_port}"
    httpd.shutdown()


async def connect(url: str, version: str = "8") -> VeeamClient:
    return await VeeamClient(url, version, username="svc", password="pw").connect()


def test_module_metadata():
    assert set(veeam_az.KNOWN_VERSIONS) >= {"v8", "v9"}
    assert "policy_get_policies_all" in dir(VeeamClient("vaz", username="u", password="p"))
    with pytest.raises(ValueError, match="7"):
        VeeamClient("vaz", "7", username="u", password="p")


def test_0x_constructor_signature():
    # 0.x: (host, api_version, verify_ssl, username, password, token, timeout)
    client = VeeamClient("vaz", "8.1", False, "u", "p", None, 12.0)
    assert client.api_version == "8"
    assert client.timeout == 12.0
    assert VeeamClient("vaz", "v9.0", username="u", password="p").api_version == "9"
    with pytest.raises(ValueError, match="either 'token' or both"):
        VeeamClient("vaz", "8", username="u")
    assert veeam_az.VeeamAuthenticationError is veeam_az.AuthError
    from veeam_az.client import VeeamAuthenticationError

    assert issubclass(VeeamAuthenticationError, PermissionError)


@pytest.mark.parametrize(
    ("host", "want"),
    [
        ("vaz.example.com", "https://vaz.example.com"),
        ("vaz.example.com/", "https://vaz.example.com"),
        ("http://vaz:8443/api/v8", "http://vaz:8443"),
        ("https://vaz/API/v8.1/", "https://vaz"),
        ("https://vaz/api", "https://vaz"),
        ("fe80::1", "https://[fe80::1]"),
        ("[fe80::1]", "https://[fe80::1]"),
    ],
)
def test_0x_host_normalization(host: str, want: str):
    assert VeeamClient(host, "8", username="u", password="p").host == want


def test_0x_versions_module():
    from veeam_az.versions import VERSION_ALIASES, VERSION_TO_PACKAGE, resolve_api_version

    assert VERSION_TO_PACKAGE == {"8": "veeam_az.v8", "9": "veeam_az.v9"}
    assert VERSION_ALIASES["8.1"] == "8"
    assert [resolve_api_version(v) for v in ("8", "v8", "8.0", "8.1", "9", "9.0")] == ["8", "8", "8", "8", "9", "9"]
    with pytest.raises(ValueError, match="Unsupported API version"):
        resolve_api_version("10")


def test_0x_discovery_names():
    from veeam_az.discovery import newest_first, probe_url

    assert newest_first(["8", "9"]) == ["9", "8"]
    assert probe_url("https://vaz", "9") == "https://vaz/api/v9/system/about"


async def test_token_skips_the_password_grant(server):
    vaz = await VeeamClient(server, "8", token="given").connect()
    policy = await vaz.policy_get_policy(POLICIES[1]["id"])
    assert policy.name == "policy 1"
    assert [e[1] for e in Handler.log] == [f"{POLICY_PATH}/{POLICIES[1]['id']}"]
    assert Handler.log[0][2]["authorization"] == "Bearer given"


def test_supports_tracks_operations_and_parameters():
    assert veeam_az.supports("8", "policy_get_policies", "policy_name")
    assert veeam_az.supports("v9", "Policy_GetPolicies", "PolicyName")
    assert not veeam_az.supports("v7", "policy_get_policies")
    assert not veeam_az.supports("v9", "policy_get_policies", "nope")
    assert veeam_az.supports("v9", "policy_create_policy", "body")
    assert not veeam_az.supports("v9", "policy_get_policy", "body")
    assert not veeam_az.supports("v9", "no_such_operation")
    # A server newer than the newest spec keeps what that spec had.
    assert veeam_az.supports("v10", "policy_get_policies", "limit")
    assert not veeam_az.supports("latest", "policy_get_policies")


async def test_login_is_a_form_password_grant(server):
    await connect(server)
    method, path, headers, body = Handler.log[0]
    assert (method, path) == ("POST", "/api/oauth2/token")
    assert headers["content-type"].startswith("application/x-www-form-urlencoded")
    assert parse_qs(body) == {"grant_type": ["password"], "username": ["svc"], "password": ["pw"]}


async def test_snake_case_methods_and_positional_path_param(server):
    vaz = await connect(server)
    assert vaz.api_version == "8"
    policy = await vaz.policy_get_policy(POLICIES[2]["id"])
    assert isinstance(policy, models.Policy)
    assert policy.id == uuid.UUID(POLICIES[2]["id"])
    assert policy.service_account_id == uuid.UUID(SA)
    assert policy.to_dict() == POLICIES[2]
    method, path, headers, _ = Handler.log[-1]
    assert (method, path) == ("GET", f"{POLICY_PATH}/{POLICIES[2]['id']}")
    assert headers["authorization"] == "Bearer t1"


async def test_all_variant_follows_pagination(server):
    vaz = await connect(server)
    policies = await vaz.policy_get_policies_all(policy_name="nightly")
    assert all(isinstance(p, models.Policy) for p in policies)
    assert [p.to_dict() for p in policies] == POLICIES
    first = parse_qs(urlparse(Handler.log[1][1]).query)
    assert first["PolicyName"] == ["nightly"]
    assert first["Offset"] == ["0"]
    assert len([e for e in Handler.log if e[1].startswith(f"{POLICY_PATH}?")]) == 3


async def test_body_keyword(server):
    vaz = await connect(server)
    new = models.NewPolicyFromClient.from_dict({"name": "nightly", "regions": [{"regionId": "eastus"}]})
    created = await vaz.policy_create_policy(body=new)
    assert isinstance(created, models.Policy)
    assert created.name == "nightly"
    assert created.to_dict()["regions"] == [{"regionId": "eastus"}]
    raw = await vaz.call_raw("policy_create_policy", body={"name": "raw"})
    assert raw["name"] == "raw"
    assert Handler.log[-1][:2] == ("POST", POLICY_PATH)


async def test_api_error_carries_status_and_code(server):
    vaz = await connect(server)
    with pytest.raises(ApiError) as exc:
        await vaz.policy_get_policy(MISSING)
    assert exc.value.status == 404
    assert exc.value.code == "NotFound"
    assert MISSING in str(exc.value)
    assert exc.value.message == f"policy {MISSING} not found"
    assert exc.value.body == problem(404, "Not Found", f"policy {MISSING} not found", "NotFound")


async def test_api_error_keeps_json_body(server):
    vaz = await connect(server)
    with pytest.raises(ApiError) as exc:
        await vaz.policy_get_policy(BROKEN)
    assert exc.value.status == 503
    assert exc.value.message == "Service Unavailable"
    assert exc.value.body == UNHEALTHY


async def test_argument_errors(server):
    vaz = await connect(server)
    calls = len(Handler.log)
    with pytest.raises(ArgumentError):
        await vaz.policy_get_policy()  # ty: ignore[missing-argument]
    with pytest.raises(ArgumentError):
        await vaz.policy_get_policy("a", "b")  # ty: ignore[too-many-positional-arguments]
    with pytest.raises(ArgumentError):
        await vaz.policy_get_policies(organization_id="o")  # ty: ignore[unknown-argument]
    assert len(Handler.log) == calls  # refused before any request
    with pytest.raises(AttributeError):
        vaz.not_an_operation  # noqa: B018


async def test_context_manager_logs_out(server):
    async with await connect(server) as vaz:
        await vaz.policy_get_policy(POLICIES[0]["id"])
    method, path, headers, _ = Handler.log[-1]
    assert (method, path) == ("DELETE", "/api/oauth2/token")
    assert headers["authorization"] == "Bearer t1"


async def test_detect_api_version(server):
    assert await veeam_az.detect_api_version(server) == "8"
    # Nothing listening: None, not an error.
    assert await veeam_az.detect_api_version("http://127.0.0.1:9", timeout=2) is None
    with pytest.raises(ArgumentError):
        await veeam_az.detect_api_version("ftp://vaz")


async def test_detect_rest_api_none_and_endpoint_shape():
    assert veeam_az.DEFAULT_PORTS == (443,)
    assert await veeam_az.detect_rest_api("127.0.0.1", ports=[9], timeout=2) is None
    ep = veeam_az.RestApiEndpoint(443, "9")
    assert ep.base_url_suffix == ":443" and ep.port == 443
    with pytest.raises(ArgumentError):
        await veeam_az.detect_rest_api("vaz/x")


async def test_connect_detects_version(server):
    async with VeeamClient(server, username="svc", password="pw", timeout=5.5) as vaz:
        await vaz.connect()
        assert vaz.api_version == "8"


async def test_second_401_is_session_error(server):
    vaz = await connect(server)
    with pytest.raises(SessionError) as exc:
        await vaz.policy_get_policy(REVOKED)
    assert isinstance(exc.value, PermissionError)
    assert exc.value.status == 401
    assert issubclass(veeam_az.AuthError, PermissionError)


def test_0x_import_paths():
    # Served by a meta-path finder, so type checkers cannot see them: import by name.
    for v in ("veeam_az.v8", "veeam_az.v9"):
        policies = importlib.import_module(f"{v}.api.policy").policy_get_policies
        assert importlib.import_module(f"{v}.models").Policy is models.Policy
        assert importlib.import_module(f"{v}.models.policy").Policy is models.Policy
        assert importlib.import_module(f"{v}.models").JobStatus.SUCCESS is models.JobStatus.SUCCESS
        assert issubclass(importlib.import_module(f"{v}.errors").UnexpectedStatus, veeam_az.ApiError)
        assert callable(policies.asyncio)
