# Design Principles

ALS is governed by a small set of principles intended to preserve both rigor and ecosystem adoption.

## 1. Vendor Neutrality

ALS MUST remain independent of any single model provider, orchestration framework, cloud platform, or governance vendor.

No conforming implementation may require use of a proprietary runtime in order to emit or consume ALS records.

## 2. Accountability by Construction

ALS SHOULD model the records required to answer the core accountability questions:

- who acted
- under what authority
- against which target
- with what risk
- at what cost
- with what outcome

## 3. Transport and Storage Neutrality

ALS MUST NOT depend on a single transport or storage technology.

Implementations MAY transport ALS over traces, logs, event buses, webhooks, append-only stores, databases, or file exports, provided the normative record semantics are preserved.

## 4. Interoperability First

ALS SHOULD map cleanly onto existing ecosystems including OpenTelemetry, MCP, and major agent runtimes.

Where a conflict exists between ecosystem familiarity and needless novelty, ALS SHOULD prefer compatibility unless doing so would compromise accountability semantics.

## 5. Progressive Adoption

ALS SHOULD support incremental adoption.

An implementation MAY begin with sessions, tasks, and actions, and later add approvals, risk, cost, and resource modifications without invalidating earlier integrations.

## 6. Privacy and Security Awareness

ALS MUST support accountability without forcing indiscriminate disclosure of sensitive contents.

Implementations SHOULD prefer references, digests, redaction, access control, and policy-governed disclosure over raw unrestricted payload capture.

## 7. Stable Identity and Referential Integrity

ALS records MUST use stable identifiers and explicit references so that events emitted by different components can be correlated reliably.

Consumers SHOULD be able to reconstruct causal chains even when records arrive asynchronously or through different pipelines.

## 8. Extensibility Without Fragmentation

ALS MAY be extended, but extensions MUST NOT redefine core semantics incompatibly.

Extensions SHOULD be namespaced and documented with published schemas to avoid ecosystem drift.

## 9. Foundation-Grade Governance

ALS SHOULD evolve through open RFCs, explicit versioning, public discussion, and multi-stakeholder stewardship. The process MUST be understandable to both open-source contributors and enterprise adopters.

