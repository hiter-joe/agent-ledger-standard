# RFC-0006: ALS <-> OpenTelemetry Semantic Mapping

## Status

Draft

## Abstract

This RFC defines the normative semantic mapping between the Agent Ledger Standard (ALS) and OpenTelemetry (OTel).

Its purpose is to make ALS deployable inside existing observability ecosystems without sacrificing ALS accountability semantics. The mapping defined here allows agent accountability records to flow through OpenTelemetry-native pipelines, collectors, storage systems, analytics platforms, and security review workflows.

This RFC is intended for:

- Enterprise Architects
- Platform Engineers
- Security Teams
- AI Infrastructure Teams

ALS and OpenTelemetry are complementary. OpenTelemetry provides a general-purpose telemetry substrate for traces, metrics, logs, resources, and propagation. ALS provides a vendor-neutral accountability model for AI agents. This RFC specifies how the ALS object model MUST map onto OTel resources, traces, spans, events, metrics, and attributes.

## Motivation

Enterprise AI systems are already deployed into platforms that rely on OpenTelemetry-based observability. These environments commonly forward telemetry through the OpenTelemetry Collector into tools such as Datadog, Grafana, New Relic, and Honeycomb.

Without a formal mapping:

- ALS records remain isolated from existing observability infrastructure
- organizations must build custom ingest paths for agent accountability
- security and compliance teams cannot correlate agent actions with system traces
- platform teams cannot operationalize ALS with existing dashboards and pipelines
- framework-specific telemetry fragments remain difficult to normalize

This RFC addresses that gap by making ALS deployable as an OpenTelemetry-compatible semantic extension for AI agents.

## Design Goals

The ALS <-> OTel mapping defined by this RFC MUST:

1. preserve ALS accountability semantics
2. fit naturally into existing OTel traces, spans, events, metrics, and resources
3. support end-to-end correlation across AI runtimes, tools, approvals, and outcomes
4. minimize adoption friction for existing OpenTelemetry deployments
5. support backend portability across multiple observability vendors

The mapping SHOULD:

1. favor stable semantic conventions over vendor-specific fields
2. preserve compatibility with existing W3C Trace Context and OTel propagation
3. allow progressive adoption from basic tracing to full accountability telemetry
4. support both low-friction and high-assurance deployments

The mapping MAY:

1. be emitted directly by an ALS SDK
2. be derived by an OTel processor from ALS event envelopes
3. coexist with framework-native spans and logs

## Non-Goals

This RFC does not:

- replace the ALS core data model
- replace the OpenTelemetry Specification
- require all ALS records to be represented only as traces
- standardize vendor-specific dashboards or query languages
- require disclosure of sensitive payloads beyond ALS policy requirements

## ALS Object Model

This RFC applies the mapping to the following ALS objects:

1. Agent
2. Session
3. Task
4. Action
5. Approval
6. Cost
7. Risk
8. Outcome
9. Resource Modification

### Agent

Agent identifies the acting software, supervisory entity, or delegated actor. It carries stable identity, type, version, provenance, and model metadata.

### Session

Session defines a bounded execution context for an agent run and groups tasks, actions, and related records.

### Task

Task represents an intended unit of work and is the primary top-level accountable work item.

### Action

Action represents an externally relevant step such as model inference, tool call, API request, state transition, or resource access.

### Approval

Approval expresses an explicit decision point attached to a subject such as an action or task.

### Cost

Cost records attributable usage and expenditure, such as tokens, compute, latency-derived units, or monetary charges.

### Risk

Risk captures assessed or inferred risk associated with a subject.

### Outcome

Outcome records the result status and material summary of work performed.

### Resource Modification

Resource Modification records a durable side effect on a file, record, configuration object, database, or similar target.

## OpenTelemetry Mapping

### Mapping Principles

The following principles apply:

1. ALS MUST remain the semantic source of accountability truth.
2. OpenTelemetry MUST serve as the transport and observability substrate where used.
3. ALS producers SHOULD preserve stable identifiers as OTel attributes.
4. Implementations SHOULD keep Task as the top-level trace boundary when a task concept exists.
5. Implementations MAY emit additional spans for framework-native execution detail, provided ALS semantics remain recoverable.

### Canonical Mapping Table

| ALS Concept | Primary OTel Surface | Secondary OTel Surface | Required Mapping Guidance |
| --- | --- | --- | --- |
| Agent | Resource | Attribute | Agent identity MUST be attached to the OTel Resource and SHOULD also be copied onto root spans when cross-resource querying is needed. |
| Session | Attribute | Span / Trace correlation | Session identifiers MUST be represented as correlation attributes. A Session MAY map to a root span when no distinct Task boundary exists. |
| Task | Trace | Root Span Attributes | A Task SHOULD map to an OTel Trace. The root span SHOULD carry task identity and high-level work semantics. |
| Action | Span | Attribute | An Action SHOULD map to an OTel Span. Each Action span MUST preserve ALS action type and target/tool identity. |
| Approval | Span Event | Attribute | An Approval SHOULD map to a span event attached to the governing action or task span. Approval status MUST be emitted as an attribute on that event. |
| Cost | Span Attribute | Metric | Cost SHOULD map to span attributes for per-action attribution and MAY also emit OTel metrics for aggregation and alerting. |
| Risk | Span Event | Attribute / Metric | Risk SHOULD map to a span event and SHOULD also be represented as attributes for searchability. Risk score MAY emit as a metric where aggregation is useful. |
| Outcome | Trace Attribute | Span Event | Outcome SHOULD map to root trace attributes and MAY also be emitted as an event at task completion. |
| Resource Modification | Span Event | Attribute | Resource modification SHOULD be attached to the causative Action span as an event and MUST indicate whether a durable side effect occurred. |

### Trace Model

The canonical trace model for ALS over OTel is:

- Task -> Trace
- Action -> Span
- Approval -> Span Event
- Cost -> Span Attribute
- Outcome -> Trace Attribute

Additional guidance:

- Agent -> Resource
- Session -> Trace or root-span correlation attribute
- Risk -> Span Event plus Attribute
- Resource Modification -> Span Event plus Attribute

### Mapping Details by ALS Object

#### Agent -> Resource

An ALS Agent MUST map to OTel Resource attributes whenever possible. The acting agent identity SHOULD be present on every trace produced by that agent runtime.

Recommended placement:

- OTel Resource for stable runtime identity
- root span attributes for backend query convenience

#### Session -> Trace Correlation

An ALS Session MUST be preserved as a stable identifier in OTel attributes. If the runtime does not expose a distinct Task boundary, Session MAY act as the trace boundary.

Recommended attributes:

- `als.session.id`
- `als.session.status`
- `als.session.parent_id`

#### Task -> Trace

An ALS Task SHOULD map to a single OTel trace. The trace root span SHOULD represent the top-level accountable work unit and SHOULD carry task identity, objective classification, and outcome summary.

#### Action -> Span

An ALS Action SHOULD map to a span under the task trace. Action spans MUST preserve:

- action type
- tool or target identity
- action status
- acting agent correlation
- trace context continuity

#### Approval -> Span Event

An ALS Approval SHOULD be attached as a span event to the action span or root span governing the approved subject. If the approval governs the whole task, it SHOULD be attached to the root span.

#### Cost -> Span Attribute and Metric

An ALS Cost SHOULD be recorded as span attributes on the action or task span to which it applies. For aggregate monitoring, the same values MAY also emit as OTel metrics.

#### Risk -> Span Event and Attribute

An ALS Risk SHOULD emit as a span event and SHOULD also expose `risk.level` and `risk.score` as searchable attributes on the relevant span.

#### Outcome -> Trace Attribute

An ALS Outcome SHOULD be stored on the root span as a terminal attribute representing the accountable result of the task. Outcome MAY also emit as a completion event.

#### Resource Modification -> Span Event

An ALS Resource Modification SHOULD be recorded on the causative action span as an event. If a durable side effect occurred, `resource.modified` MUST be set to `true` on that span.

## Semantic Conventions

This section defines the baseline semantic conventions for ALS over OpenTelemetry.

### Core Attributes

The following attributes are defined by this RFC:

| Attribute | Type | Requirement | Description |
| --- | --- | --- | --- |
| `agent.id` | string | MUST | Stable ALS agent identifier. |
| `agent.name` | string | SHOULD | Human-readable agent display name. |
| `agent.version` | string | SHOULD | Agent software or definition version. |
| `task.id` | string | MUST | Stable ALS task identifier. |
| `task.type` | string | SHOULD | Task classification or kind. |
| `action.type` | string | MUST | Normalized ALS action type. |
| `action.tool` | string | SHOULD | Primary tool, model provider, API, or resource target name. |
| `cost.tokens` | integer | SHOULD | Token count attributable to the current span or trace. |
| `cost.usd` | double | SHOULD | Monetary cost in USD attributable to the current span or trace. |
| `approval.status` | string | MUST when approval exists | Approval decision value such as `approved` or `rejected`. |
| `risk.score` | double | SHOULD | Normalized numeric risk score when available. |
| `risk.level` | string | SHOULD | ALS-normalized risk level. |
| `outcome.result` | string | MUST when outcome exists | Final task or span result such as `succeeded` or `failed`. |
| `resource.modified` | boolean | MUST when a durable side effect exists | Indicates that the action caused durable resource change. |

### Extended Recommended Attributes

Implementations SHOULD also consider:

| Attribute | Type | Description |
| --- | --- | --- |
| `als.session.id` | string | Stable ALS session identifier. |
| `als.session.status` | string | ALS session status. |
| `als.event.type` | string | Original ALS event type when preserving envelope provenance. |
| `als.spec.version` | string | ALS specification version used by the producer. |
| `approval.justification` | string | Short approval rationale when policy permits. |
| `risk.category` | string | Risk category such as security, privacy, or financial. |
| `resource.id` | string | Stable modified resource identifier. |
| `resource.operation` | string | Modification operation such as create, update, or delete. |

### Naming Rules

Implementations MUST follow these rules:

1. Standard attributes defined in this RFC MUST use the exact names specified.
2. Implementations SHOULD use lower-case dotted attribute names.
3. Vendor-specific extensions MAY use their own namespaces but MUST NOT redefine the meaning of standard attributes.

## Event Flow

The canonical event flow is:

1. A Task starts a Trace.
2. Each Action creates a Span.
3. Approval records attach as Span Events.
4. Cost records attach as Span Attributes and MAY emit Metrics.
5. Risk records attach as Span Events and searchable Attributes.
6. Resource Modifications attach as Span Events and set `resource.modified=true`.
7. Outcome writes terminal attributes to the Trace root span.

### Normative Flow Model

- Task -> Trace
- Action -> Span
- Approval -> Span Event
- Cost -> Span Attribute
- Outcome -> Trace Attribute

Implementations SHOULD keep this model unless a documented alternative is required by framework constraints.

## Collector Architecture

ALS over OpenTelemetry is intended to fit within standard collector pipelines.

### Reference Flow

`ALS SDK -> OpenTelemetry Collector -> Datadog -> Grafana -> New Relic -> Honeycomb`

This flow is logical rather than exclusive. A deployment MAY send to one or more backends in parallel.

### Architecture Model

#### ALS SDK

The ALS SDK MUST generate ALS-native events and SHOULD emit an OTel-compatible representation with the semantic conventions defined in this RFC.

#### OpenTelemetry Collector

The OpenTelemetry Collector SHOULD act as the normalization and routing layer. It MAY:

- receive spans directly from ALS-aware SDKs
- ingest ALS events and transform them into OTel telemetry
- enrich telemetry with environment metadata
- fan out to multiple destinations

#### Observability Backends

Datadog, Grafana, New Relic, and Honeycomb MAY ingest the resulting telemetry without requiring ALS-specific transport changes, provided the semantic attributes are preserved.

### Collector Responsibilities

Collectors SHOULD:

1. preserve trace context
2. preserve ALS semantic attributes
3. avoid lossy transformation of approval, risk, and outcome data
4. support backend fan-out without semantic drift

Collectors MUST NOT silently rename standard ALS semantic attributes defined by this RFC.

## Example Implementations

### OpenAI Agent

Recommended mapping:

- OpenAI agent definition -> Agent Resource attributes
- run -> Task Trace
- tool invocation or model step -> Action Span
- guardrail or approval gate -> Approval Span Event
- model or tool charge -> Cost Span Attribute
- final response -> Outcome Trace Attribute

Example attributes:

- `agent.id=agt_openai_support`
- `agent.name=support-triage-agent`
- `agent.version=1.3.0`
- `task.id=tsk_123`
- `task.type=support_resolution`
- `action.type=tool_call`
- `action.tool=openai`
- `cost.tokens=842`
- `cost.usd=0.12`
- `outcome.result=succeeded`

### Anthropic Agent

Recommended mapping:

- Anthropic-integrated agent -> Agent Resource
- run -> Task Trace
- tool or model step -> Action Span
- safety review -> Risk Event
- human checkpoint -> Approval Event
- final completion -> Outcome Trace Attribute

Example attributes:

- `agent.id=agt_claude_research`
- `task.type=document_analysis`
- `action.type=model_inference`
- `action.tool=anthropic`
- `risk.level=moderate`
- `approval.status=approved`
- `outcome.result=succeeded`

### MCP Tool Call

Recommended mapping:

- MCP host agent -> Agent Resource
- work unit -> Task Trace
- MCP tool call -> Action Span
- MCP resource write -> Resource Modification Event

Example attributes and events:

- `action.type=tool_call`
- `action.tool=mcp.filesystem.write`
- `resource.modified=true`
- `resource.operation=update`
- `resource.id=file:///workspace/config.yaml`

### LangGraph Workflow

Recommended mapping:

- graph run -> Task Trace
- node execution -> Action Span
- interrupt node -> Approval Event
- checkpoint persistence -> Resource Modification Event or Attribute
- terminal node -> Outcome Trace Attribute

Example attributes:

- `agent.id=agt_langgraph_compliance`
- `task.type=compliance_review`
- `action.type=state_transition`
- `approval.status=approved`
- `outcome.result=partial`

### CrewAI Workflow

Recommended mapping:

- crew kickoff -> Task Trace or Session-correlated trace group
- crew member activity -> Action Spans
- manager review -> Approval Event
- aggregate token or provider cost -> Cost attributes on root and child spans
- final crew deliverable -> Outcome Trace Attribute

Example attributes:

- `agent.id=agt_crewai_manager`
- `task.type=multi_agent_research`
- `action.type=delegate_task`
- `cost.usd=0.47`
- `outcome.result=succeeded`

## Backend Query and Operational Guidance

Observability platforms SHOULD be able to answer questions such as:

- Which agent generated the highest-risk actions?
- Which tasks incurred the highest cost?
- Which approvals preceded resource modifications?
- Which tool calls led to failed outcomes?

To support these use cases, producers SHOULD ensure the following query pivots are always present:

- `agent.id`
- `task.id`
- `action.type`
- `outcome.result`

For governed environments, producers SHOULD also emit:

- `approval.status`
- `risk.level`
- `resource.modified`

## Security Considerations

Because ALS carries accountability semantics, the mapped OTel telemetry is security-sensitive.

Implementations SHOULD:

1. minimize raw sensitive content
2. prefer references and digests where possible
3. preserve enough metadata for audit and incident response
4. control access to traces containing approval or risk metadata

Collectors and backends MUST be configured so that standard ALS attributes are not stripped when they are required for compliance, supervision, or incident investigation.

## Migration Strategy

Existing OpenTelemetry deployments can adopt ALS progressively.

### Phase 1: Attribute Enrichment

Existing spans SHOULD begin by adding ALS semantic attributes:

- `agent.id`
- `task.id`
- `action.type`
- `outcome.result`

This phase requires minimal pipeline change.

### Phase 2: Trace Normalization

Platform teams SHOULD standardize Task as Trace and Action as Span where feasible. Framework-native spans MAY remain in place as long as ALS root semantics are preserved.

### Phase 3: Governance Signal Adoption

Security and compliance workflows SHOULD add:

- Approval as Span Events
- Risk as Span Events and Attributes
- Resource Modification as Span Events

### Phase 4: Cost and Analytics Rollup

Cost SHOULD be added as span attributes and MAY additionally emit as OTel metrics for backend alerting, chargeback, and optimization.

### Phase 5: Collector Standardization

Organizations SHOULD codify ALS semantic preservation in their OpenTelemetry Collector configurations so multiple backends receive consistent accountability telemetry.

### Migration Rules

1. Existing OTel trace IDs MAY be preserved.
2. Existing service names MAY remain unchanged.
3. Existing vendor exporters MAY remain unchanged.
4. ALS semantic attributes MUST be added consistently once adopted.
5. Teams SHOULD avoid backend-specific field names when a standard ALS semantic convention exists.

## Compatibility Considerations

This RFC is compatible with:

- RFC-0001 ALS Core Model
- RFC-0002 ALS Cost Accounting Model
- RFC-0003 ALS Approval Model
- RFC-0004 ALS Risk Model
- RFC-0005 ALS Resource Modification Model

If a conflict exists between local observability conventions and ALS accountability semantics, producers SHOULD preserve ALS semantics and expose local conventions through extension fields rather than redefining standard attributes.

## Conformance

An implementation claiming conformance with this RFC MUST:

1. preserve the Task -> Trace and Action -> Span mapping unless a documented exception exists
2. emit the standard semantic conventions defined in this RFC when the corresponding ALS records exist
3. preserve stable ALS identifiers as OTel attributes
4. preserve approval, cost, risk, outcome, and modification semantics without redefining their meaning

An implementation SHOULD:

1. emit Agent data on OTel Resources
2. route through the OpenTelemetry Collector when multi-backend fan-out is required
3. preserve both ALS and OTel trace context for cross-system debugging

## References

- OpenTelemetry Specification
- W3C Trace Context
- RFC-0001 ALS Core Model
- RFC-0002 ALS Cost Accounting Model
- RFC-0003 ALS Approval Model
- RFC-0004 ALS Risk Model
- RFC-0005 ALS Resource Modification Model
