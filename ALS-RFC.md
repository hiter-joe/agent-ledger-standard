# Agent Ledger Specification (ALS)

## Status of This Memo

This document defines the Agent Ledger Specification (ALS), an open, vendor-neutral specification for accountability, observability, and auditability of AI agent systems. It is written in the style of an RFC and uses the key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" as described in RFC 2119 and RFC 8174 when, and only when, they appear in all capitals.

ALS is intended to become the OpenTelemetry-equivalent standard for AI agent accountability across agent runtimes, orchestrators, model providers, workflow engines, approval systems, and enterprise governance platforms.

## 1. Abstract

Modern AI agent systems perform multi-step reasoning, tool use, resource access, approval routing, and autonomous modification of digital state. Existing telemetry standards capture performance and infrastructure behavior, but they do not define a portable accountability layer for agent identity, delegated action, approval traces, risk classification, resource modification, and auditable outcomes.

ALS defines a common ledger model for agent activity. It standardizes:

- Agent identity and provenance
- Sessions and tasks
- Actions and approvals
- Risk and cost accounting
- Outcomes and resource modifications
- A portable event envelope
- Compatibility mappings to established ecosystems

ALS is transport-neutral, storage-neutral, and vendor-neutral. It is designed for open source implementation.

## 2. Goals

ALS has the following goals:

1. Provide a shared accountability vocabulary for AI agents.
2. Enable end-to-end audit trails across heterogeneous runtimes and vendors.
3. Support runtime observability and post-hoc compliance review.
4. Permit machine-readable governance, risk scoring, approval workflows, and policy enforcement.
5. Interoperate with OpenTelemetry, MCP-based tooling, and major agent frameworks.
6. Preserve portability across cloud, on-premise, and edge deployments.

ALS does not standardize agent reasoning internals, model weights, or proprietary prompt contents beyond what an implementation elects to disclose.

## 3. Design Principles

ALS implementations SHOULD adhere to the following principles:

- Vendor neutrality: no required dependency on a single model provider or runtime.
- Minimum viable accountability: enough detail to reconstruct responsibility and impact.
- Composable interoperability: compatible with traces, logs, and event buses.
- Privacy-aware by default: disclosure should be policy-governed and minimization-friendly.
- Deterministic identity: records should be referentially stable across systems.
- Cryptographic extensibility: integrity and attestation should be easy to add.

## 4. Terminology

### 4.1 Agent

An "Agent" is a software entity capable of selecting, planning, delegating, approving, or executing actions toward a goal with some degree of autonomy.

### 4.2 Session

A "Session" is a bounded execution context in which an agent instance processes one or more tasks.

### 4.3 Task

A "Task" is a unit of intended work assigned to an agent, whether by a human, another agent, or a system scheduler.

### 4.4 Action

An "Action" is an externally relevant step taken or attempted by an agent, including model invocation, tool execution, API call, message emission, resource read, write, delete, approval request, or delegation.

### 4.5 Approval

An "Approval" is an explicit authorization or rejection decision associated with a task, action, or resource modification.

### 4.6 Risk

A "Risk" record captures assessed or inferred risk associated with an action, task, session, or outcome.

### 4.7 Cost

A "Cost" record captures monetary, computational, latency, token, storage, or external service usage attributable to agent activity.

### 4.8 Outcome

An "Outcome" records the result status and materially relevant effects of a task, session, or action.

### 4.9 Resource Modification

A "Resource Modification" records the creation, update, deletion, movement, or permission change applied to a resource by or on behalf of an agent.

## 5. ALS Data Model

ALS defines nine core resource types.

### 5.1 Agent Identity

Agent Identity describes who or what acted.

An Agent Identity record MUST include:

- `agent_id`: globally unique identifier
- `agent_type`: one of `human_proxy`, `software_agent`, `workflow_agent`, `supervisor_agent`, `tool_agent`, or an extension value
- `display_name`
- `vendor`
- `version`
- `provenance`

An Agent Identity record SHOULD include:

- model information
- operator or owner organization
- public key or attestation reference
- policy bundle identifiers
- framework identifiers such as MCP, LangGraph, or CrewAI

Agent Identity MUST be stable enough to support cross-session correlation.

### 5.2 Agent Session

Agent Session describes a bounded run context.

An Agent Session record MUST include:

- `session_id`
- `agent_id`
- `started_at`
- `session_status`
- `initiator`

An Agent Session SHOULD include:

- parent session identifier
- trace correlation identifiers
- environment metadata
- tenant or workspace identifiers
- end time when known

Sessions MAY contain multiple tasks and sub-sessions.

### 5.3 Agent Task

Agent Task describes intended work.

An Agent Task record MUST include:

- `task_id`
- `session_id`
- `title`
- `objective`
- `task_status`
- `requested_by`

An Agent Task SHOULD include:

- priority
- deadlines
- policy tags
- confidentiality class
- parent task identifier
- dependency references

Tasks MAY be human-originated, system-originated, or agent-originated.

### 5.4 Agent Action

Agent Action describes an attempted or completed step with external relevance.

An Agent Action record MUST include:

- `action_id`
- `session_id`
- `task_id` when associated with a task
- `action_type`
- `occurred_at`
- `actor`
- `target`
- `action_status`

Action types SHOULD be drawn from a controlled vocabulary including:

- `model_inference`
- `tool_call`
- `api_request`
- `message_send`
- `message_receive`
- `approval_request`
- `approval_response`
- `resource_read`
- `resource_write`
- `resource_delete`
- `resource_move`
- `delegate_task`
- `execute_code`
- `state_transition`

Actions SHOULD include:

- declared intent
- input and output references
- policy decisions
- risk score references
- approval requirements
- trace identifiers

### 5.5 Agent Approval

Agent Approval describes an authorization decision.

An Agent Approval record MUST include:

- `approval_id`
- `subject_ref`
- `decision`
- `decided_at`
- `decider`
- `justification`

Approval decisions SHOULD use:

- `approved`
- `rejected`
- `approved_with_conditions`
- `expired`
- `revoked`

Approvals SHOULD record the policy basis, conditions, and expiry.

### 5.6 Agent Risk

Agent Risk describes assessed or observed risk.

An Agent Risk record MUST include:

- `risk_id`
- `subject_ref`
- `risk_level`
- `risk_category`
- `assessed_at`
- `assessor`

Risk levels SHOULD use:

- `informational`
- `low`
- `moderate`
- `high`
- `critical`

Risk categories MAY include:

- privacy
- security
- financial
- legal
- compliance
- safety
- operational
- reputational

Risk records SHOULD include likelihood, impact, controls, and residual risk.

### 5.7 Agent Cost

Agent Cost describes attributable usage and expenditure.

An Agent Cost record MUST include:

- `cost_id`
- `subject_ref`
- `recorded_at`
- `cost_type`
- `quantity`
- `unit`

Cost SHOULD include:

- currency and monetary amount when applicable
- token counts
- compute duration
- storage usage
- external billing reference

### 5.8 Agent Outcome

Agent Outcome describes the result of work.

An Agent Outcome record MUST include:

- `outcome_id`
- `subject_ref`
- `status`
- `recorded_at`

Outcome statuses SHOULD use:

- `succeeded`
- `failed`
- `partial`
- `cancelled`
- `blocked`
- `escalated`

Outcomes SHOULD include:

- summary
- error classification when failed
- side-effect summary
- rollback indicator
- confidence or quality score

### 5.9 Agent Resource Modification

Agent Resource Modification describes durable changes to resources.

A Resource Modification record MUST include:

- `modification_id`
- `action_id`
- `resource`
- `operation`
- `occurred_at`
- `change_summary`

Operations SHOULD use:

- `create`
- `update`
- `delete`
- `move`
- `permission_change`
- `configuration_change`

Resource modifications SHOULD include before and after references, integrity digests, reviewer references, and rollback metadata.

## 6. Record Relationships

The canonical ALS relationship chain is:

`Agent Identity -> Agent Session -> Agent Task -> Agent Action -> Outcome / Cost / Risk / Approval / Resource Modification`

The following relationship rules apply:

1. Every Session MUST reference exactly one acting Agent Identity.
2. Every Task MUST belong to a Session.
3. Every Action MUST belong to a Session and SHOULD belong to a Task when task-scoped.
4. Every Approval, Risk, Cost, and Outcome MUST reference a subject record.
5. Every Resource Modification MUST reference the Action that caused it.

## 7. Event Model

ALS defines a transport-neutral event envelope to represent lifecycle changes and emitted telemetry.

### 7.1 Event Envelope

Every ALS event MUST contain:

- `spec_version`
- `event_id`
- `event_type`
- `event_version`
- `occurred_at`
- `ledger_sequence` or another monotonic ordering field when available
- `subject_ref`
- `producer`
- `data`

Events SHOULD contain:

- OpenTelemetry trace context
- tenant identifier
- integrity metadata
- privacy classification

### 7.2 Standard Event Types

Implementations SHOULD support the following baseline event types:

- `als.agent.identity.registered`
- `als.agent.session.started`
- `als.agent.session.ended`
- `als.agent.task.created`
- `als.agent.task.updated`
- `als.agent.action.executed`
- `als.agent.approval.recorded`
- `als.agent.risk.assessed`
- `als.agent.cost.recorded`
- `als.agent.outcome.recorded`
- `als.agent.resource_modification.recorded`

Event names MAY be extended using reverse-domain or vendor namespaces, but standard events MUST preserve ALS semantics.

## 8. Serialization and Transport

ALS records MAY be serialized as JSON, CBOR, Protocol Buffers, Avro, or other formats. JSON is the baseline interchange format defined by this memo.

ALS does not mandate a transport. Valid transports include:

- OpenTelemetry logs or spans
- message queues
- append-only ledgers
- webhook events
- audit databases
- object storage exports

Implementations SHOULD preserve stable identifiers across transport conversions.

## 9. Versioning Strategy

ALS uses semantic versioning for the specification as a whole.

### 9.1 Specification Version

- Major version increments indicate breaking semantic or schema changes.
- Minor version increments indicate backward-compatible additions.
- Patch version increments indicate clarifications or non-breaking fixes.

The `spec_version` field identifies the ALS version used by a record or event.

### 9.2 Schema Version

Each schema MUST also expose its own schema identifier and version. `event_version` identifies the event contract version for a given `event_type`.

### 9.3 Compatibility Rules

1. Producers MUST NOT silently change the meaning of an existing required field within the same major version.
2. Consumers SHOULD ignore unknown fields.
3. New optional fields MAY be added in minor versions.
4. Deprecated fields SHOULD remain readable for at least one major version.
5. Extension fields SHOULD use namespaced keys when collision risk exists.

### 9.4 Profiles

ALS profiles MAY define domain-specific conformance layers, such as:

- `als-core`
- `als-enterprise`
- `als-regulated`
- `als-safety-critical`

Profiles MUST declare which fields and controls are required.

## 10. Security Model

ALS is an accountability standard and therefore a high-value target. Implementations MUST treat ALS data as security-sensitive.

### 10.1 Threat Model

Relevant threats include:

- log tampering
- spoofed agent identities
- approval forgery
- incomplete audit trails
- replayed events
- privacy leakage
- unauthorized ledger access
- policy bypass through unlogged side channels

### 10.2 Required Security Controls

Implementations SHOULD provide:

1. Authenticated producers for all ledger writes.
2. Integrity protection using signatures, MACs, or immutable append-only storage.
3. Access control for read and write operations.
4. Time synchronization or trusted timestamping.
5. Event ordering protections where feasible.
6. Separation of duties for approvers and executing agents in high-risk workflows.
7. Tamper-evident retention for regulated environments.

### 10.3 Data Minimization

Implementations SHOULD log references to sensitive payloads rather than raw contents unless raw capture is explicitly required by policy. Secrets, credentials, private keys, regulated personal data, and legally privileged content SHOULD be redacted, tokenized, or access-gated.

### 10.4 Attestation

ALS SHOULD support optional attestation fields for:

- software bill of materials references
- execution environment measurements
- model or tool version attestations
- signer certificates or public keys

## 11. Compliance Model

ALS supports policy-driven conformance rather than one jurisdiction-specific rule set.

### 11.1 Compliance Objectives

ALS is intended to help organizations demonstrate:

- traceability
- accountability
- approval evidence
- change provenance
- data access accountability
- cost attribution
- retention and review readiness

### 11.2 Compliance Profiles

An ALS compliance profile SHOULD define:

- mandatory record types
- required fields
- retention periods
- access restrictions
- approval thresholds
- review cadence
- evidence export format

### 11.3 Example Regulatory Alignment

ALS MAY be mapped to internal or external control frameworks including:

- SOC 2
- ISO 27001
- ISO 42001
- NIST AI RMF
- GDPR accountability obligations
- HIPAA security and audit controls
- financial services change control and supervision requirements

ALS itself does not certify compliance. It provides evidence structures that compliance programs can consume.

## 12. Compatibility and Ecosystem Mappings

### 12.1 MCP Compatibility

ALS is compatible with the Model Context Protocol (MCP) by treating MCP servers, tools, and resources as first-class targets within Agent Action records.

Recommended mapping:

- MCP client or host agent -> `Agent Identity`
- MCP session -> `Agent Session`
- MCP tool invocation -> `Agent Action` with `action_type = tool_call`
- MCP resource read/write -> `Agent Action` and `Agent Resource Modification` where durable changes occur
- MCP approval hooks or human-in-the-loop checkpoints -> `Agent Approval`

Implementations SHOULD preserve MCP server names, tool names, resource URIs, and protocol metadata.

### 12.2 OpenTelemetry Compatibility

ALS is complementary to OpenTelemetry.

Recommended mapping:

- ALS Session -> OTel trace or root span correlation
- ALS Task -> span or span group
- ALS Action -> span, event, or log record depending granularity
- ALS Cost/Risk/Approval/Outcome -> span events or correlated logs

ALS SHOULD reuse W3C Trace Context and OpenTelemetry resource attributes where possible. ALS adds accountability semantics not standardized by OpenTelemetry.

### 12.3 OpenAI Agents Compatibility

ALS can represent OpenAI Agents entities by mapping:

- agent definition -> `Agent Identity`
- run -> `Agent Session`
- tool call / response item -> `Agent Action`
- handoff or delegation -> `Agent Action` with `delegate_task`
- guardrail or approval step -> `Agent Approval` and `Agent Risk`
- final response or failure -> `Agent Outcome`

Provider-specific identifiers SHOULD be preserved as external references, not as ALS-required fields.

### 12.4 Anthropic MCP Ecosystem Compatibility

ALS is directly compatible with Anthropic-oriented MCP deployments because MCP compatibility is transport and provider neutral. Anthropic-hosted or Anthropic-integrated tool use can be represented using the MCP mapping above while preserving provider metadata in provenance and action target fields.

### 12.5 LangGraph Compatibility

Recommended mapping:

- graph or compiled workflow -> `Agent Identity` or `provenance.framework`
- graph run -> `Agent Session`
- node execution -> `Agent Action`
- state transition -> `Agent Action` with `action_type = state_transition`
- human interrupt -> `Agent Approval`
- terminal node result -> `Agent Outcome`

LangGraph checkpoint state SHOULD be referenced in action metadata or resource modification records when persisted.

### 12.6 CrewAI Compatibility

Recommended mapping:

- crew member or role agent -> `Agent Identity`
- crew kickoff -> `Agent Session`
- assigned work item -> `Agent Task`
- tool usage or collaboration step -> `Agent Action`
- manager review -> `Agent Approval`
- task completion -> `Agent Outcome`

Crew hierarchies MAY be expressed using parent-child task and session relationships.

## 13. Extensibility

ALS supports extensions with the following rules:

1. Extensions MUST NOT redefine core required fields with conflicting meanings.
2. Extensions SHOULD use namespaced field names or `extensions` objects.
3. Extensions MAY define additional record types, event types, and profiles.
4. Extension specifications SHOULD publish schemas and compatibility notes.

## 14. Conformance

An implementation claiming ALS conformance MUST:

1. Produce valid ALS JSON for the record types it claims to support.
2. Emit `spec_version`.
3. Preserve stable identifiers and subject references.
4. Document which standard event types it supports.
5. Document any extensions or omitted optional fields.

An implementation claiming `als-core` conformance SHOULD support all nine core record types and the standard event envelope.

## 15. Governance and Open Source Model

ALS is intended to be governed as an open specification with:

- public versioned schemas
- open issue tracking
- transparent change proposals
- multi-vendor maintainership
- explicit deprecation policy
- conformance test suites

No single vendor-specific runtime, API, or commercial service is required for ALS adoption.

## 16. Example Adoption Pattern

An ecosystem-standard rollout typically proceeds as follows:

1. Emit ALS events from agent runtimes.
2. Correlate ALS with OpenTelemetry traces and logs.
3. Route ALS approval and risk events into governance systems.
4. Store ALS records in append-only audit infrastructure.
5. Publish profile mappings for regulated workloads.

## 17. IANA Considerations

This document has no IANA actions.

## 18. References

- RFC 2119
- RFC 8174
- W3C Trace Context
- OpenTelemetry Specification
- Model Context Protocol (MCP)

