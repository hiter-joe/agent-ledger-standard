# Roadmap

This roadmap describes the intended development path for ALS from early standard to ecosystem infrastructure.

The phases are sequential in strategic importance, even if some implementation work overlaps in practice.

## Phase 1: Agent Accountability Standard

Objective:

Define a stable, vendor-neutral accountability model for AI agents.

Scope:

- core ALS RFCs
- JSON Schemas
- semantic conventions
- compatibility guidance
- conformance framework

Success criteria:

- the core object model is stable enough for external review
- schemas are versioned and machine-consumable
- conformance levels are clear enough for vendors to make claims
- ALS can be explained in one sentence as an accountability standard, not a product bundle

Why this phase matters:

Without a clear standard, every downstream implementation becomes proprietary and ecosystem adoption stalls.

## Phase 2: Reference SDKs

Objective:

Make ALS easy to emit, validate, store, and export in real software systems.

Scope:

- Python reference SDK
- validation tooling
- event generation helpers
- storage backends
- OpenTelemetry-compatible export

Future expansion:

- additional reference SDKs in languages commonly used for agent infrastructure
- conformance fixtures and test vectors
- `als validate` implementation

Success criteria:

- developers can generate valid ALS events in minutes
- SDKs are simple enough for rapid embedding in frameworks and internal platforms
- validation and export tooling lower integration friction substantially

Why this phase matters:

Standards spread through usable reference tooling, not specification prose alone.

## Phase 3: Agent Blame

Objective:

Build the first clear product wedge on top of ALS.

Scope:

- ALS ingest API
- ALS event storage
- event search
- timeline investigation
- resource modification view
- approval history view
- OpenTelemetry export path

First customer:

- enterprise AI platform teams
- security and incident response teams
- internal platform operators investigating autonomous actions

Success criteria:

- a team can use Agent Blame to answer what the agent did, what it changed, and who approved it
- the product proves ALS has operational value beyond standards work
- the product sharpens which parts of ALS matter most in practice

Why this phase matters:

ALS becomes durable when it powers a painful real workflow, not just when it is well specified.

## Phase 4: Ecosystem Integrations

Objective:

Make ALS portable across the existing AI and observability ecosystem.

Scope:

- OpenTelemetry pipeline integration
- framework integrations
- provider integrations
- collector/exporter patterns
- compatibility examples for OpenAI, Anthropic MCP, LangGraph, CrewAI, and related ecosystems

Success criteria:

- multiple upstream producers can emit ALS
- multiple downstream systems can consume ALS
- enterprise teams can adopt ALS incrementally without replacing current infrastructure

Why this phase matters:

ALS becomes a standard only when independent producers and consumers converge on it.

## Near-Term Priorities

The most important near-term work is:

1. strengthen the Python SDK and validator path
2. make Agent Blame easy to run and evaluate
3. produce conformance fixtures and golden test cases
4. tighten the OpenTelemetry integration story
5. recruit real design partners and ecosystem feedback

## What This Roadmap Does Not Assume

This roadmap does not assume:

- a giant platform suite
- a governance cloud product
- a workflow builder
- a marketplace strategy

ALS should become indispensable by solving accountability well, not by expanding scope too early.

