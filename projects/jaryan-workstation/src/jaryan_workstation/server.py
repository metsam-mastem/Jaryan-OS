from __future__ import annotations

import ipaddress
import json
import os
import re
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, urlsplit

from .policy import POLICY_VERSION, evaluate_process_request
from .process_adapter import execute as execute_process, list_commands
from .outcomes import find_outcome, list_outcomes

MAX_BODY_BYTES = 8192
SLUG_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,46}[a-z0-9])?$")


def _json_bytes(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def _slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")
    if not slug or len(slug) > 48 or not SLUG_RE.fullmatch(slug):
        raise ValueError("Workspace name must produce a 1-48 character lowercase slug.")
    return slug


def create_server(data_dir: Path, host: str = "127.0.0.1", port: int = 8765) -> ThreadingHTTPServer:
    try:
        address = ipaddress.ip_address(host)
    except ValueError as exc:
        raise ValueError("Bind address must be an explicit loopback IP address.") from exc
    if not address.is_loopback:
        raise ValueError("JARYAN Workstation MVP may bind to loopback addresses only.")

    root = Path(data_dir).expanduser().resolve()
    workspaces = root / "workspaces"
    workspaces.mkdir(parents=True, exist_ok=True)
    requests_dir = root / "requests"
    requests_dir.mkdir(mode=0o700, parents=True, exist_ok=True)

    class Handler(BaseHTTPRequestHandler):
        server_version = "JARYAN-Workstation/0.1"
        sys_version = ""

        def log_message(self, fmt: str, *args: object) -> None:
            print(f"[jaryan] {self.client_address[0]} {self.command} {self.path.split('?')[0]} {args[1] if len(args) > 1 else ''}")

        def _send(self, status: int, payload: object, content_type: str = "application/json; charset=utf-8") -> None:
            body = _json_bytes(payload) if content_type.startswith("application/json") else payload
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'unsafe-inline'; connect-src 'self'; object-src 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(body)

        def _host_allowed(self) -> bool:
            host_header = self.headers.get("Host", "").split(":", 1)[0].strip("[]").lower()
            return host_header in {"127.0.0.1", "localhost", "::1"}

        def _origin_allowed(self) -> bool:
            origin = self.headers.get("Origin")
            if origin is None:
                return True
            try:
                parsed = urlsplit(origin)
                host_header = self.headers.get("Host", "").lower()
                return (
                    parsed.scheme == "http"
                    and parsed.netloc.lower() == host_header
                    and parsed.path in {"", "/"}
                    and not parsed.query
                    and not parsed.fragment
                    and parsed.username is None
                    and parsed.password is None
                )
            except ValueError:
                return False

        def _read_json(self) -> dict:
            if self.headers.get_content_type() != "application/json":
                raise TypeError("Content-Type must be application/json.")
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError as exc:
                raise ValueError("Invalid Content-Length.") from exc
            if length < 1:
                raise ValueError("Request body is required.")
            if length > MAX_BODY_BYTES:
                raise OverflowError("Request body exceeds 8192 bytes.")
            try:
                value = json.loads(self.rfile.read(length))
            except (json.JSONDecodeError, UnicodeDecodeError) as exc:
                raise ValueError("Malformed JSON body.") from exc
            if not isinstance(value, dict):
                raise ValueError("JSON body must be an object.")
            return value

        def _audit(self, record: dict) -> None:
            audit_dir = root / "audit"
            audit_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
            audit_path = audit_dir / "invocations.jsonl"
            line = _json_bytes(record) + b"\n"
            descriptor = os.open(audit_path, os.O_APPEND | os.O_CREAT | os.O_WRONLY, 0o600)
            try:
                os.write(descriptor, line)
            finally:
                os.close(descriptor)

        def _audit_request(self, record: dict) -> None:
            audit_dir = root / "audit"
            audit_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
            audit_path = audit_dir / "requests.jsonl"
            line = _json_bytes(record) + b"\n"
            descriptor = os.open(audit_path, os.O_APPEND | os.O_CREAT | os.O_WRONLY, 0o600)
            try:
                os.write(descriptor, line)
            finally:
                os.close(descriptor)

        def do_GET(self) -> None:
            if not self._host_allowed():
                self._send(403, {"error": {"code": "HOST_REJECTED", "message": "Host header is not allowed."}})
                return
            route = urlparse(self.path).path
            if route == "/api/v1/health":
                self._send(200, {"product": "JARYAN Workstation", "version": "0.2.0", "status": "LOCAL_RUNTIME_READY", "api_version": "v1"})
            elif route == "/api/v1/workspaces":
                items = []
                for item in sorted(workspaces.iterdir()):
                    manifest = item / "workspace.json"
                    if item.is_dir() and manifest.is_file():
                        try:
                            items.append(json.loads(manifest.read_text(encoding="utf-8")))
                        except (OSError, json.JSONDecodeError):
                            continue
                self._send(200, {"items": items, "count": len(items)})
            elif route == "/api/v1/outcomes":
                items = list_outcomes()
                self._send(200, {"items": items, "count": len(items)})
            elif route == "/api/v1/requests":
                items = []
                for item in requests_dir.glob("*.json"):
                    try:
                        items.append(json.loads(item.read_text(encoding="utf-8")))
                    except (OSError, json.JSONDecodeError):
                        continue
                items.sort(key=lambda item: item.get("created_at", ""), reverse=True)
                self._send(200, {"items": items[:100], "count": min(len(items), 100)})
            elif route == "/api/v1/processes/commands":
                self._send(200, {"policy_version": POLICY_VERSION, "items": list_commands()})
            elif route in {"/", "/ui"}:
                ui = Path(__file__).resolve().parent / "web" / "index.html"
                if ui.is_file():
                    self._send(200, ui.read_bytes(), "text/html; charset=utf-8")
                else:
                    self._send(404, {"error": {"code": "UI_NOT_FOUND", "message": "Web UI asset is missing."}})
            elif route == "/app.js":
                script = Path(__file__).resolve().parent / "web" / "app.js"
                if script.is_file():
                    self._send(200, script.read_bytes(), "application/javascript; charset=utf-8")
                else:
                    self._send(404, {"error": {"code": "ASSET_NOT_FOUND", "message": "Web script is missing."}})
            else:
                self._send(404, {"error": {"code": "NOT_FOUND", "message": "Route not found."}})

        def do_POST(self) -> None:
            if not self._host_allowed():
                self._send(403, {"error": {"code": "HOST_REJECTED", "message": "Host header is not allowed."}})
                return
            if not self._origin_allowed():
                self._send(403, {"error": {"code": "ORIGIN_REJECTED", "message": "Cross-origin requests are not allowed."}})
                return

            route = urlparse(self.path).path
            if route not in {"/api/v1/workspaces", "/api/v1/processes/execute", "/api/v1/requests"}:
                self._send(404, {"error": {"code": "NOT_FOUND", "message": "Route not found."}})
                return
            try:
                payload = self._read_json()
            except TypeError as exc:
                self._send(415, {"error": {"code": "UNSUPPORTED_MEDIA_TYPE", "message": str(exc)}})
                return
            except OverflowError as exc:
                self._send(413, {"error": {"code": "BODY_TOO_LARGE", "message": str(exc)}})
                return
            except ValueError as exc:
                self._send(400, {"error": {"code": "INVALID_REQUEST", "message": str(exc)}})
                return

            if route == "/api/v1/requests":
                if set(payload) - {"intent", "outcome_id", "workspace_slug"}:
                    self._send(400, {"error": {"code": "INVALID_REQUEST", "message": "Only intent, outcome_id and workspace_slug are accepted."}})
                    return

                intent = payload.get("intent")
                if not isinstance(intent, str) or not intent.strip():
                    self._send(400, {"error": {"code": "INVALID_INTENT", "message": "Intent must be a non-empty string."}})
                    return
                if len(intent.strip()) > 2000:
                    self._send(400, {"error": {"code": "INVALID_INTENT", "message": "Intent must not exceed 2000 characters."}})
                    return

                outcome_id = payload.get("outcome_id")
                if outcome_id is not None:
                    if not isinstance(outcome_id, str) or find_outcome(outcome_id) is None:
                        self._send(400, {"error": {"code": "UNKNOWN_OUTCOME", "message": "Outcome is not registered in the local catalog."}})
                        return

                workspace_slug = payload.get("workspace_slug")
                if workspace_slug is not None:
                    if not isinstance(workspace_slug, str) or not SLUG_RE.fullmatch(workspace_slug):
                        self._send(400, {"error": {"code": "INVALID_WORKSPACE", "message": "Workspace reference must be a valid workspace slug."}})
                        return
                    workspace_path = (workspaces / workspace_slug).resolve()
                    if workspace_path.parent != workspaces.resolve() or not (workspace_path / "workspace.json").is_file():
                        self._send(404, {"error": {"code": "UNKNOWN_WORKSPACE", "message": "Workspace was not found."}})
                        return

                request_id = str(uuid.uuid4())
                created_at = datetime.now(timezone.utc).isoformat()
                record = {
                    "schema_version": "1.0.0",
                    "id": request_id,
                    "intent": intent.strip(),
                    "outcome_id": outcome_id,
                    "workspace_slug": workspace_slug,
                    "status": "CAPTURED",
                    "execution_state": "NOT_STARTED",
                    "created_at": created_at,
                }
                request_path = requests_dir / (request_id + ".json")
                descriptor = os.open(request_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
                try:
                    os.write(descriptor, json.dumps(record, ensure_ascii=False, indent=2).encode("utf-8") + b"\n")
                finally:
                    os.close(descriptor)
                self._audit_request({
                    "event": "INTENT_CAPTURED",
                    "request_id": request_id,
                    "outcome_id": outcome_id,
                    "workspace_slug": workspace_slug,
                    "timestamp": created_at,
                    "peer": self.client_address[0],
                })
                self._send(201, record)
                return

            if route == "/api/v1/processes/execute":
                if set(payload) != {"command_id"}:
                    self._send(400, {"error": {"code": "INVALID_REQUEST", "message": "Only command_id is accepted."}})
                    return
                command_id = payload["command_id"]
                decision = evaluate_process_request(command_id)
                invocation_id = str(uuid.uuid4())
                if not decision.allowed:
                    self._audit({
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                        "invocation_id": invocation_id,
                        "command_id": command_id if isinstance(command_id, str) else None,
                        "decision": decision.decision,
                        "policy_version": decision.policy_version,
                        "status": "BLOCKED",
                        "peer": self.client_address[0],
                    })
                    self._send(403, {"error": {"code": "POLICY_DENIED", "message": decision.reason}})
                    return

                result = execute_process(command_id, root)
                self._audit({
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "invocation_id": invocation_id,
                    "command_id": command_id,
                    "decision": decision.decision,
                    "policy_version": decision.policy_version,
                    "status": result.status,
                    "return_code": result.return_code,
                    "duration_ms": result.duration_ms,
                    "peer": self.client_address[0],
                })
                self._send(200, {
                    "invocation_id": invocation_id,
                    "command_id": result.command_id,
                    "status": result.status,
                    "return_code": result.return_code,
                    "stdout": result.stdout,
                    "stderr": result.stderr,
                    "duration_ms": result.duration_ms,
                    "policy_version": decision.policy_version,
                })
                return

            name = payload.get("name")
            if not isinstance(name, str) or not name.strip() or len(name) > 100:
                self._send(400, {"error": {"code": "INVALID_NAME", "message": "Name must be a non-empty string of at most 100 characters."}})
                return
            if "/" in name or "\\" in name or ".." in name:
                self._send(400, {"error": {"code": "INVALID_NAME", "message": "Path separators and traversal tokens are not allowed."}})
                return
            try:
                slug = _slugify(name)
            except ValueError as exc:
                self._send(400, {"error": {"code": "INVALID_NAME", "message": str(exc)}})
                return
            target = (workspaces / slug).resolve()
            if target.parent != workspaces.resolve():
                self._send(400, {"error": {"code": "INVALID_PATH", "message": "Workspace path is outside the workspace root."}})
                return
            if target.exists():
                self._send(409, {"error": {"code": "WORKSPACE_EXISTS", "message": "Workspace already exists."}})
                return
            target.mkdir(mode=0o700)
            record = {"id": slug, "name": name.strip(), "slug": slug, "created_at": datetime.now(timezone.utc).isoformat(), "schema_version": "1.0"}
            (target / "workspace.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            self._send(201, record)

        def do_OPTIONS(self) -> None:
            self._send(405, {"error": {"code": "METHOD_NOT_ALLOWED", "message": "CORS is not enabled."}})

    return ThreadingHTTPServer((host, port), Handler)
