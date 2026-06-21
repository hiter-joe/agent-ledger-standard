"""Schema helpers and lightweight validation for ALS events."""

from __future__ import annotations

from typing import Any, Dict, Iterable


class ValidationError(ValueError):
    """Raised when an ALS payload is invalid."""


REQUIRED_EVENT_FIELDS = {
    "spec_version",
    "event_id",
    "event_type",
    "event_version",
    "occurred_at",
    "subject_ref",
    "producer",
    "data",
}

ENTITY_REQUIRED_FIELDS = {
    "als.agent.task.created": {"task_id", "session_id", "title", "objective", "task_status", "requested_by"},
    "als.agent.action.executed": {
        "action_id",
        "session_id",
        "action_type",
        "occurred_at",
        "actor",
        "target",
        "action_status",
    },
    "als.agent.approval.recorded": {
        "approval_id",
        "subject_ref",
        "decision",
        "decided_at",
        "decider",
        "justification",
    },
    "als.agent.cost.recorded": {"cost_id", "subject_ref", "recorded_at", "cost_type", "quantity", "unit"},
    "als.agent.risk.assessed": {
        "risk_id",
        "subject_ref",
        "risk_level",
        "risk_category",
        "assessed_at",
        "assessor",
    },
    "als.agent.outcome.recorded": {"outcome_id", "subject_ref", "status", "recorded_at"},
}


def _missing_fields(payload: Dict[str, Any], fields: Iterable[str]) -> list[str]:
    return [field for field in fields if field not in payload or payload[field] in (None, "")]


def validate_reference(name: str, value: Dict[str, Any]) -> None:
    missing = _missing_fields(value, {"type", "id"})
    if missing:
        raise ValidationError(f"{name} missing required fields: {', '.join(missing)}")


def validate_event(event: Dict[str, Any]) -> Dict[str, Any]:
    missing = _missing_fields(event, REQUIRED_EVENT_FIELDS)
    if missing:
        raise ValidationError(f"event missing required fields: {', '.join(missing)}")

    if not isinstance(event["subject_ref"], dict):
        raise ValidationError("subject_ref must be an object")
    validate_reference("subject_ref", event["subject_ref"])

    if not isinstance(event["producer"], dict):
        raise ValidationError("producer must be an object")
    producer_missing = _missing_fields(event["producer"], {"agent_id", "component"})
    if producer_missing:
        raise ValidationError(f"producer missing required fields: {', '.join(producer_missing)}")

    if not isinstance(event["data"], dict):
        raise ValidationError("data must be an object")

    required_fields = ENTITY_REQUIRED_FIELDS.get(event["event_type"])
    if required_fields:
        missing_data = _missing_fields(event["data"], required_fields)
        if missing_data:
            raise ValidationError(
                f"data for {event['event_type']} missing required fields: {', '.join(missing_data)}"
            )

    data = event["data"]
    for field_name in ("requested_by", "actor", "target", "decider", "assessor", "subject_ref"):
        if field_name in data:
            if not isinstance(data[field_name], dict):
                raise ValidationError(f"{field_name} must be an object")
            validate_reference(field_name, data[field_name])

    return event

