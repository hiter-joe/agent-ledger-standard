# Compatibility

ALS is designed to integrate with the current agent ecosystem rather than displace it.

## Compatibility Strategy

ALS defines a semantic accountability layer. It does not attempt to replace:

- execution protocols
- orchestration frameworks
- observability pipelines
- policy engines

Instead, ALS provides normalized records that those systems can emit, enrich, and consume.

## OpenTelemetry

ALS and OpenTelemetry are complementary.

- ALS Session SHOULD correlate to an OpenTelemetry trace or root span.
- ALS Task SHOULD correlate to a span, span group, or logical work unit.
- ALS Action MAY be represented as a span, event, or correlated log record.
- ALS Cost, Risk, Approval, and Outcome records SHOULD reuse trace context when available.

ALS adds accountability semantics that OpenTelemetry does not define natively.

## MCP

ALS is directly compatible with MCP because MCP exposes tools, resources, and interaction boundaries that map naturally to accountability records.

- MCP host or client agent -> Agent Identity
- MCP runtime interaction window -> Agent Session
- MCP tool invocation -> Agent Action
- MCP resource mutation -> Agent Resource Modification
- MCP approval checkpoint -> Agent Approval

Implementations SHOULD preserve MCP server names, tool names, and resource URIs.

## OpenAI Agents

ALS can represent OpenAI Agents constructs using the following mapping:

- agent definition -> Agent Identity
- run -> Agent Session
- item or tool call -> Agent Action
- handoff -> Agent Action with delegation semantics
- guardrail or approval gate -> Agent Approval and Agent Risk
- final result -> Agent Outcome

Provider-specific IDs MAY be preserved as external references or extension fields.

## Anthropic MCP Ecosystem

ALS compatibility with Anthropic-centered deployments follows from MCP compatibility.

Anthropic-integrated tool use, MCP servers, and orchestration boundaries MAY be mapped to the same ALS core model without requiring a separate provider-specific standard.

## LangGraph

ALS maps well onto graph-oriented orchestration:

- graph definition -> Agent Identity provenance
- graph run -> Agent Session
- node execution -> Agent Action
- state transition -> Agent Action with `state_transition`
- interrupt or review step -> Agent Approval
- terminal result -> Agent Outcome

Persisted checkpoints SHOULD be captured as resource modifications or referenced action outputs.

## CrewAI

ALS supports role-based multi-agent orchestration:

- crew member -> Agent Identity
- crew kickoff -> Agent Session
- assigned responsibility -> Agent Task
- tool usage or collaboration step -> Agent Action
- manager review -> Agent Approval
- completion report -> Agent Outcome

Parent-child relationships in sessions and tasks SHOULD be used to express hierarchy.

## Migration Strategy

Implementations can migrate to ALS in stages:

1. Correlate framework-native runs to ALS sessions.
2. Normalize actions for tools, API calls, and state transitions.
3. Attach approval and risk records to high-impact actions.
4. Add cost and resource modification events for durable side effects.
5. Publish conformance claims against ALS profiles.

## Compatibility Rules

- Producers MUST preserve the semantics of core ALS fields.
- Consumers SHOULD ignore unknown extension fields.
- Mappings SHOULD preserve native identifiers as references when possible.
- Extensions MAY add framework-specific metadata but MUST NOT replace core accountability concepts.

