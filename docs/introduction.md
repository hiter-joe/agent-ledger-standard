# Introduction

ALS, the Agent Ledger Standard, defines a shared accountability model for AI agent systems.

Its purpose is simple: if an agent can act, an ecosystem-standard way MUST exist to record who acted, in what context, with what authorization, at what risk, at what cost, and with what outcome.

## The Accountability Layer for the Agent Economy

The emerging agent economy will be composed of interacting software agents, human supervisors, orchestration frameworks, tool servers, data planes, and approval systems. In that environment, accountability cannot remain proprietary.

ALS establishes a neutral ledger vocabulary that works across:

- model providers
- agent frameworks
- tool protocols
- enterprise control systems
- observability platforms
- audit and compliance systems

## Core Model

ALS centers on nine core record types:

1. Agent Identity
2. Agent Session
3. Agent Task
4. Agent Action
5. Agent Approval
6. Agent Risk
7. Agent Cost
8. Agent Outcome
9. Agent Resource Modification

Together, these records form an auditable chain from intent to effect.

## Intended Audience

ALS is written for:

- framework authors
- agent platform teams
- model and API providers
- enterprise architects
- governance and risk teams
- standards contributors

## Normative Language

The key words MUST, SHOULD, and MAY in ALS documents are to be interpreted as described in RFC 2119 and RFC 8174 when they appear in all capitals.

## Relationship to Existing Standards

ALS complements, rather than replaces, adjacent standards.

- OpenTelemetry provides performance and execution observability.
- MCP provides a protocol for tools, resources, and agent context exchange.
- Frameworks such as LangGraph and CrewAI provide orchestration and runtime logic.

ALS adds shared accountability semantics across those systems.

