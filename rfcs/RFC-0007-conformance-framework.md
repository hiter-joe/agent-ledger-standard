# RFC-0007: ALS Conformance Framework v0.1

## Status

Draft

## Abstract

This RFC defines ALS Conformance Framework v0.1, a standards-grade compatibility and certification model for implementations of the Agent Ledger Standard (ALS).

The purpose of this framework is to allow vendors, open-source projects, platform teams, and enterprise implementations to make meaningful claims of ALS compatibility in a way that is portable, testable, and transparent.

This RFC establishes:

- four conformance levels
- required ALS objects, events, and attributes for each level
- machine validation rules
- certification criteria
- a standard `als validate` command specification
- a compliance test suite model
- golden test cases and reference test vectors

This framework is intended to serve a role similar in spirit to conformance programs used in OpenTelemetry, OAuth, and Kubernetes: create a trusted baseline for ecosystem interoperability without collapsing implementation diversity.

## Motivation

ALS is intended to become the Accountability Layer of the Agent Economy. That goal requires more than a specification and example schemas. It requires a standard way to answer practical ecosystem questions such as:

- Is this vendor actually ALS-compatible?
- Which subset of ALS does this framework implement?
- Can this product interoperate with ALS-native governance tooling?
- Can an enterprise compare two ALS claims meaningfully?
- Can a buyer validate that required accountability data is really emitted?

Without a conformance framework, the ecosystem risks fragmentation:

- vendors may claim compatibility based on partial or incompatible field mappings
- buyers may be unable to distinguish schema compliance from semantic compliance
- tooling vendors may be forced to support many near-ALS dialects
- governance and audit systems may not receive portable minimum data

The goal of this RFC is to create a common compliance language that accelerates adoption while protecting the semantic integrity of the standard.

## Design Goals

ALS Conformance Framework v0.1 MUST:

1. define clear and testable conformance levels
2. distinguish baseline compatibility from audit-grade and governance-grade compatibility
3. support both machine validation and human certification review
4. align directly with existing ALS schemas and RFC terminology
5. encourage incremental ecosystem adoption without diluting core semantics

The framework SHOULD:

1. make it easy for vendors to state conformance level publicly
2. make it easy for enterprises to procure against explicit compatibility requirements
3. enable automated validation in CI, gateways, and collectors
4. remain implementation-neutral across runtimes and transports

The framework MAY:

1. be used for self-attestation
2. be used by third-party certifiers
3. be extended with domain-specific profiles in future versions

## Non-Goals

This RFC does not:

- create a legal certification authority
- define commercial trademark policy
- require a specific runtime, SDK, database, or transport
- replace the normative ALS core specification
- certify the quality, security, or business suitability of a vendor implementation beyond ALS compatibility

## Terminology

### Conformance Level

A conformance level is a named compatibility tier with defined requirements for ALS objects, events, attributes, validation rules, and certification criteria.

### Certification

Certification is the act of validating an implementation against a conformance level using the mechanisms described in this RFC.

### Golden Test Case

A golden test case is a canonical, named example used to validate expected implementation behavior against stable known-good outputs.

### Reference Test Vector

A reference test vector is a machine-readable input and expected validation outcome used by tools and test harnesses.

### Machine Validation Rule

A machine validation rule is a rule that can be enforced deterministically by software without human interpretation.

## Conformance Model

ALS Conformance Framework v0.1 defines four cumulative levels:

1. Level 1: ALS Core
2. Level 2: ALS Audit
3. Level 3: ALS Governance
4. Level 4: ALS Enterprise

Each level includes the requirements of all lower levels unless explicitly stated otherwise.

An implementation MUST NOT claim a higher level without satisfying all lower levels.

## Level 1: ALS Core

### Purpose

Level 1 defines baseline ALS interoperability. It is intended for implementations that can emit valid ALS core records and standard event envelopes.

### Required Objects

A Level 1 implementation MUST support:

- Agent Identity
- Agent Session
- Agent Task
- Agent Action
- Agent Outcome

### Required Events

A Level 1 implementation MUST emit valid ALS envelopes for:

- `als.agent.identity.registered`
- `als.agent.session.started`
- `als.agent.task.created`
- `als.agent.action.executed`
- `als.agent.outcome.recorded`

### Required Attributes

A Level 1 implementation MUST populate:

- envelope fields: `spec_version`, `event_id`, `event_type`, `event_version`, `occurred_at`, `subject_ref`, `producer`, `data`
- Agent fields: `agent_id`, `agent_type`, `display_name`, `vendor`, `version`, `provenance`
- Session fields: `session_id`, `agent_id`, `started_at`, `session_status`, `initiator`
- Task fields: `task_id`, `session_id`, `title`, `objective`, `task_status`, `requested_by`
- Action fields: `action_id`, `session_id`, `action_type`, `occurred_at`, `actor`, `target`, `action_status`
- Outcome fields: `outcome_id`, `subject_ref`, `status`, `recorded_at`

### Validation Rules

A Level 1 implementation MUST satisfy:

1. all emitted records validate against the corresponding ALS schemas
2. all identifiers required by the schemas are present and non-empty
3. `subject_ref.type` and `subject_ref.id` are present in every event envelope
4. each Task references an existing Session
5. each Action references an existing Session
6. each Outcome references an existing subject record

### Certification Criteria

To claim Level 1 conformance, an implementation MUST:

1. pass the Level 1 machine validation suite
2. produce all required events in at least one golden test flow
3. document any optional fields omitted by design
4. publish the ALS version supported

## Level 2: ALS Audit

### Purpose

Level 2 defines audit-ready accountability. It is intended for systems that can support reconstruction of accountable activity beyond basic execution flow.

### Required Objects

A Level 2 implementation MUST support all Level 1 objects plus:

- Agent Cost
- Agent Resource Modification

### Required Events

A Level 2 implementation MUST emit all Level 1 events plus:

- `als.agent.cost.recorded`
- `als.agent.resource_modification.recorded` when a durable side effect occurs
- `als.agent.session.ended`

### Required Attributes

A Level 2 implementation MUST populate all Level 1 attributes plus:

- Cost fields: `cost_id`, `subject_ref`, `recorded_at`, `cost_type`, `quantity`, `unit`
- Resource Modification fields: `modification_id`, `action_id`, `resource`, `operation`, `occurred_at`, `change_summary`
- Session end fields: `ended_at` when the session is closed

A Level 2 implementation SHOULD populate:

- `ledger_sequence` or an equivalent monotonic ordering field
- `before_ref` and `after_ref` for modifications where feasible
- `monetary_amount` and `currency` for monetary cost

### Validation Rules

A Level 2 implementation MUST satisfy all lower-level rules plus:

1. every recorded Cost references a valid subject
2. every Resource Modification references a valid Action
3. Resource Modification records are emitted whenever the implementation claims a durable state change occurred
4. session close semantics are internally consistent when `session_status` is terminal

### Certification Criteria

To claim Level 2 conformance, an implementation MUST:

1. pass the Level 2 machine validation suite
2. pass golden audit scenarios covering cost attribution and durable modification tracking
3. demonstrate stable event ordering for at least one reference flow

## Level 3: ALS Governance

### Purpose

Level 3 defines governance-aware accountability. It is intended for implementations that support policy gates, explicit approval semantics, and risk recording.

### Required Objects

A Level 3 implementation MUST support all Level 2 objects plus:

- Agent Approval
- Agent Risk

### Required Events

A Level 3 implementation MUST emit all lower-level events plus:

- `als.agent.approval.recorded` when approval occurs
- `als.agent.risk.assessed` when risk is assessed or required by policy

### Required Attributes

A Level 3 implementation MUST populate all lower-level attributes plus:

- Approval fields: `approval_id`, `subject_ref`, `decision`, `decided_at`, `decider`, `justification`
- Risk fields: `risk_id`, `subject_ref`, `risk_level`, `risk_category`, `assessed_at`, `assessor`

A Level 3 implementation SHOULD populate:

- `policy_basis`
- `conditions`
- `expires_at`
- `likelihood`
- `impact`
- `controls`
- `residual_risk_level`

### Validation Rules

A Level 3 implementation MUST satisfy all lower-level rules plus:

1. Approval decisions use valid ALS-defined or explicitly documented extension values
2. Risk levels use valid ALS-defined or explicitly documented extension values
3. approvals reference the correct governed subject
4. risk assessments reference the correct subject and assessor
5. when `requires_approval=true` is asserted on an Action, a corresponding Approval record exists unless the action status is `blocked` or `cancelled`

### Certification Criteria

To claim Level 3 conformance, an implementation MUST:

1. pass the Level 3 machine validation suite
2. pass golden governance scenarios covering approval-required action flows
3. pass golden governance scenarios covering risk-tagged action flows
4. document how policy extensions are represented, if any are used

## Level 4: ALS Enterprise

### Purpose

Level 4 defines enterprise-grade compatibility. It is intended for implementations that support operational adoption across multiple systems, environments, or governance stakeholders.

### Required Objects

A Level 4 implementation MUST support all Level 3 objects.

### Required Events

A Level 4 implementation MUST emit all Level 3 events and MUST preserve cross-system consistency for multi-event flows.

### Required Attributes

A Level 4 implementation MUST populate all lower-level attributes plus:

- correlation fields sufficient to reconstruct end-to-end flows across sessions, tasks, actions, approvals, costs, risks, outcomes, and modifications
- `tenant_id` or equivalent multi-tenant boundary metadata when multi-tenant deployment is claimed
- trace context or equivalent correlation metadata when OpenTelemetry compatibility is claimed

A Level 4 implementation SHOULD populate:

- integrity metadata
- privacy classification
- environment metadata
- external references preserving source-system identifiers

### Validation Rules

A Level 4 implementation MUST satisfy all lower-level rules plus:

1. end-to-end event flows are reconstructable through stable identifiers
2. producers preserve semantic consistency across exported transports
3. unknown extension fields do not break core validation
4. documented compatibility claims with OpenTelemetry or related ecosystems are semantically consistent with emitted data
5. when an implementation claims multi-backend or multi-system interoperability, the same core ALS semantics are preserved in every exported representation

### Certification Criteria

To claim Level 4 conformance, an implementation MUST:

1. pass the Level 4 machine validation suite
2. pass multi-flow golden test cases spanning at least one end-to-end governed workflow
3. publish an implementation profile describing transports, extensions, and supported ecosystems
4. demonstrate repeatable validation across at least one reference integration path

## Required Objects Matrix

| Object | Level 1 | Level 2 | Level 3 | Level 4 |
| --- | --- | --- | --- | --- |
| Agent Identity | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| Agent Session | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| Agent Task | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| Agent Action | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| Agent Approval | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| Agent Cost | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| Agent Risk | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| Agent Outcome | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| Agent Resource Modification | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |

## Required Events Matrix

| Event Type | Level 1 | Level 2 | Level 3 | Level 4 |
| --- | --- | --- | --- | --- |
| `als.agent.identity.registered` | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| `als.agent.session.started` | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| `als.agent.session.ended` | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| `als.agent.task.created` | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| `als.agent.task.updated` | OPTIONAL | OPTIONAL | OPTIONAL | OPTIONAL |
| `als.agent.action.executed` | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| `als.agent.approval.recorded` | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| `als.agent.risk.assessed` | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| `als.agent.cost.recorded` | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| `als.agent.outcome.recorded` | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| `als.agent.resource_modification.recorded` | OPTIONAL | REQUIRED when applicable | REQUIRED when applicable | REQUIRED when applicable |

## Required Attribute Sets

### Common Envelope Attributes

All conformance levels MUST validate:

- `spec_version`
- `event_id`
- `event_type`
- `event_version`
- `occurred_at`
- `subject_ref`
- `producer`
- `data`

### Common Producer Attributes

All conformance levels MUST validate:

- `producer.agent_id`
- `producer.component`

### Common Reference Attributes

All conformance levels MUST validate:

- `type`
- `id`

### Level-Specific Search and Correlation Attributes

Level 4 implementations claiming OpenTelemetry compatibility SHOULD also provide:

- `agent.id`
- `agent.name`
- `agent.version`
- `task.id`
- `task.type`
- `action.type`
- `action.tool`
- `cost.tokens` when applicable
- `cost.usd` when applicable
- `approval.status` when applicable
- `risk.score` when applicable
- `risk.level` when applicable
- `outcome.result`
- `resource.modified` when applicable

## Machine Validation Rules

Machine validation MUST be deterministic and transport-neutral.

### Rule Classes

The compliance framework defines the following machine validation classes:

1. Schema validation
2. Presence validation
3. Referential validation
4. Enumerated value validation
5. Flow validation
6. Conformance-profile validation

### Schema Validation

Every event under test MUST validate against the appropriate ALS JSON Schema or a schema formally declared as an approved extension.

### Presence Validation

Every required field for the declared conformance level MUST be present and non-empty.

### Referential Validation

References among Sessions, Tasks, Actions, Approvals, Costs, Risks, Outcomes, and Resource Modifications MUST resolve correctly within the test corpus when the corpus is intended to represent a complete flow.

### Enumerated Value Validation

Fields using controlled values MUST either:

1. match ALS standard values, or
2. use a documented extension policy accepted by the validation profile

### Flow Validation

Golden workflow validation MUST confirm that the minimum event chain for the declared level is present and internally consistent.

### Conformance-Profile Validation

An implementation MUST declare the level it is validating against. Validation tools MUST reject ambiguous or undeclared conformance targets.

## `als validate` Command Specification

This RFC defines a standard validation CLI contract named `als validate`.

### Purpose

`als validate` provides a portable command interface for validating ALS events, files, streams, and test corpora against a declared conformance level.

### Command Form

```text
als validate [INPUT] [flags]
```

### Supported Inputs

An implementation of `als validate` MUST support at least one of the following:

- file input
- directory input
- stdin input

An implementation SHOULD support:

- newline-delimited JSON event streams
- archived test suites

### Required Flags

`als validate` MUST support:

- `--level <core|audit|governance|enterprise>`
- `--format <json|jsonl|directory>`
- `--report <text|json>`

### Recommended Flags

`als validate` SHOULD support:

- `--schema-dir <path>`
- `--profile <name>`
- `--extensions <path>`
- `--fail-fast`
- `--strict`
- `--summary`

### Exit Codes

`als validate` MUST use:

- `0` for validation success
- `1` for validation failure
- `2` for invocation or configuration error

### Output Requirements

When `--report text` is used, the validator SHOULD emit:

- declared conformance level
- total files or events checked
- pass or fail summary
- concise failure reasons

When `--report json` is used, the validator MUST emit machine-readable results containing:

- `level`
- `status`
- `validated_events`
- `errors`
- `warnings`
- `extensions_used`

### Example Commands

```text
als validate ./fixtures/core-flow.jsonl --level core --format jsonl --report text
als validate ./fixtures/governance/ --level governance --format directory --report json
type events.jsonl | als validate - --level audit --format jsonl --report json
```

## Compliance Test Suite

ALS Conformance Framework v0.1 defines a Compliance Test Suite composed of:

1. schema tests
2. golden test cases
3. reference test vectors
4. negative test vectors
5. extension handling tests

### Test Suite Structure

The compliance suite SHOULD be organized as:

```text
compliance/
  levels/
    core/
    audit/
    governance/
    enterprise/
  golden/
  vectors/
  negative/
  reports/
```

### Test Suite Categories

#### Schema Tests

Schema tests verify that objects and event envelopes conform to the published ALS schemas.

#### Golden Test Cases

Golden test cases verify that a complete known-good flow produces the expected event chain and required attributes.

#### Reference Test Vectors

Reference test vectors provide minimal deterministic payloads used by validators and SDKs to confirm interoperable behavior.

#### Negative Test Vectors

Negative vectors confirm that validators correctly reject missing fields, broken references, invalid enumerations, and incomplete flows.

#### Extension Handling Tests

Extension handling tests confirm that unknown but well-formed extension fields do not break validation when extensions are permitted by the selected profile.

## Golden Test Cases

The following golden test cases are REQUIRED for v0.1:

### G-CORE-001: Minimal Task Execution

Flow:

- Agent Identity registered
- Session started
- Task created
- Action executed
- Outcome recorded

Expected result:

- valid Level 1 conformance

### G-AUDIT-001: Task with Cost and Resource Change

Flow:

- Level 1 flow
- Cost recorded
- Resource Modification recorded
- Session ended

Expected result:

- valid Level 2 conformance

### G-GOV-001: Approval-Gated Action

Flow:

- Task created
- Action marked `requires_approval=true`
- Approval recorded
- Action executed or completed
- Outcome recorded

Expected result:

- valid Level 3 conformance

### G-GOV-002: Risk-Assessed Action

Flow:

- Task created
- Action executed
- Risk assessed
- Outcome recorded

Expected result:

- valid Level 3 conformance

### G-ENT-001: End-to-End Governed Workflow

Flow:

- Agent Identity
- Session
- Task
- Action
- Approval
- Risk
- Cost
- Resource Modification
- Outcome
- Session end
- correlation fields preserved across all events

Expected result:

- valid Level 4 conformance

## Reference Test Vectors

Reference test vectors MUST be machine-readable and versioned.

Each vector SHOULD contain:

- vector identifier
- declared conformance level
- input corpus
- expected validation result
- expected warnings
- expected extension policy

### Example Reference Vector Structure

```json
{
  "vector_id": "V-CORE-001",
  "level": "core",
  "input_format": "jsonl",
  "expected_status": "pass",
  "expected_errors": [],
  "expected_warnings": [],
  "events": []
}
```

### Negative Vector Requirements

The v0.1 negative set SHOULD include:

- missing required envelope fields
- missing required object fields
- invalid reference objects
- invalid enumerated values
- broken task-to-session relationships
- missing approval for approval-required action
- missing resource modification for claimed durable side effect

## Certification Process

The ALS Conformance Framework supports two certification modes:

1. Self-Attested Conformance
2. Independently Reviewed Conformance

### Self-Attested Conformance

A self-attested claim MUST include:

- implementation name
- implementation version
- claimed conformance level
- ALS specification version
- validation date
- validator version
- list of declared extensions

### Independently Reviewed Conformance

An independently reviewed claim SHOULD include all self-attestation data plus:

- certifier identity
- review scope
- evidence bundle reference
- golden test report reference

### Public Claim Format

An implementation claiming ALS compatibility SHOULD publish a conformance statement containing:

- `ALS Conformance Framework v0.1`
- claimed level
- supported ALS version
- supported profiles or extensions
- validation method

## Certification Criteria Summary

| Level | Minimum Criteria |
| --- | --- |
| Level 1: ALS Core | Pass schema, presence, and basic referential tests for Agent, Session, Task, Action, Outcome flows |
| Level 2: ALS Audit | Pass Level 1 plus cost, resource modification, ordering, and session close tests |
| Level 3: ALS Governance | Pass Level 2 plus approval and risk policy-flow tests |
| Level 4: ALS Enterprise | Pass Level 3 plus end-to-end correlation, multi-system consistency, and implementation profile requirements |

## Implementation Profiles

Implementations MAY publish profiles such as:

- `als-core-self-attested`
- `als-audit-reviewed`
- `als-governance-otel`
- `als-enterprise-multisystem`

Profiles MUST NOT weaken the requirements of the underlying conformance level they claim.

## Relationship to Existing ALS RFCs

This framework is aligned with:

- RFC-0001 ALS Core Model
- RFC-0002 ALS Cost Accounting Model
- RFC-0003 ALS Approval Model
- RFC-0004 ALS Risk Model
- RFC-0005 ALS Resource Modification Model
- RFC-0006 ALS <-> OpenTelemetry Semantic Mapping

If a conflict arises between a local implementation shortcut and the normative semantics of the ALS RFC series, the ALS RFC semantics MUST take precedence for conformance claims.

## Ecosystem Adoption Guidance

To encourage adoption, ecosystem participants SHOULD use the framework in the following ways:

### Vendors

Vendors SHOULD make explicit conformance claims and publish validation artifacts.

### Enterprise Buyers

Enterprise buyers SHOULD procure against a named conformance level rather than informal compatibility claims.

### Tooling Authors

Tooling authors SHOULD use `als validate`, golden test cases, and reference vectors as stable integration targets.

### Open Source Projects

Open source projects SHOULD adopt Level 1 early and progress incrementally toward higher levels as governance features mature.

## Versioning Strategy

Conformance Framework v0.1 is the initial compliance model.

Future versions MAY:

- refine certification language
- add new profiles
- add new golden vectors
- tighten ambiguous rules

Future minor versions SHOULD preserve backward compatibility in validator behavior where feasible. Major versions MAY revise conformance levels or certification structure if necessary.

## Security Considerations

Conformance claims are trust signals and therefore attractive targets for misrepresentation.

Validators and certifiers SHOULD:

1. record validator version
2. record schema version
3. preserve evidence bundles where independent review is claimed
4. avoid certifying incomplete flows as higher-level compatibility

Self-attested compatibility MUST NOT be represented as independently reviewed compatibility.

## Conformance Statement Example

```text
ExampleVendor Agent Runtime 2.4.1 conforms to ALS Conformance Framework v0.1
at Level 3: ALS Governance, against ALS spec version 0.1.0, using self-attested
validation with validator version 0.1.0 and no declared semantic extensions.
```

## References

- RFC-0001 ALS Core Model
- RFC-0002 ALS Cost Accounting Model
- RFC-0003 ALS Approval Model
- RFC-0004 ALS Risk Model
- RFC-0005 ALS Resource Modification Model
- RFC-0006 ALS <-> OpenTelemetry Semantic Mapping
