"""OpenTelemetry compatibility helpers for ALS."""

from __future__ import annotations

from typing import Any, Dict, List, Optional
from uuid import uuid4


SEMANTIC_CONVENTIONS = {
    "agent.id": "Unique ALS agent identifier.",
    "agent.type": "ALS agent type such as software_agent or supervisor_agent.",
    "agent.version": "Version of the acting agent.",
    "task.id": "Unique ALS task identifier.",
    "task.name": "Human-readable ALS task title.",
    "action.type": "Normalized ALS action type.",
    "action.tool": "Primary tool, provider, or target name for the action.",
    "cost.tokens": "Aggregate token usage attributed to the current span or trace.",
    "cost.usd": "Monetary cost in USD attributed to the current span or trace.",
    "risk.score": "Normalized numeric risk score when available.",
    "risk.level": "Normalized ALS risk level.",
    "approval.status": "Approval status for the current approval event.",
    "outcome.result": "Final outcome result for the task or trace.",
    "resource.modified": "Boolean flag indicating a durable resource side effect.",
}


def _trace_id() -> str:
    return uuid4().hex + uuid4().hex


def _span_id() -> str:
    return uuid4().hex[:16]


class OTelSpanExporter:
    """Create OTel-compatible span dictionaries from ALS events."""

    def __init__(self, service_name: str = "agentledger-sdk") -> None:
        self.service_name = service_name

    def build_trace(
        self,
        *,
        agent: Dict[str, Any],
        task: Dict[str, Any],
        action_event: Dict[str, Any],
        cost_event: Optional[Dict[str, Any]] = None,
        approval_event: Optional[Dict[str, Any]] = None,
        risk_event: Optional[Dict[str, Any]] = None,
        outcome_event: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        trace_id = _trace_id()
        root_span_id = _span_id()
        action_span_id = _span_id()

        trace_attrs = {
            "agent.id": agent["agent_id"],
            "agent.type": agent["agent_type"],
            "agent.version": agent["version"],
            "task.id": task["task_id"],
            "task.name": task["title"],
        }

        if outcome_event:
            trace_attrs["outcome.result"] = outcome_event["data"]["status"]
        if cost_event and cost_event["data"].get("monetary_amount") is not None:
            trace_attrs["cost.usd"] = cost_event["data"]["monetary_amount"]
        if cost_event and cost_event["data"].get("extensions", {}).get("tokens") is not None:
            trace_attrs["cost.tokens"] = cost_event["data"]["extensions"]["tokens"]

        root_span = {
            "trace_id": trace_id,
            "span_id": root_span_id,
            "parent_span_id": None,
            "name": task["title"],
            "kind": "INTERNAL",
            "start_time": action_event["occurred_at"],
            "end_time": outcome_event["occurred_at"] if outcome_event else action_event["occurred_at"],
            "attributes": trace_attrs,
            "events": [],
            "resource": {
                "service.name": self.service_name,
                "als.spec_version": action_event["spec_version"],
            },
        }

        action_data = action_event["data"]
        action_attrs = {
            "agent.id": agent["agent_id"],
            "task.id": task["task_id"],
            "action.type": action_data["action_type"],
            "action.tool": action_data["target"].get("name") or action_data["target"].get("id"),
            "resource.modified": False,
        }

        if cost_event:
            if cost_event["data"].get("monetary_amount") is not None:
                action_attrs["cost.usd"] = cost_event["data"]["monetary_amount"]
            if cost_event["data"].get("extensions", {}).get("tokens") is not None:
                action_attrs["cost.tokens"] = cost_event["data"]["extensions"]["tokens"]

        if risk_event:
            risk_data = risk_event["data"]
            action_attrs["risk.level"] = risk_data["risk_level"]
            if risk_data.get("likelihood") is not None:
                action_attrs["risk.score"] = risk_data["likelihood"]

        action_span = {
            "trace_id": trace_id,
            "span_id": action_span_id,
            "parent_span_id": root_span_id,
            "name": action_data["action_type"],
            "kind": "CLIENT",
            "start_time": action_event["occurred_at"],
            "end_time": outcome_event["occurred_at"] if outcome_event else action_event["occurred_at"],
            "attributes": action_attrs,
            "events": [],
            "resource": {
                "service.name": self.service_name,
                "als.spec_version": action_event["spec_version"],
            },
        }

        if approval_event:
            action_span["events"].append(
                {
                    "name": "approval",
                    "timestamp": approval_event["occurred_at"],
                    "attributes": {
                        "approval.status": approval_event["data"]["decision"],
                        "approval.justification": approval_event["data"]["justification"],
                    },
                }
            )

        if risk_event:
            action_span["events"].append(
                {
                    "name": "risk",
                    "timestamp": risk_event["occurred_at"],
                    "attributes": {
                        "risk.level": risk_event["data"]["risk_level"],
                        "risk.category": risk_event["data"]["risk_category"],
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
            "semantic_conventions": SEMANTIC_CONVENTIONS,
            "resource": root_span["resource"],
            "spans": [root_span, action_span],
        }


def als_to_otel_mapping() -> List[Dict[str, str]]:
    """Return the canonical ALS to OpenTelemetry semantic mapping."""
    return [
        {"als_object": "Agent", "otel_surface": "Resource, Attribute", "mapping": "service/resource identity"},
        {"als_object": "Session", "otel_surface": "Trace, Span Attribute", "mapping": "execution correlation"},
        {"als_object": "Task", "otel_surface": "Trace, Attribute", "mapping": "root work unit"},
        {"als_object": "Action", "otel_surface": "Span, Attribute", "mapping": "operation step"},
        {"als_object": "Cost", "otel_surface": "Span Attribute, Metric", "mapping": "usage and billing"},
        {"als_object": "Approval", "otel_surface": "Span Event, Attribute", "mapping": "decision checkpoint"},
        {"als_object": "Risk", "otel_surface": "Span Event, Attribute", "mapping": "policy assessment"},
        {"als_object": "Outcome", "otel_surface": "Trace Attribute, Span Event", "mapping": "result summary"},
        {
            "als_object": "Resource Modification",
            "otel_surface": "Span Attribute, Event",
            "mapping": "durable side effect",
        },
    ]

