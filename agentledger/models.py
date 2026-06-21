"""Core ALS data models for the reference SDK."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, is_dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from uuid import uuid4


def utc_now() -> str:
    """Return a UTC ISO-8601 timestamp with second precision."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def make_id(prefix: str) -> str:
    """Generate a stable-looking ALS identifier."""
    return f"{prefix}_{uuid4().hex}"


def _serialize(value: Any) -> Any:
    if is_dataclass(value):
        return {k: _serialize(v) for k, v in asdict(value).items() if v is not None}
    if isinstance(value, list):
        return [_serialize(item) for item in value]
    if isinstance(value, dict):
        return {k: _serialize(v) for k, v in value.items() if v is not None}
    return value


@dataclass
class Reference:
    type: str
    id: str
    name: Optional[str] = None
    uri: Optional[str] = None
    external_ref: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)


@dataclass
class Agent:
    agent_id: str
    agent_type: str = "software_agent"
    display_name: str = "agentledger-python"
    vendor: str = "agentledger"
    version: str = "0.1.0"
    provenance: Dict[str, Any] = field(
        default_factory=lambda: {"framework": "agentledger-sdk", "framework_version": "0.1.0"}
    )
    owner_organization: Optional[str] = None
    model: Optional[Dict[str, Any]] = None
    policy_bundle_ids: Optional[List[str]] = None
    public_key: Optional[str] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)

    def ref(self) -> Reference:
        return Reference(type="agent", id=self.agent_id, name=self.display_name)


@dataclass
class Task:
    task_id: str
    session_id: str
    title: str
    objective: str
    task_status: str = "completed"
    requested_by: Reference = field(default_factory=lambda: Reference(type="system", id="system"))
    parent_task_id: Optional[str] = None
    priority: Optional[str] = None
    deadline_at: Optional[str] = None
    policy_tags: Optional[List[str]] = None
    confidentiality: Optional[str] = None
    dependencies: Optional[List[str]] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)

    def ref(self) -> Reference:
        return Reference(type="task", id=self.task_id, name=self.title)


@dataclass
class Action:
    action_id: str
    session_id: str
    action_type: str
    occurred_at: str
    actor: Reference
    target: Reference
    action_status: str
    task_id: Optional[str] = None
    intent: Optional[str] = None
    input_refs: Optional[List[Reference]] = None
    output_refs: Optional[List[Reference]] = None
    requires_approval: Optional[bool] = None
    policy_decisions: Optional[List[str]] = None
    trace: Optional[Dict[str, Any]] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)

    def ref(self) -> Reference:
        return Reference(type="action", id=self.action_id, name=self.action_type)


@dataclass
class Approval:
    approval_id: str
    subject_ref: Reference
    decision: str
    decided_at: str
    decider: Reference
    justification: str
    policy_basis: Optional[List[str]] = None
    conditions: Optional[List[str]] = None
    expires_at: Optional[str] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)


@dataclass
class Cost:
    cost_id: str
    subject_ref: Reference
    recorded_at: str
    cost_type: str
    quantity: float
    unit: str
    monetary_amount: Optional[float] = None
    currency: Optional[str] = None
    billing_ref: Optional[str] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)


@dataclass
class Risk:
    risk_id: str
    subject_ref: Reference
    risk_level: str
    risk_category: str
    assessed_at: str
    assessor: Reference
    likelihood: Optional[float] = None
    impact: Optional[str] = None
    controls: Optional[List[str]] = None
    residual_risk_level: Optional[str] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)


@dataclass
class Outcome:
    outcome_id: str
    subject_ref: Reference
    status: str
    recorded_at: str
    summary: Optional[str] = None
    error_code: Optional[str] = None
    rollback_performed: Optional[bool] = None
    quality_score: Optional[float] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)


@dataclass
class Event:
    event_type: str
    subject_ref: Reference
    producer: Dict[str, Any]
    data: Dict[str, Any]
    event_id: str = field(default_factory=lambda: make_id("evt"))
    event_version: str = "1.0.0"
    spec_version: str = "0.1.0"
    occurred_at: str = field(default_factory=utc_now)
    ledger_sequence: Optional[int] = None
    tenant_id: Optional[str] = None
    privacy_classification: Optional[str] = None
    integrity: Optional[Dict[str, Any]] = None
    trace: Optional[Dict[str, Any]] = None
    extensions: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return _serialize(self)

