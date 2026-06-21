# Repository Audit

This document summarizes the current repository structure and recommends cleanup before and after the first public GitHub release.

## Current Strengths

The repository already has the essential pieces of a serious standards project:

- RFC-based specification structure
- machine-readable schemas
- governance documents
- a reference SDK
- a product wedge on top of the standard
- tests

That is a strong foundation for a first public release.

## Current Structural Issues

### 1. Generated `__pycache__` Files Are Present

Current issue:

- Python cache artifacts are committed in [agentledger/__pycache__](E:\ALS\agentledger\__pycache__), [agent_blame/__pycache__](E:\ALS\agent_blame\__pycache__), and [tests/__pycache__](E:\ALS\tests\__pycache__)

Recommendation:

- remove all `__pycache__` directories before the first public release
- add a `.gitignore` entry for Python cache files and virtual environment artifacts

### 2. Top-Level Navigation Is Still Slightly Fragmented

Current issue:

- there are useful documents in `docs/`, but new users still need a clearer top-level release path

Recommendation:

- keep `README.md`, `GETTING_STARTED.md`, `WHY_ALS.md`, and `ROADMAP.md` at the top level
- treat them as the public entry path

### 3. Product and Standard Materials Are Mixed Without Strong Boundary Labels

Current issue:

- standards material and product wedge material are both present, but not yet clearly framed as separate layers

Recommendation:

- keep `rfcs/` and `schemas/` as the normative standard layer
- keep `agentledger/` as the reference implementation layer
- keep `agent_blame/` as the product wedge layer
- make that layering explicit in the README

### 4. Packaging Metadata Is Missing

Current issue:

- the Python SDK exists, but the repository is not yet packaged like a public Python project

Recommendation:

- add `pyproject.toml`
- add packaging and release metadata
- decide whether `agentledger` and `agent_blame` remain in one repo or eventually split

### 5. Conformance Assets Are Specified but Not Yet Materialized

Current issue:

- the conformance framework exists on paper, but there is no concrete `compliance/` directory with fixtures and vectors yet

Recommendation:

- add `compliance/`
- include golden fixtures
- include negative vectors
- include machine-readable validation reports once `als validate` exists

## Recommended Release-Era Layout

Recommended mental model:

```text
/
  README.md
  WHY_ALS.md
  GETTING_STARTED.md
  ROADMAP.md
  REPOSITORY_AUDIT.md
  rfcs/
  schemas/
  governance/
  docs/
  examples/
  agentledger/
  agent_blame/
  tests/
```

## Suggested Cleanup Before Public Release

Priority order:

1. remove `__pycache__` directories
2. add `.gitignore`
3. add Python packaging metadata
4. add license file
5. add `compliance/` skeleton
6. decide whether `ALS-RFC.md` remains as a summary draft or is retired in favor of RFCs

## Suggested Cleanup After First Public Release

1. split normative and non-normative docs more clearly
2. add release notes and changelog
3. add issue templates
4. add contribution guidance for RFC proposals specifically
5. add real conformance fixtures and validator tooling

## Bottom Line

The repository is already strong enough for an initial public release, but it still looks like an active working tree rather than a polished public standards repo.

The most important cleanup items are simple:

- remove generated files
- tighten entry-point docs
- make layering explicit
- add packaging and compliance assets next

