# RFC-0003: ALS Approval Model

## Status

Draft

## Summary

This RFC defines the ALS approval model for explicit authorization, rejection, conditions, expiry, and revocation of agent work.

## Problem Statement

High-impact agent actions often require human or policy-mediated approval. Today, approval evidence is scattered across ticketing systems, workflow engines, UI prompts, and provider-specific guardrail layers. That fragmentation weakens accountability.

## Design Goals

The ALS approval model MUST:

1. attach approval records to accountable subjects
2. record who decided and when
3. distinguish approval, rejection, conditions, expiry, and revocation
4. preserve policy basis and justification

## Non-Goals

This RFC does not:

- mandate a single policy language
- require all systems to use human approvals
- replace workflow-specific routing logic

## Specification

An Agent Approval record MUST include:

- `approval_id`
- `subject_ref`
- `decision`
- `decided_at`
- `decider`
- `justification`

An Agent Approval record SHOULD include:

- `policy_basis`
- `conditions`
- `expires_at`
- revocation metadata

### Decision Values

Standard decisions SHOULD include:

- `approved`
- `rejected`
- `approved_with_conditions`
- `expired`
- `revoked`

### Separation of Duties

For high-risk workflows, implementations SHOULD support separation of duties between the acting agent and the approving principal.

### Approval Scope

Approvals MAY attach to:

- sessions
- tasks
- actions
- resource modifications

Implementations SHOULD choose the narrowest subject that preserves accountability clarity.

## Versioning Strategy

Additional decision values MAY be introduced as extensions or minor-version additions when they do not conflict with existing semantics.

## Compatibility Strategy

Framework-native approval checkpoints, human interrupt nodes, MCP approval hooks, and provider guardrail steps SHOULD map to the ALS approval model without loss of accountable subject reference.

## Migration Strategy

Organizations MAY start by recording binary approvals and later add conditions, expiry, and revocation once policy systems mature.

## Security Considerations

Approval records SHOULD be authenticated, tamper-evident, and timestamped. High-assurance environments SHOULD support signer identity verification and immutable retention.

