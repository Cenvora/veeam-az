"""The Python wrapper against a stdlib mock of the VBAZ REST API."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, ClassVar, cast
from urllib.parse import parse_qs, urlparse

import pytest
import veeam_az
from veeam_az import ApiError, ArgumentError, SessionError, VeeamClient
from veeam_az.models import NewPolicyFromClient

POLICIES = [{"id": f"p{i}", "name": f"policy {i}"} for i in range(5)]
POLICY_PATH = "/api/v8/policies/virtualMachines"


def problem(status: int, title: str, detail: str, code: str) -> dict:
    return {"title": title, "status": status, "detail": detail, "extensions": {"errorCode": code}}


class Handler(BaseHTTPRequestHandler):
    log: ClassVar[list[tuple[str, str, dict]]] = []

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
        self.log.append(("POST", self.path, dict(self.headers)))
        if self.path == "/api/oauth2/token":
            self._send(200, {"access_token": "t1", "refresh_token": "r1", "expires_in": 3600})
        elif self.path == POLICY_PATH:
            self._send(201, {"id": "new", **json.loads(body)})
        else:
            self._send(404, problem(404, "Not Found", "no route", "NotFound"))

    def do_DELETE(self) -> None:
        self.log.append(("DELETE", self.path, dict(self.headers)))
        self._send(204 if self.path == "/api/oauth2/token" else 404)

    def do_GET(self) -> None:
        url = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        self.log.append(("GET", self.path, dict(self.headers)))
        if url.path == "/api/v8/system/about":
            self._send(401, problem(401, "Unauthorized", "no token", "Unauthorized"))  # served, needs a token
        elif url.path == f"{POLICY_PATH}/revoked":
            self._send(401, problem(401, "Unauthorized", "session revoked", "Unauthorized"))
        elif url.path == f"{POLICY_PATH}/broken":
            self._send(503, {"title": "Service Unavailable", "status": 503, "checks": {"db": "Unhealthy"}})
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


async def connect(url: str, version: str = "v8") -> VeeamClient:
    return await VeeamClient.connect(url, "svc", "pw", api_version=version)


def test_module_metadata():
    assert "v8" in veeam_az.KNOWN_VERSIONS and "v9" in veeam_az.KNOWN_VERSIONS
    assert "policy_get_policies_all" in dir(VeeamClient.__new__(VeeamClient))


def test_supports_tracks_operations_and_parameters():
    assert veeam_az.supports("v8", "policy_get_policies", "policy_name")
    assert veeam_az.supports("v9", "Policy_GetPolicies", "PolicyName")
    assert not veeam_az.supports("v7", "policy_get_policies")
    assert not veeam_az.supports("v9", "policy_get_policies", "nope")
    assert veeam_az.supports("v9", "policy_create_policy", "body")
    assert not veeam_az.supports("v9", "policy_get_policy", "body")
    assert not veeam_az.supports("v9", "no_such_operation")


async def test_snake_case_methods_and_positional_path_param(server):
    vaz = await connect(server)
    assert vaz.api_version == "v8"
    policy = await vaz.policy_get_policy("p2")
    assert policy == {"id": "p2", "name": "policy 2"}
    method, path, headers = Handler.log[-1]
    assert (method, path) == ("GET", f"{POLICY_PATH}/p2")
    assert headers["authorization"] == "Bearer t1"


async def test_all_variant_follows_pagination(server):
    vaz = await connect(server)
    policies = await vaz.policy_get_policies_all(policy_name="nightly")
    assert [p["id"] for p in policies] == [p["id"] for p in POLICIES]
    first = parse_qs(urlparse(Handler.log[1][1]).query)
    assert first["PolicyName"] == ["nightly"]
    assert first["Offset"] == ["0"]


async def test_body_keyword(server):
    vaz = await connect(server)
    policy = cast("NewPolicyFromClient", {"name": "nightly", "regions": [{"regionId": "eastus"}]})
    created = await vaz.policy_create_policy(policy)
    assert created == {"id": "new", **policy}
    assert Handler.log[-1][:2] == ("POST", POLICY_PATH)


async def test_api_error_carries_status_and_code(server):
    vaz = await connect(server)
    with pytest.raises(ApiError) as exc:
        await vaz.policy_get_policy("nope")
    assert exc.value.status == 404
    assert exc.value.code == "NotFound"
    assert "nope" in str(exc.value)
    assert exc.value.message == "policy nope not found"
    assert exc.value.body == problem(404, "Not Found", "policy nope not found", "NotFound")


async def test_api_error_keeps_json_body(server):
    vaz = await connect(server)
    with pytest.raises(ApiError) as exc:
        await vaz.policy_get_policy("broken")
    assert exc.value.status == 503
    assert exc.value.message == "Service Unavailable"
    assert exc.value.body == {"title": "Service Unavailable", "status": 503, "checks": {"db": "Unhealthy"}}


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
        await vaz.policy_get_policy("p0")
    method, path, headers = Handler.log[-1]
    assert (method, path) == ("DELETE", "/api/oauth2/token")
    assert headers["authorization"] == "Bearer t1"


async def test_detect_api_version(server):
    assert await veeam_az.detect_api_version(server) == "v8"
    # Nothing listening: None, not an error.
    assert await veeam_az.detect_api_version("http://127.0.0.1:9", timeout=2) is None
    with pytest.raises(ArgumentError):
        await veeam_az.detect_api_version("ftp://vaz")


async def test_detect_rest_api_none_and_endpoint_shape():
    assert veeam_az.DEFAULT_PORTS == (443,)
    assert await veeam_az.detect_rest_api("127.0.0.1", ports=[9], timeout=2) is None
    ep = veeam_az.RestApiEndpoint(443, "v9")
    assert ep.base_url_suffix == ":443" and ep.port == 443
    with pytest.raises(ArgumentError):
        await veeam_az.detect_rest_api("vaz/x")


async def test_connect_detects_version(server):
    async with await VeeamClient.connect(server, "svc", "pw", timeout=5.5) as vaz:
        assert vaz.api_version == "v8"


async def test_second_401_is_session_error(server):
    vaz = await connect(server)
    with pytest.raises(SessionError) as exc:
        await vaz.policy_get_policy("revoked")
    assert isinstance(exc.value, PermissionError)
    assert exc.value.status == 401
    assert issubclass(veeam_az.AuthError, PermissionError)
