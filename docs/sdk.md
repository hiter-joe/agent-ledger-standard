# SDK Documentation

## Philosophy

The reference SDK is built around one idea: developers should be able to emit accountability-grade telemetry with the same ease as application logs.

The SDK therefore favors:

- small APIs
- sensible defaults
- structured outputs
- direct OpenTelemetry compatibility

## What `Ledger.track()` Does

A single `track()` call emits a compact but useful ALS flow:

1. Task created
2. Action executed
3. Cost recorded
4. Approval recorded, if present
5. Risk assessed, if present
6. Outcome recorded

This keeps onboarding simple while preserving ALS semantics.

## Storage Backends

### In Memory

Always enabled. Useful for testing, notebooks, and immediate export.

### SQLite

Enable with:

```python
ledger = Ledger(sqlite_path="agentledger.db")
```

### REST

Enable with:

```python
ledger = Ledger(rest_endpoint="http://localhost:8080/als/events")
```

## Streaming

Subscribe to live events:

```python
events = []
ledger.stream.subscribe(events.append)
```

## OpenTelemetry Export

The SDK models:

- Task as Trace
- Action as Span
- Approval as Span Event
- Cost as Span Attribute
- Outcome as Trace Attribute

This makes ALS deployable inside existing observability stacks without erasing ALS semantics.

