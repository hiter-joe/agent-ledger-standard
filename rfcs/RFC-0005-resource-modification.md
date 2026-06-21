# RFC-0005: ALS Resource Modification Model

## Status

Draft

## Summary

This RFC defines how ALS records durable side effects applied to resources by agents.

## Problem Statement

The most consequential behavior of an agent is often not the reasoning step but the side effect: a file changed, a database updated, a deployment pushed, a permission altered, or a configuration rewritten. Most frameworks log tool calls, but fewer standardize what changed in a portable, auditable form.

## Design Goals

The ALS resource modification model MUST:

1. capture durable side effects
2. attribute modifications to causative actions
3. describe the target resource and operation type
4. support before and after references where available
5. enable review and rollback evidence

## Non-Goals

This RFC does not:

- require storage of full resource contents
- prescribe a universal diff format
- replace source control or change management systems

## Specification

An Agent Resource Modification record MUST include:

- `modification_id`
- `action_id`
- `resource`
- `operation`
- `occurred_at`
- `change_summary`

An Agent Resource Modification record SHOULD include:

- `before_ref`
- `after_ref`
- content digests
- reviewer references
- rollback references

### Operation Values

Standard operations SHOULD include:

- `create`
- `update`
- `delete`
- `move`
- `permission_change`
- `configuration_change`

### Resource Coverage

Resources MAY include:

- files
- databases
- object storage items
- APIs with durable state change
- configuration assets
- identity or permission objects

### Correlation Rule

Every resource modification MUST reference the ALS action that caused it, directly or through a documented derived-action mechanism.

## Versioning Strategy

New operation types MAY be added in minor versions provided their meaning is clear and non-conflicting.

## Compatibility Strategy

Framework-native tool results, source-control commits, MCP resource writes, and deployment system changes SHOULD map into this model using stable resource references and operation semantics.

## Migration Strategy

Implementations MAY start with coarse change summaries and action links, then add before/after references, digests, reviewer metadata, and rollback references in later phases.

## Security Considerations

Resource modification records are high-value audit evidence. Implementations SHOULD ensure integrity, protect sensitive resource identifiers when needed, and preserve enough context for incident reconstruction.

