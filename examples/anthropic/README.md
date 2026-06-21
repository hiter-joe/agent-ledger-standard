# ALS Example: Anthropic MCP Ecosystem Mapping

This example shows how an Anthropic-centered MCP deployment maps into ALS.

## Mapping

- orchestration agent -> Agent Identity
- MCP interaction window -> Agent Session
- MCP tool use -> Agent Action
- policy checkpoint -> Agent Approval
- safety assessment -> Agent Risk
- terminal result -> Agent Outcome

## Example Flow

1. An analysis agent opens a session for a research task.
2. The agent invokes MCP tools for document retrieval and summarization.
3. Access to a restricted resource triggers a policy review step.
4. Approval and Risk records capture the decision and rationale.
5. The completed task emits an Outcome linked to the session and actions.

## Implementation Notes

- MCP server names and resource URIs SHOULD be preserved.
- Provider-specific model metadata MAY be stored in provenance or extension fields.
- Durable MCP resource writes SHOULD also emit Resource Modification records.

