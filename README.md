# Agent Ledger Standard (ALS)

ALS is the Accountability Layer of the Agent Economy.

It is an open standard for recording what AI agents did, what they changed, what they cost, who approved them, what risks they created, and what outcomes they produced.

ALS exists because enterprises are moving from prompt-response systems to autonomous systems with side effects. Once agents can call tools, write code, change records, touch infrastructure, and spend money, intelligence alone is not enough. Organizations need accountability.

## The Problem ALS Solves

Today, agent activity is fragmented across traces, logs, workflow state, audit tables, provider exports, and custom application data.

That fragmentation creates serious operational problems:

- platform teams cannot quickly answer what an agent actually did
- security teams cannot reliably reconstruct what an agent changed
- enterprises cannot prove who approved a high-impact action
- cost, risk, and side effects are not represented in a portable way
- switching frameworks or vendors breaks accountability continuity

ALS provides a shared semantic layer for agent accountability across runtimes, frameworks, providers, and governance systems.

## Why Agent Accountability Matters

The next wave of enterprise AI adoption will not be limited by model quality alone. It will be limited by whether organizations can trust autonomous systems inside real operating environments.

That trust depends on being able to answer a few simple questions:

1. What did the agent do?
2. What did it change?
3. Who approved it?
4. What did it cost?
5. What risk did it create?

ALS is designed to make those questions answerable in a standard, machine-readable, vendor-neutral way.

## What ALS Includes

ALS currently includes:

- core RFCs for the ALS object model, cost, approval, risk, and resource modification
- JSON Schemas for entities and event envelopes
- an OpenTelemetry semantic mapping RFC
- a conformance framework with four compatibility levels
- a Python reference SDK
- Agent Blame, the first hosted service concept built on top of ALS

## ALS and OpenTelemetry

ALS is complementary to OpenTelemetry.

OpenTelemetry provides the telemetry substrate for traces, metrics, logs, resources, and propagation. ALS provides accountability semantics for AI agents.

In practice:

- OpenTelemetry answers how telemetry moves through existing observability systems
- ALS answers what agent work means in accountable business and operational terms

The canonical ALS-to-OTel mapping is defined in [RFC-0006-otel-semantic-mapping.md](E:\ALS\rfcs\RFC-0006-otel-semantic-mapping.md), including:

- Task -> Trace
- Action -> Span
- Approval -> Span Event
- Cost -> Span Attribute
- Outcome -> Trace Attribute

ALS is not a replacement for OpenTelemetry. It is the accountability semantic layer that can sit on top of it.

## What Is Agent Blame?

Agent Blame is the first hosted-service wedge on top of ALS.

Think of it as `git blame` for AI agents.

It is built for the first urgent customer: an enterprise AI platform team investigating an incident and trying to answer:

1. What did the agent do?
2. What did it change?
3. Who approved it?

The current MVP supports:

- ALS event ingest
- ALS event storage
- ALS event search
- timeline view by agent, task, or session
- resource modification view
- approval history view
- OpenTelemetry export

See [docs/agent-blame.md](E:\ALS\docs\agent-blame.md).

## Repository Layout

- [rfcs](E:\ALS\rfcs): normative ALS RFCs
- [schemas](E:\ALS\schemas): JSON Schemas for entities and events
- [agentledger](E:\ALS\agentledger): Python reference SDK
- [agent_blame](E:\ALS\agent_blame): Agent Blame hosted-service prototype
- [docs](E:\ALS\docs): design, product, and background documents
- [governance](E:\ALS\governance): governance and contribution documents
- [examples](E:\ALS\examples): sample integrations and usage patterns
- [tests](E:\ALS\tests): current Python test suite

## Current RFCs

- [RFC-0001: ALS Core Model](E:\ALS\rfcs\RFC-0001-core-model.md)
- [RFC-0002: ALS Cost Accounting Model](E:\ALS\rfcs\RFC-0002-cost-accounting.md)
- [RFC-0003: ALS Approval Model](E:\ALS\rfcs\RFC-0003-approval-model.md)
- [RFC-0004: ALS Risk Model](E:\ALS\rfcs\RFC-0004-risk-model.md)
- [RFC-0005: ALS Resource Modification Model](E:\ALS\rfcs\RFC-0005-resource-modification.md)
- [RFC-0006: ALS <-> OpenTelemetry Semantic Mapping](E:\ALS\rfcs\RFC-0006-otel-semantic-mapping.md)
- [RFC-0007: ALS Conformance Framework v0.1](E:\ALS\rfcs\RFC-0007-conformance-framework.md)

## Current Maturity

ALS is early, but it is already more than a concept:

- the specification exists
- the schemas exist
- the conformance framework exists
- the Python SDK exists
- the first product wedge exists

This repository is best understood as an early public standard and reference implementation effort, not yet a mature production foundation release.

## Start Here

If you are new to ALS, read these in order:

1. [GETTING_STARTED.md](E:\ALS\GETTING_STARTED.md)
2. [WHY_ALS.md](E:\ALS\WHY_ALS.md)
3. [ROADMAP.md](E:\ALS\ROADMAP.md)

Then go deeper with:

1. [RFC-0001-core-model.md](E:\ALS\rfcs\RFC-0001-core-model.md)
2. [RFC-0006-otel-semantic-mapping.md](E:\ALS\rfcs\RFC-0006-otel-semantic-mapping.md)
3. [RFC-0007-conformance-framework.md](E:\ALS\rfcs\RFC-0007-conformance-framework.md)

## Project Goal

The long-term goal of ALS is not to become just another open-source repository.

The goal is to become the standard way the ecosystem represents accountable agent activity across runtimes, enterprises, and infrastructure providers.

