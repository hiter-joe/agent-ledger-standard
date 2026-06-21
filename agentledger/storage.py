"""Storage backends for ALS events."""

from __future__ import annotations

import json
import sqlite3
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional


class SQLiteStorage:
    """Persist ALS events in a local SQLite database."""

    def __init__(self, path: str = "agentledger.db") -> None:
        self.path = Path(path)
        self._initialize()

    def _initialize(self) -> None:
        with sqlite3.connect(self.path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS als_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id TEXT NOT NULL UNIQUE,
                    event_type TEXT NOT NULL,
                    occurred_at TEXT NOT NULL,
                    payload TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def store(self, event: Dict[str, Any]) -> None:
        with sqlite3.connect(self.path) as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO als_events (event_id, event_type, occurred_at, payload)
                VALUES (?, ?, ?, ?)
                """,
                (
                    event["event_id"],
                    event["event_type"],
                    event["occurred_at"],
                    json.dumps(event, sort_keys=True),
                ),
            )
            conn.commit()

    def list_events(self) -> List[Dict[str, Any]]:
        with sqlite3.connect(self.path) as conn:
            rows = conn.execute("SELECT payload FROM als_events ORDER BY id ASC").fetchall()
        return [json.loads(row[0]) for row in rows]


class RestStorage:
    """POST ALS events to a remote HTTP endpoint."""

    def __init__(self, endpoint: str, timeout: float = 5.0) -> None:
        self.endpoint = endpoint
        self.timeout = timeout

    def store(self, event: Dict[str, Any]) -> None:
        body = json.dumps(event).encode("utf-8")
        request = urllib.request.Request(
            self.endpoint,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=self.timeout):
            return


class MemoryStorage:
    """Hold ALS events in memory for tests and streaming use cases."""

    def __init__(self) -> None:
        self.events: List[Dict[str, Any]] = []

    def store(self, event: Dict[str, Any]) -> None:
        self.events.append(event)

    def list_events(self) -> List[Dict[str, Any]]:
        return list(self.events)

