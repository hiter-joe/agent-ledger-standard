# RFC-0002: ALS Cost Accounting Model

## Status

Draft

## Summary

This RFC defines how ALS represents cost attributable to agent work, including monetary expenditure, token usage, compute consumption, latency, storage, and external service charges.

## Problem Statement

Agent systems increasingly combine model inference, tool execution, storage, orchestration, and third-party services. Existing billing records are fragmented and provider-specific, which makes cost governance difficult across vendors and frameworks.

## Design Goals

The ALS cost model SHOULD:

1. support multiple cost dimensions
2. allow attribution to sessions, tasks, actions, or outcomes
3. normalize units without hiding provider-specific references
4. support both real-time and post-hoc accounting

## Non-Goals

This RFC does not:

- define a universal pricing engine
- require providers to disclose proprietary pricing formulas
- mandate a single currency or billing cadence

## Specification

An Agent Cost record MUST include:

- a stable `cost_id`
- a `subject_ref`
- `recorded_at`
- `cost_type`
- `quantity`
- `unit`

An Agent Cost record SHOULD include:

- `monetary_amount`
- `currency`
- token usage details
- external billing reference
- provider attribution

### Cost Types

Implementations SHOULD support cost types such as:

- `tokens_input`
- `tokens_output`
- `model_inference`
- `tool_runtime`
- `storage`
- `network_egress`
- `human_review`
- `external_service`

### Attribution Rules

- Session-level costs MAY summarize aggregate run cost.
- Task-level costs SHOULD capture work-unit attribution.
- Action-level costs SHOULD be used for precise chargeback or optimization.
- Outcome-level costs MAY capture retrospective cost summaries.

## Versioning Strategy

New cost types MAY be added in minor versions. Existing cost types MUST NOT change meaning within the same major version.

## Compatibility Strategy

Provider-native billing IDs SHOULD be preserved as references. OpenTelemetry metrics MAY be correlated, but ALS remains the semantic source for accountability-grade cost attribution.

## Migration Strategy

Implementations MAY begin by emitting monetary totals only, then progressively add token, compute, storage, and human review costs as systems mature.

## Security and Compliance Considerations

Cost data MAY reveal sensitive operational patterns. Implementations SHOULD control access, retain billing provenance, and preserve enough fidelity for audit and chargeback.

