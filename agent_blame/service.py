"""Core application service for Agent Blame."""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional

from .otel_export import export_task_trace
from .repository import AgentBlameRepository


class AgentBlameService:
    """Incident investigation service on top of ALS events."""

    def __init__(self, db_path: str = "agent_blame.db") -> None:
        self.repository = AgentBlameRepository(db_path)

    def ingest_events(self, events: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
        accepted = self.repository.ingest(events)
        return {"accepted": len(accepted), "event_ids": [event["event_id"] for event in accepted]}

    def search_events(
        self,
        *,
        q: Optional[str] = None,
        event_type: Optional[str] = None,
        subject_id: Optional[str] = None,
        agent_id: Optional[str] = None,
        limit: int = 100,
    ) -> Dict[str, Any]:
        events = self.repository.search(
            q=q,
            event_type=event_type,
            subject_id=subject_id,
            producer_agent_id=agent_id,
            limit=limit,
        )
        return {"count": len(events), "events": events}

    def get_timeline(
        self,
        *,
        agent_id: Optional[str] = None,
        task_id: Optional[str] = None,
        session_id: Optional[str] = None,
        limit: int = 500,
    ) -> Dict[str, Any]:
        events = self.repository.timeline(agent_id=agent_id, task_id=task_id, session_id=session_id, limit=limit)
        return {
            "count": len(events),
            "filters": {"agent_id": agent_id, "task_id": task_id, "session_id": session_id},
            "events": events,
        }

    def get_resource_modifications(self, *, resource_id: Optional[str] = None, action_id: Optional[str] = None) -> Dict[str, Any]:
        events = self.repository.resource_modifications(resource_id=resource_id, action_id=action_id)
        return {"count": len(events), "events": events}

    def get_approval_history(self, *, subject_id: str) -> Dict[str, Any]:
        events = self.repository.approval_history(subject_id=subject_id)
        return {"count": len(events), "events": events}

    def export_otel(self, *, task_id: str) -> Dict[str, Any]:
        events = self.repository.events_for_task(task_id)
        return export_task_trace(events)

