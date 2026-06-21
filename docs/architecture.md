# Agent Ledger SDK Architecture

## Overview

`agent-ledger-sdk` is the canonical Python reference implementation for the Agent Ledger Standard (ALS).

Its design goal is simple:

- Stripe simplicity for the developer API
- Datadog observability for emitted telemetry
- OpenTelemetry compatibility for deployment into existing stacks

## Module Layout

- [agentledger/ledger.py](E:\ALS\agentledger\ledger.py): primary public API
- [agentledger/models.py](E:\ALS\agentledger\models.py): ALS domain models
- [agentledger/schemas.py](E:\ALS\agentledger\schemas.py): lightweight validation layer
- [agentledger/emitters.py](E:\ALS\agentledger\emitters.py): JSON and stream emitters
- [agentledger/storage.py](E:\ALS\agentledger\storage.py): SQLite, memory, and REST persistence
- [agentledger/otel.py](E:\ALS\agentledger\otel.py): OpenTelemetry export model

## Data Flow

1. A developer calls `Ledger.track(...)`.
2. The SDK creates ALS Task, Action, Cost, and Outcome records.
3. Optional Approval and Risk records are created when requested.
4. Each record is wrapped in a valid ALS event envelope.
5. Events are validated before emission.
6. Events are written to in-memory storage and optional SQLite or REST backends.
7. The SDK exports JSON and OpenTelemetry-compatible trace structures.

## Design Choices

### Simple by Default

The default path requires no configuration:

```python
from agentledger import Ledger

ledger = Ledger()
ledger.track(task="generate_report", tool="openai", cost=0.12, outcome="success")
```

### Explicit ALS Semantics

The reference implementation does not collapse everything into logs. It preserves first-class ALS semantics for:

- task lifecycle
- action execution
- approval checkpoints
- risk assessment
- cost attribution
- final outcomes

### OTel Deployment Model

The SDK emits OpenTelemetry-compatible span dictionaries so teams can route ALS data into existing observability pipelines without changing the ALS semantic model.

### Storage Model

- Memory storage supports immediate usage and testing.
- SQLite supports local persistence and debugging.
- REST storage supports remote ingestion gateways.

## Non-Goals

This SDK does not implement:

- authentication
- billing systems
- workflow orchestration
- a user interface

