"""Minimal hosted HTTP API for Agent Blame."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict, List
from urllib.parse import parse_qs, urlparse

from .service import AgentBlameService


class AgentBlameHandler(BaseHTTPRequestHandler):
    service: AgentBlameService

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        try:
            if parsed.path == "/healthz":
                self._json(200, {"status": "ok"})
            elif parsed.path == "/v1/events/search":
                self._json(
                    200,
                    self.service.search_events(
                        q=_one(query, "q"),
                        event_type=_one(query, "event_type"),
                        subject_id=_one(query, "subject_id"),
                        agent_id=_one(query, "agent_id"),
                        limit=int(_one(query, "limit", "100")),
                    ),
                )
            elif parsed.path == "/v1/timeline":
                self._json(
                    200,
                    self.service.get_timeline(
                        agent_id=_one(query, "agent_id"),
                        task_id=_one(query, "task_id"),
                        session_id=_one(query, "session_id"),
                        limit=int(_one(query, "limit", "500")),
                    ),
                )
            elif parsed.path == "/v1/resources/modifications":
                self._json(
                    200,
                    self.service.get_resource_modifications(
                        resource_id=_one(query, "resource_id"),
                        action_id=_one(query, "action_id"),
                    ),
                )
            elif parsed.path == "/v1/approvals/history":
                subject_id = _one(query, "subject_id")
                if not subject_id:
                    self._json(400, {"error": "subject_id is required"})
                    return
                self._json(200, self.service.get_approval_history(subject_id=subject_id))
            elif parsed.path == "/v1/otel/export":
                task_id = _one(query, "task_id")
                if not task_id:
                    self._json(400, {"error": "task_id is required"})
                    return
                self._json(200, self.service.export_otel(task_id=task_id))
            else:
                self._json(404, {"error": "not_found"})
        except Exception as exc:  # pragma: no cover - defensive API boundary
            self._json(500, {"error": str(exc)})

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path != "/v1/events":
            self._json(404, {"error": "not_found"})
            return
        try:
            body = self.rfile.read(int(self.headers.get("Content-Length", "0")))
            payload = json.loads(body.decode("utf-8")) if body else {}
            events = _extract_events(payload)
            self._json(202, self.service.ingest_events(events))
        except Exception as exc:  # pragma: no cover - defensive API boundary
            self._json(400, {"error": str(exc)})

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A003
        return

    def _json(self, status: int, payload: Dict[str, Any]) -> None:
        body = json.dumps(payload, sort_keys=True).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_server(host: str = "127.0.0.1", port: int = 8091, db_path: str = "agent_blame.db") -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((host, port), AgentBlameHandler)
    AgentBlameHandler.service = AgentBlameService(db_path)
    return server


def _extract_events(payload: Dict[str, Any]) -> List[Dict[str, Any]]:
    if isinstance(payload, list):
        return payload
    if "events" in payload and isinstance(payload["events"], list):
        return payload["events"]
    if isinstance(payload, dict):
        return [payload]
    raise ValueError("payload must be an ALS event or an events array")


def _one(query: Dict[str, List[str]], name: str, default: str | None = None) -> str | None:
    values = query.get(name)
    if values:
        return values[0]
    return default

