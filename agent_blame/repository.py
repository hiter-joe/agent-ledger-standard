"""SQLite-backed storage and query layer for Agent Blame."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from agentledger.schemas import validate_event


class AgentBlameRepository:
    """Store and query ALS events for incident investigation."""

    def __init__(self, path: str = "agent_blame.db") -> None:
        self.path = Path(path)
        self._initialize()

    def _initialize(self) -> None:
        with sqlite3.connect(self.path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS agent_blame_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id TEXT NOT NULL UNIQUE,
                    event_type TEXT NOT NULL,
                    occurred_at TEXT NOT NULL,
                    producer_agent_id TEXT,
                    subject_type TEXT,
                    subject_id TEXT,
                    session_id TEXT,
                    task_id TEXT,
                    action_id TEXT,
                    resource_id TEXT,
                    payload TEXT NOT NULL
                )
                """
            )
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_event_type ON agent_blame_events (event_type)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_occurred_at ON agent_blame_events (occurred_at)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_agent ON agent_blame_events (producer_agent_id)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_subject ON agent_blame_events (subject_type, subject_id)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_session ON agent_blame_events (session_id)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_task ON agent_blame_events (task_id)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_action ON agent_blame_events (action_id)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_abe_resource ON agent_blame_events (resource_id)")
            conn.commit()

    def ingest(self, events: Iterable[Dict[str, Any]]) -> List[Dict[str, Any]]:
        accepted = []
        with sqlite3.connect(self.path) as conn:
            for raw_event in events:
                event = validate_event(raw_event)
                fields = self._extract_fields(event)
                conn.execute(
                    """
                    INSERT OR REPLACE INTO agent_blame_events (
                        event_id, event_type, occurred_at, producer_agent_id,
                        subject_type, subject_id, session_id, task_id, action_id,
                        resource_id, payload
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        event["event_id"],
                        event["event_type"],
                        event["occurred_at"],
                        fields["producer_agent_id"],
                        fields["subject_type"],
                        fields["subject_id"],
                        fields["session_id"],
                        fields["task_id"],
                        fields["action_id"],
                        fields["resource_id"],
                        json.dumps(event, sort_keys=True),
                    ),
                )
                accepted.append(event)
            conn.commit()
        return accepted

    def search(
        self,
        *,
        q: Optional[str] = None,
        event_type: Optional[str] = None,
        subject_id: Optional[str] = None,
        producer_agent_id: Optional[str] = None,
        limit: int = 100,
    ) -> List[Dict[str, Any]]:
        clauses = []
        params: List[Any] = []
        if event_type:
            clauses.append("event_type = ?")
            params.append(event_type)
        if subject_id:
            clauses.append("subject_id = ?")
            params.append(subject_id)
        if producer_agent_id:
            clauses.append("producer_agent_id = ?")
            params.append(producer_agent_id)
        if q:
            clauses.append("payload LIKE ?")
            params.append(f"%{q}%")

        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = f"""
            SELECT payload
            FROM agent_blame_events
            {where}
            ORDER BY occurred_at ASC, id ASC
            LIMIT ?
        """
        params.append(limit)
        return self._query_payloads(sql, params)

    def timeline(
        self,
        *,
        agent_id: Optional[str] = None,
        task_id: Optional[str] = None,
        session_id: Optional[str] = None,
        limit: int = 500,
    ) -> List[Dict[str, Any]]:
        if task_id and not agent_id and not session_id:
            return self._timeline_for_task(task_id, limit=limit)

        clauses = []
        params: List[Any] = []
        if agent_id:
            clauses.append("(producer_agent_id = ? OR payload LIKE ?)")
            params.extend([agent_id, f'%"{agent_id}"%'])
        if task_id:
            clauses.append("task_id = ?")
            params.append(task_id)
        if session_id:
            clauses.append("session_id = ?")
            params.append(session_id)
        if not clauses:
            raise ValueError("timeline requires at least one of agent_id, task_id, or session_id")

        sql = f"""
            SELECT payload
            FROM agent_blame_events
            WHERE {' AND '.join(clauses)}
            ORDER BY occurred_at ASC, id ASC
            LIMIT ?
        """
        params.append(limit)
        return self._query_payloads(sql, params)

    def resource_modifications(self, *, resource_id: Optional[str] = None, action_id: Optional[str] = None) -> List[Dict[str, Any]]:
        clauses = ["event_type = 'als.agent.resource_modification.recorded'"]
        params: List[Any] = []
        if resource_id:
            clauses.append("resource_id = ?")
            params.append(resource_id)
        if action_id:
            clauses.append("action_id = ?")
            params.append(action_id)
        sql = f"""
            SELECT payload
            FROM agent_blame_events
            WHERE {' AND '.join(clauses)}
            ORDER BY occurred_at ASC, id ASC
        """
        return self._query_payloads(sql, params)

    def approval_history(self, *, subject_id: str) -> List[Dict[str, Any]]:
        sql = """
            SELECT payload
            FROM agent_blame_events
            WHERE event_type = 'als.agent.approval.recorded' AND subject_id = ?
            ORDER BY occurred_at ASC, id ASC
        """
        return self._query_payloads(sql, [subject_id])

    def events_for_task(self, task_id: str) -> List[Dict[str, Any]]:
        return self._timeline_for_task(task_id, limit=1000)

    def _timeline_for_task(self, task_id: str, *, limit: int) -> List[Dict[str, Any]]:
        task_events = self._query_payloads(
            """
            SELECT payload
            FROM agent_blame_events
            WHERE task_id = ? OR subject_id = ?
            ORDER BY occurred_at ASC, id ASC
            """,
            [task_id, task_id],
        )
        session_ids = {
            event["data"].get("session_id")
            for event in task_events
            if isinstance(event.get("data"), dict) and event["data"].get("session_id")
        }
        action_ids = {
            event["data"].get("action_id")
            for event in task_events
            if event["event_type"] == "als.agent.action.executed" and event["data"].get("action_id")
        }

        clauses = ["task_id = ?", "subject_id = ?"]
        params: List[Any] = [task_id, task_id]
        if session_ids:
            placeholders = ", ".join("?" for _ in session_ids)
            clauses.append(f"session_id IN ({placeholders})")
            params.extend(session_ids)
        if action_ids:
            placeholders = ", ".join("?" for _ in action_ids)
            clauses.append(f"action_id IN ({placeholders})")
            clauses.append(f"subject_id IN ({placeholders})")
            params.extend(action_ids)
            params.extend(action_ids)

        sql = """
            SELECT payload
            FROM agent_blame_events
            WHERE """ + " OR ".join(f"({clause})" for clause in clauses) + """
            ORDER BY occurred_at ASC, id ASC
            LIMIT ?
        """
        params.append(limit)
        return self._query_payloads(sql, params)

    def _query_payloads(self, sql: str, params: List[Any]) -> List[Dict[str, Any]]:
        with sqlite3.connect(self.path) as conn:
            rows = conn.execute(sql, params).fetchall()
        return [json.loads(row[0]) for row in rows]

    def _extract_fields(self, event: Dict[str, Any]) -> Dict[str, Optional[str]]:
        data = event.get("data", {})
        resource = data.get("resource", {}) if isinstance(data.get("resource"), dict) else {}
        return {
            "producer_agent_id": event.get("producer", {}).get("agent_id"),
            "subject_type": event.get("subject_ref", {}).get("type"),
            "subject_id": event.get("subject_ref", {}).get("id"),
            "session_id": data.get("session_id"),
            "task_id": data.get("task_id") or (data.get("task_id") if isinstance(data, dict) else None),
            "action_id": data.get("action_id") or (event.get("subject_ref", {}).get("id") if event["subject_ref"]["type"] == "action" else None),
            "resource_id": resource.get("resource_id"),
        }
