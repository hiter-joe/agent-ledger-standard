"""Primary developer-facing API for the ALS reference SDK."""

from __future__ import annotations

from dataclasses import asdict
from typing import Any, Dict, List, Optional

from .emitters import EventStreamEmitter, JsonEmitter
from .models import (
    Action,
    Agent,
    Approval,
    Cost,
    Event,
    Outcome,
    Reference,
    Risk,
    Task,
    make_id,
    utc_now,
)
from .otel import OTelSpanExporter
from .schemas import validate_event
from .storage import MemoryStorage, RestStorage, SQLiteStorage


class Ledger:
    """Simple ALS event generator with storage and export helpers."""

    def __init__(
        self,
        *,
        agent: Optional[Agent] = None,
        sqlite_path: Optional[str] = None,
        rest_endpoint: Optional[str] = None,
        service_name: str = "agentledger-sdk",
        session_id: Optional[str] = None,
    ) -> None:
        self.agent = agent or Agent(agent_id=make_id("agt"))
        self.session_id = session_id or make_id("ses")
        self.sequence = 0
        self.memory = MemoryStorage()
        self.stream = EventStreamEmitter()
        self.json_emitter = JsonEmitter()
        self.otel_exporter = OTelSpanExporter(service_name=service_name)
        self.sqlite = SQLiteStorage(sqlite_path) if sqlite_path else None
        self.rest = RestStorage(rest_endpoint) if rest_endpoint else None

    def track(
        self,
        *,
        task: str,
        tool: str,
        cost: float,
        outcome: str,
        risk_level: Optional[str] = None,
        risk_category: str = "operational",
        approval_status: Optional[str] = None,
        approval_justification: str = "approved by policy",
        tokens: Optional[int] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Track a simple task lifecycle in one call."""
        now = utc_now()
        metadata = metadata or {}

        task_model = Task(
            task_id=make_id("tsk"),
            session_id=self.session_id,
            title=task,
            objective=task,
            task_status="completed" if outcome == "success" else "failed",
            requested_by=Reference(type="agent", id=self.agent.agent_id, name=self.agent.display_name),
        )
        action_model = Action(
            action_id=make_id("act"),
            session_id=self.session_id,
            task_id=task_model.task_id,
            action_type="tool_call",
            occurred_at=now,
            actor=self.agent.ref(),
            target=Reference(type="tool", id=tool, name=tool),
            action_status="succeeded" if outcome == "success" else "failed",
            intent=f"execute tool {tool} for task {task}",
            extensions=metadata or None,
        )
        cost_model = Cost(
            cost_id=make_id("cst"),
            subject_ref=action_model.ref(),
            recorded_at=now,
            cost_type="external_service",
            quantity=cost,
            unit="usd",
            monetary_amount=cost,
            currency="USD",
            extensions={"tokens": tokens} if tokens is not None else None,
        )
        outcome_model = Outcome(
            outcome_id=make_id("out"),
            subject_ref=task_model.ref(),
            status="succeeded" if outcome == "success" else outcome,
            recorded_at=now,
            summary=f"Task {task} completed with outcome {outcome}.",
        )

        events = [
            self._event("als.agent.task.created", task_model.ref(), task_model.to_dict(), occurred_at=now),
            self._event("als.agent.action.executed", action_model.ref(), action_model.to_dict(), occurred_at=now),
            self._event("als.agent.cost.recorded", action_model.ref(), cost_model.to_dict(), occurred_at=now),
        ]

        approval_event = None
        if approval_status:
            approval_model = Approval(
                approval_id=make_id("apr"),
                subject_ref=action_model.ref(),
                decision=approval_status,
                decided_at=now,
                decider=Reference(type="policy", id="default-policy", name="default-policy"),
                justification=approval_justification,
            )
            approval_event = self._event(
                "als.agent.approval.recorded", action_model.ref(), approval_model.to_dict(), occurred_at=now
            )
            events.append(approval_event)

        risk_event = None
        if risk_level:
            risk_model = Risk(
                risk_id=make_id("rsk"),
                subject_ref=action_model.ref(),
                risk_level=risk_level,
                risk_category=risk_category,
                assessed_at=now,
                assessor=Reference(type="policy", id="risk-engine", name="risk-engine"),
            )
            risk_event = self._event("als.agent.risk.assessed", action_model.ref(), risk_model.to_dict(), occurred_at=now)
            events.append(risk_event)

        outcome_event = self._event(
            "als.agent.outcome.recorded", task_model.ref(), outcome_model.to_dict(), occurred_at=now
        )
        events.append(outcome_event)

        for event in events:
            self._emit_and_store(event)

        return {
            "agent": self.agent.to_dict(),
            "session": {"session_id": self.session_id},
            "task": task_model.to_dict(),
            "action": action_model.to_dict(),
            "cost": cost_model.to_dict(),
            "approval": approval_event["data"] if approval_event else None,
            "risk": risk_event["data"] if risk_event else None,
            "outcome": outcome_model.to_dict(),
            "events": events,
            "json": self.export_json(events),
            "otel": self.otel_exporter.build_trace(
                agent=self.agent.to_dict(),
                task=task_model.to_dict(),
                action_event=events[1],
                cost_event=events[2],
                approval_event=approval_event,
                risk_event=risk_event,
                outcome_event=outcome_event,
            ),
        }

    def export_json(self, events: Optional[List[Dict[str, Any]]] = None) -> str:
        return self.json_emitter.emit(events or self.memory.list_events())

    def export_otel(self, events: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        selected = events or self.memory.list_events()
        task_event = self._find_event(selected, "als.agent.task.created")
        action_event = self._find_event(selected, "als.agent.action.executed")
        cost_event = self._find_event(selected, "als.agent.cost.recorded")
        approval_event = self._find_event(selected, "als.agent.approval.recorded", required=False)
        risk_event = self._find_event(selected, "als.agent.risk.assessed", required=False)
        outcome_event = self._find_event(selected, "als.agent.outcome.recorded", required=False)
        return self.otel_exporter.build_trace(
            agent=self.agent.to_dict(),
            task=task_event["data"],
            action_event=action_event,
            cost_event=cost_event,
            approval_event=approval_event,
            risk_event=risk_event,
            outcome_event=outcome_event,
        )

    def list_events(self) -> List[Dict[str, Any]]:
        return self.memory.list_events()

    def _find_event(
        self, events: List[Dict[str, Any]], event_type: str, *, required: bool = True
    ) -> Optional[Dict[str, Any]]:
        for event in events:
            if event["event_type"] == event_type:
                return event
        if required:
            raise KeyError(f"missing event type: {event_type}")
        return None

    def _event(self, event_type: str, subject_ref: Reference, data: Dict[str, Any], *, occurred_at: str) -> Dict[str, Any]:
        self.sequence += 1
        event = Event(
            event_type=event_type,
            subject_ref=subject_ref,
            producer={
                "agent_id": self.agent.agent_id,
                "component": "agentledger.Ledger",
                "vendor": self.agent.vendor,
                "version": self.agent.version,
            },
            data=data,
            occurred_at=occurred_at,
            ledger_sequence=self.sequence,
        ).to_dict()
        return validate_event(event)

    def _emit_and_store(self, event: Dict[str, Any]) -> None:
        self.memory.store(event)
        if self.sqlite:
            self.sqlite.store(event)
        if self.rest:
            self.rest.store(event)
        self.stream.emit(event)

