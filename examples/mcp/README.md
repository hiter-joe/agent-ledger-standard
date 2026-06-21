# ALS Example: MCP Tool and Resource Accountability

This example demonstrates a protocol-neutral MCP mapping.

## Mapping

- MCP client host -> Agent Identity
- client execution run -> Agent Session
- tool invocation -> Agent Action with `tool_call`
- resource read -> Agent Action with `resource_read`
- resource write -> Agent Action plus Resource Modification

## Example Flow

1. A local coding agent session begins.
2. The agent calls an MCP tool to inspect repository state.
3. The agent reads a resource containing deployment policy.
4. The agent writes a configuration file through a tool-backed mutation path.
5. The write produces both an Action and a Resource Modification record.

## Implementation Notes

- Resource URIs SHOULD remain stable across events.
- Approval MAY attach directly to the action or to the resulting resource modification.
- OpenTelemetry trace context SHOULD be reused when the MCP host already emits traces.

