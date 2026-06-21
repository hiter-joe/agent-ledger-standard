# ALS Example: CrewAI Mapping

This example shows how role-based multi-agent collaboration maps to ALS.

## Mapping

- crew member -> Agent Identity
- crew kickoff -> Agent Session
- assigned objective -> Agent Task
- collaboration or tool step -> Agent Action
- manager validation -> Agent Approval
- final deliverable -> Agent Outcome

## Example Flow

1. A research crew starts a session.
2. Separate role agents receive tasks for discovery, analysis, and synthesis.
3. Each role emits actions for tool use and intermediate outputs.
4. A manager agent reviews the final recommendation before release.
5. The completed deliverable is captured as an Outcome.

## Implementation Notes

- Session and task parentage SHOULD be used to represent delegation chains.
- Manager or supervisor agents SHOULD be distinct identities when accountability boundaries matter.
- Shared costs MAY be attributed at both task and session level for rollup analysis.
