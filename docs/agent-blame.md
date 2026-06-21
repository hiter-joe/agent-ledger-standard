# Agent Blame

Agent Blame is the first hosted service built on top of ALS.

Its job is narrow on purpose. It answers three incident questions instantly:

1. What did the agent do?
2. What did it change?
3. Who approved it?

This is not an agent framework, workflow builder, governance suite, or marketplace. It is a system of record for agent-side effects and approvals during incident investigation.

## First Customer

The first customer is an enterprise AI platform team investigating incidents in production or near-production agent workflows.

Typical triggering events:

- an agent changed a configuration unexpectedly
- an agent spent more than expected
- an agent touched customer or internal records
- an action was taken without a clear approval trail
- a security or reliability incident requires reconstruction

## Product Surface

The MVP service supports:

- ALS event ingest
- ALS event storage
- ALS event search
- timeline view by agent, task, or session
- resource modification view
- approval history view
- OpenTelemetry-compatible export

## API

### Ingest

`POST /v1/events`

Accepts a single ALS event or:

```json
{
  "events": []
}
```

### Search

`GET /v1/events/search?q=...&event_type=...&subject_id=...&agent_id=...`

### Timeline

`GET /v1/timeline?agent_id=...`

Also supports `task_id` and `session_id`.

### Resource Modifications

`GET /v1/resources/modifications?resource_id=...`

### Approval History

`GET /v1/approvals/history?subject_id=...`

### OpenTelemetry Export

`GET /v1/otel/export?task_id=...`

## Architecture

The MVP is intentionally simple:

`ALS producers -> Agent Blame ingest API -> SQLite event store -> incident query APIs -> OTel export`

This keeps the product aligned with the likely first deployment shape:

- internal platform team
- small number of agent runtimes
- strong incident response need
- low tolerance for platform sprawl

## Why This Is the Right Wedge

Agent Blame is not trying to solve all governance problems.

It solves the first urgent one: when something goes wrong, teams need a fast and legible answer to who acted, what changed, and whether the action was approved.

That is the smallest product on top of ALS that is both operationally valuable and category-defining.

