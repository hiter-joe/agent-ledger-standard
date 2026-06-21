"""OpenTelemetry export helpers for Agent Blame."""

from __future__ import annotations

from typing import Any, Dict, List
from uuid import uuid4


def _trace_id() -> str:
    return uuid4().hex + uuid4().hex


def _span_id() -> str:
    return uuid4().hex[:16]


def export_task_trace(task_events: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Build a multi-span OTel-compatible trace from stored ALS task events."""
    if not task_events:
        raise ValueError("no events available for OTel export")

    trace_id = _trace_id()
    task_event = _first(task_events, "als.agent.task.created")
    outcome_event = _first(task_events, "als.agent.outcome.recorded", required=False)
    session_event = _first(task_events, "als.agent.session.started", required=False)
    producer = task_event["producer"]
    task = task_event["data"]

    root_span_id = _span_id()
    root_span = {
        "trace_id": trace_id,
        "span_id": root_span_id,
        "parent_span_id": None,
        "name": task["title"],
        "kind": "INTERNAL",
        "start_time": task_event["occurred_at"],
        "end_time": outcome_event["occurred_at"] if outcome_event else task_events[-1]["occurred_at"],
        "attributes": {
            "agent.id": producer["agent_id"],
            "agent.name": producer["component"],
            "agent.version": producer.get("version", ""),
            "task.id": task["task_id"],
            "task.type": task.get("extensions", {}).get("task_type", "task"),
            "outcome.result": outcome_event["data"]["status"] if outcome_event else "unknown",
            "als.session.id": session_event["data"]["session_id"] if session_event else task.get("session_id", ""),
        },
        "events": [],
        "resource": {
            "service.name": "agent-blame",
            "als.spec_version": task_event["spec_version"],
        },
    }

    spans = [root_span]
    action_spans: Dict[str, Dict[str, Any]] = {}
    for event in task_events:
        if event["event_type"] == "als.agent.action.executed":
            action = event["data"]
            span_id = _span_id()
            span = {
                "trace_id": trace_id,
                "span_id": span_id,
                "parent_span_id": root_span_id,
                "name": action["action_type"],
                "kind": "CLIENT",
                "start_time": event["occurred_at"],
                "end_time": event["occurred_at"],
                "attributes": {
                    "agent.id": producer["agent_id"],
                    "task.id": task["task_id"],
                    "action.type": action["action_type"],
                    "action.tool": action["target"].get("name") or action["target"].get("id"),
                    "resource.modified": False,
                },
                "events": [],
                "resource": root_span["resource"],
            }
            action_spans[action["action_id"]] = span
            spans.append(span)

    for event in task_events:
        event_type = event["event_type"]
        data = event["data"]
        if event_type == "als.agent.cost.recorded":
            span = action_spans.get(data["subject_ref"]["id"])
            if span:
                span["attributes"]["cost.usd"] = data.get("monetary_amount", data["quantity"])
                tokens = data.get("extensions", {}).get("tokens")
                if tokens is not None:
                    span["attributes"]["cost.tokens"] = tokens
        elif event_type == "als.agent.approval.recorded":
            span = action_spans.get(data["subject_ref"]["id"], root_span)
            span["events"].append(
                {
                    "name": "approval",
                    "timestamp": event["occurred_at"],
                    "attributes": {
                        "approval.status": data["decision"],
                        "approval.justification": data["justification"],
                    },
                }
            )
        elif event_type == "als.agent.risk.assessed":
            span = action_spans.get(data["subject_ref"]["id"], root_span)
            span["attributes"]["risk.level"] = data["risk_level"]
            if data.get("likelihood") is not None:
                span["attributes"]["risk.score"] = data["likelihood"]
            span["events"].append(
                {
                    "name": "risk",
                    "timestamp": event["occurred_at"],
                    "attributes": {
                        "risk.level": data["risk_level"],
                        "risk.category": data["risk_category"],
                    },
                }
            )
        elif event_type == "als.agent.resource_modification.recorded":
            span = action_spans.get(data["action_id"], root_span)
            span["attributes"]["resource.modified"] = True
            span["events"].append(
                {
                    "name": "resource_modification",
                    "timestamp": event["occurred_at"],
                    "attributes": {
                        "resource.id": data["resource"]["resource_id"],
                        "resource.operation": data["operation"],
                    },
                }
            )

    if outcome_event:
        root_span["events"].append(
            {
                "name": "outcome",
                "timestamp": outcome_event["occurred_at"],
                "attributes": {
                    "outcome.result": outcome_event["data"]["status"],
                    "outcome.summary": outcome_event["data"].get("summary", ""),
                },
            }
        )

    return {
        "trace_model": {
            "task": "trace",
            "action": "span",
            "approval": "span_event",
            "cost": "span_attribute",
            "outcome": "trace_attribute",
        },
        "spans": spans,
    }


def _first(events: List[Dict[str, Any]], event_type: str, *, required: bool = True) -> Dict[str, Any]:
    for event in events:
        if event["event_type"] == event_type:
            return event
    if required:
        raise ValueError(f"missing required event type: {event_type}")
    return {}

