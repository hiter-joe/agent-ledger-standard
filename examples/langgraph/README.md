# ALS Example: LangGraph Mapping

This example shows how graph-based orchestration maps to ALS.

## Mapping

- graph definition -> Agent Identity provenance
- graph run -> Agent Session
- node execution -> Agent Action
- checkpoint transition -> Agent Action or Resource Modification
- interrupt for human review -> Agent Approval
- final state -> Agent Outcome

## Example Flow

1. A graph run starts for a multi-step compliance review.
2. Retrieval, reasoning, and action-selection nodes each emit Actions.
3. State persistence emits checkpoint references.
4. A human interrupt approves an external notification action.
5. The run finishes with an Outcome linked to the session.

## Implementation Notes

- Checkpoint state SHOULD be referenced rather than duplicated when large.
- Parent-child task structures MAY be used for subgraphs or delegated branches.
- Risk assessments SHOULD attach to the action or task that triggered review.

