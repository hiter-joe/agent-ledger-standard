# RFC-0001: ALS Core Model

## Status

Draft

## Summary

This RFC defines the core data model of the Agent Ledger Standard (ALS). It establishes the minimum record types and event semantics required to express portable accountability across AI agent ecosystems.

## Problem Statement

AI agent systems act with increasing autonomy, but there is no shared ledger model for representing identity, intent, action, approval, risk, cost, and outcome across vendors and frameworks. Existing traces and logs do not provide sufficient normative semantics for accountability.

## Design Goals

The ALS core model MUST:

1. describe the acting agent and its provenance
2. define bounded execution contexts
3. represent intended work and externally relevant actions
4. normalize approval, risk, cost, outcome, and modification records
5. support correlation across transports and vendors

## Non-Goals

The core model does not:

- define internal reasoning formats
- require raw prompt or response capture
- standardize orchestration graphs
- replace existing telemetry or workflow runtimes

## Specification

ALS defines the following core record types:

1. Agent Identity
2. Agent Session
3. Agent Task
4. Agent Action
5. Agent Approval
6. Agent Risk
7. Agent Cost
8. Agent Outcome
9. Agent Resource Modification

### Agent Identity

An Agent Identity record MUST identify the acting software or supervisory entity. It MUST include a stable identifier, display name, type, vendor, version, and provenance.

### Agent Session

An Agent Session record MUST define a bounded execution context for an agent run. It MUST reference exactly one acting Agent Identity and MUST record start time and status.

### Agent Task

An Agent Task record MUST represent an intended unit of work. It MUST belong to a Session and MUST identify the requester and objective.

### Agent Action

An Agent Action record MUST represent an externally relevant step. Actions MUST record actor, target, type, timestamp, and status.

### Agent Approval

An Agent Approval record MUST express an explicit authorization or rejection decision tied to a subject record.

### Agent Risk

An Agent Risk record MUST express a risk assessment associated with a subject record and MUST include level, category, time, and assessor.

### Agent Cost

An Agent Cost record MUST capture attributable usage or expenditure in normalized units.

### Agent Outcome

An Agent Outcome record MUST express result status for a subject record and SHOULD summarize materially relevant effects.

### Agent Resource Modification

An Agent Resource Modification record MUST describe a durable change to a resource and MUST reference the action that caused it.

## Relationship Model

The canonical relationship chain is:

`Agent Identity -> Agent Session -> Agent Task -> Agent Action -> Approval / Risk / Cost / Outcome / Resource Modification`

Consumers SHOULD preserve this graph even when internal system models differ.

## Event Model

Implementations MUST support a transport-neutral event envelope containing:

- `spec_version`
- `event_id`
- `event_type`
- `event_version`
- `occurred_at`
- `subject_ref`
- `producer`
- `data`

Implementations SHOULD include monotonic ordering and trace correlation when available.

## Versioning Strategy

The ALS core model follows semantic versioning.

- Major versions MAY introduce breaking field or semantic changes.
- Minor versions MAY add optional fields and event types.
- Patch versions SHOULD be used for non-breaking clarifications.

## Compatibility Strategy

The core model MUST remain compatible with OpenTelemetry correlation, MCP tool semantics, and framework-native execution identifiers through explicit mapping and extension fields.

## Migration Strategy

Implementations SHOULD adopt the core model first before layering in richer approval, risk, or compliance profiles.

## Security Considerations

Core model records MUST be treated as security-sensitive. Producers SHOULD be authenticated, records SHOULD be integrity protected, and sensitive contents SHOULD be minimized or access-gated.

