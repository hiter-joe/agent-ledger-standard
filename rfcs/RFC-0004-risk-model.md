# RFC-0004: ALS Risk Model

## Status

Draft

## Summary

This RFC defines the ALS risk model for recording assessed or inferred risk associated with agent work.

## Problem Statement

Agent systems operate across domains with varying safety, privacy, financial, legal, and operational impact. Without a normalized risk record, organizations cannot reliably express why an action required review, why a policy intervened, or how residual risk was accepted.

## Design Goals

The ALS risk model SHOULD:

1. support normalized risk levels
2. support multiple risk categories
3. preserve assessment time and assessor identity
4. allow controls and residual risk to be recorded
5. attach risk to any accountable subject

## Non-Goals

This RFC does not:

- prescribe a universal risk scoring formula
- replace enterprise risk methodologies
- certify legal or regulatory sufficiency by itself

## Specification

An Agent Risk record MUST include:

- `risk_id`
- `subject_ref`
- `risk_level`
- `risk_category`
- `assessed_at`
- `assessor`

An Agent Risk record SHOULD include:

- `likelihood`
- `impact`
- `controls`
- `residual_risk_level`

### Risk Levels

Standard risk levels SHOULD include:

- `informational`
- `low`
- `moderate`
- `high`
- `critical`

### Risk Categories

Categories MAY include:

- privacy
- security
- financial
- legal
- compliance
- safety
- operational
- reputational

## Versioning Strategy

New categories MAY be added without breaking compatibility. Existing levels MUST preserve semantic ordering and intent across a major version.

## Compatibility Strategy

Provider-native safety or guardrail scores MAY be retained as extension fields. Enterprise policy engines MAY map their internal scales to ALS normalized levels for portable reporting.

## Migration Strategy

Implementations MAY begin with coarse categorical and level-based assessments, then add likelihood, controls, and residual risk as governance systems mature.

## Security and Compliance Considerations

Risk records MAY become evidence in compliance reviews, incident response, or supervisory processes. Implementations SHOULD preserve rationale and integrity, especially for high-risk actions.

