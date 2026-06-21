# ALS v0.1.0

ALS v0.1.0 is the first public release of the Agent Ledger Standard.

This release establishes the initial standard, reference schemas, conformance model, Python SDK, and the first product wedge built on top of ALS.

## Highlights

- Introduces the ALS core model for agent accountability
- Publishes JSON Schemas for ALS entities and event envelopes
- Defines ALS <-> OpenTelemetry semantic mapping
- Introduces ALS Conformance Framework v0.1
- Ships the first Python reference SDK
- Ships Agent Blame, the first hosted-service prototype on top of ALS
- Adds public release documentation for onboarding and roadmap context

## Included in This Release

### Standards

- `RFC-0001`: ALS Core Model
- `RFC-0002`: ALS Cost Accounting Model
- `RFC-0003`: ALS Approval Model
- `RFC-0004`: ALS Risk Model
- `RFC-0005`: ALS Resource Modification Model
- `RFC-0006`: ALS <-> OpenTelemetry Semantic Mapping
- `RFC-0007`: ALS Conformance Framework v0.1

### Schemas

- ALS event envelope schema
- entity schemas for agent, session, task, action, approval, risk, cost, outcome, and resource modification
- event schemas for standard ALS event types

### Reference Implementations

- `agentledger`: Python reference SDK
- `agent_blame`: incident investigation service prototype

### Documentation

- rewritten public `README.md`
- `WHY_ALS.md`
- `GETTING_STARTED.md`
- `ROADMAP.md`
- `REPOSITORY_AUDIT.md`

## Why This Release Matters

ALS v0.1.0 is the first repository state that can be evaluated as a real open standard effort rather than a concept note.

It gives early adopters:

- a shared accountability vocabulary
- machine-readable schemas
- a conformance framework for compatibility claims
- a simple Python SDK for event generation
- a concrete incident-investigation product wedge

## Current Status

This is an early public release.

ALS v0.1.0 should be understood as:

- a serious standards and tooling foundation
- a developer-usable prototype
- not yet a mature ecosystem standard
- not yet a production-certified enterprise platform

## Recommended Next Steps

Near-term priorities after v0.1.0:

1. add validator tooling and conformance fixtures
2. strengthen Python packaging and release workflows
3. expand OpenTelemetry integration examples
4. make Agent Blame easier to deploy and evaluate
5. recruit design partners and ecosystem feedback

## Testing

Current Python tests can be run with:

```bash
python -m unittest discover -s tests
```

## Acknowledgment

ALS v0.1.0 marks the beginning of a broader effort to define the Accountability Layer of the Agent Economy.

