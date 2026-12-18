"""Minimal VBAZ REST mock for SDK benchmarks: OAuth2 token, VM policies (Offset/Limit paging), version probe.

Usage: python mock_vbaz.py PORT [POLICIES]
"""

import json
import sys
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(sys.argv[1])
POLICIES = int(sys.argv[2]) if len(sys.argv) > 2 else 200
TENANT = str(uuid.UUID(int=500))
ACCOUNT = str(uuid.UUID(int=999))
HOURS = [0, 6, 12, 18]

POLICY_LIST = [
    {
        "id": str(uuid.UUID(int=i + 1)),
        "name": f"Azure VM Policy {i:03d}",
        "description": "Nightly snapshot and backup of production Azure VMs",
        "priority": i + 1,
        "tenantId": TENANT,
        "serviceAccountId": ACCOUNT,
        "isEnabled": True,
        "isBackupConfigured": True,
        "isArchiveBackupConfigured": False,
        "isScheduleConfigured": True,
        "excludedItemsCount": 0,
        "backupType": "SelectedItems",
        "snapshotStatus": "Success",
        "backupStatus": "Success",
        "archiveStatus": "NeverExecuted",
        "healthCheckStatus": "Success",
        "nextExecutionTime": "2026-12-18T22:00:00.000Z",
        "dailySchedule": {
            "dailyType": "WeekDays",
            "runsPerHour": 1,
            "selectedDays": ["Monday", "Wednesday", "Friday"],
            "snapshotSchedule": {"hours": HOURS, "snapshotsToKeep": 7},
            "backupSchedule": {"hours": HOURS, "targetRepositoryId": ACCOUNT},
        },
        "retrySettings": {"retryCount": 3},
        "_links": {"self": {"href": f"/api/v9/policies/virtualMachines/{uuid.UUID(int=i + 1)}"}},
    }
    for i in range(POLICIES)
]

TOKEN = json.dumps(
    {
        "access_token": "bench-access",
        "token_type": "bearer",
        "refresh_token": "bench-refresh",
        "expires_in": 3600,
        ".issued": "2026-12-18T00:00:00.000+00:00",
        ".expires": "2099-12-18T00:00:00.000+00:00",
        "username": "bench",
        "roleName": "PortalAdmin",
    }
).encode()
NOT_FOUND = b'{"type":"about:blank","title":"Not Found","status":404,"detail":"no route"}'


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format, *args):  # noqa: A002  # quiet
        pass

    def _send(self, code, body=b"", ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _drain(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n:
            self.rfile.read(n)

    def do_POST(self):
        self._drain()
        if urlparse(self.path).path == "/api/oauth2/token":
            return self._send(200, TOKEN)
        self._send(404, NOT_FOUND, "application/problem+json")

    def do_DELETE(self):
        self._drain()
        if urlparse(self.path).path == "/api/oauth2/token":
            return self._send(204)
        self._send(404, NOT_FOUND, "application/problem+json")

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/api/v9/system/about":
            return self._send(401, b'{"title":"Unauthorized","status":401}', "application/problem+json")
        if u.path == "/api/v9/policies/virtualMachines":
            q = {k.lower(): v for k, v in parse_qs(u.query).items()}
            offset = int(q.get("offset", ["0"])[0])
            limit = min(int(q.get("limit", ["200"])[0]), 1000)
            page = POLICY_LIST[offset : offset + limit]
            body = json.dumps({"offset": offset, "limit": limit, "totalCount": POLICIES, "results": page}).encode()
            return self._send(200, body)
        self._send(404, NOT_FOUND, "application/problem+json")


ThreadingHTTPServer.daemon_threads = True
ThreadingHTTPServer.request_queue_size = 256
ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
