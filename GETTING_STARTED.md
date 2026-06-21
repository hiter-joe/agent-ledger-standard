# Getting Started

This guide gets you oriented with ALS in under five minutes.

## 1. Understand What ALS Is

ALS is an open standard for recording accountable AI agent activity.

It describes:

- who the agent is
- what task it was performing
- what action it took
- what it changed
- what it cost
- who approved it
- what outcome it produced

If you want the short rationale first, read [WHY_ALS.md](E:\ALS\WHY_ALS.md).

## 2. Read the Core Spec

Start with:

- [RFC-0001-core-model.md](E:\ALS\rfcs\RFC-0001-core-model.md)

Then, depending on what you care about:

- [RFC-0006-otel-semantic-mapping.md](E:\ALS\rfcs\RFC-0006-otel-semantic-mapping.md)
- [RFC-0007-conformance-framework.md](E:\ALS\rfcs\RFC-0007-conformance-framework.md)

## 3. Run the Python Reference SDK

The repository includes a Python SDK in [agentledger](E:\ALS\agentledger).

Minimal usage:

```python
from agentledger import Ledger

ledger = Ledger()

result = ledger.track(
    task="generate_report",
    tool="openai",
    cost=0.12,
    outcome="success"
)
```

This creates ALS task, action, cost, and outcome events, and exports JSON plus OpenTelemetry-compatible data.

See:

- [docs/quickstart.md](E:\ALS\docs\quickstart.md)
- [examples/quickstart.py](E:\ALS\examples\quickstart.py)

## 4. Run the Test Suite

From the repository root:

```bash
python -m unittest discover -s tests
```

This validates the current Python SDK and Agent Blame prototype behavior.

## 5. Explore Agent Blame

Agent Blame is the first product wedge on top of ALS.

It is built for incident investigation and answers:

1. What did the agent do?
2. What did it change?
3. Who approved it?

Relevant files:

- [agent_blame](E:\ALS\agent_blame)
- [docs/agent-blame.md](E:\ALS\docs\agent-blame.md)

## 6. Know Where to Go Next

If you are:

- a standards reader: start in [rfcs](E:\ALS\rfcs)
- a developer: start in [agentledger](E:\ALS\agentledger)
- a platform team: read [docs/agent-blame.md](E:\ALS\docs\agent-blame.md)
- a prospective adopter: read [ROADMAP.md](E:\ALS\ROADMAP.md)

## Current State

ALS is early but real.

Today the repository includes:

- RFCs
- schemas
- a conformance framework
- a Python reference SDK
- Agent Blame, the first hosted-service prototype

The fastest way to understand ALS is to read the core RFC, run the SDK, and inspect the events it emits.

