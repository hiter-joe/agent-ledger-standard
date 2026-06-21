# Contributing

Thank you for contributing to ALS.

ALS is intended to become a foundation-grade standard, so contributions are evaluated not only for correctness but also for interoperability, clarity, neutrality, and long-term maintainability.

## Ways to Contribute

- report ambiguities or inconsistencies
- propose schema improvements
- suggest compatibility mappings
- contribute examples and implementation feedback
- author or review RFCs
- improve governance and conformance guidance

## Contribution Expectations

Contributors SHOULD:

- prioritize vendor neutrality
- preserve backward compatibility where possible
- justify normative changes with interoperability need
- provide migration guidance for breaking proposals
- distinguish editorial changes from semantic changes

## Pull Request Guidelines

Pull requests SHOULD:

1. explain the problem being solved
2. identify whether the change is editorial or normative
3. describe compatibility impact
4. include schema and documentation updates where relevant
5. include example updates if behavior changes materially

## RFC Requirements

A proposal MUST use the RFC process if it:

- changes required fields
- changes normative semantics
- introduces new standard event types
- adds or changes conformance profiles
- changes governance or versioning policy materially

RFCs SHOULD include:

- problem statement
- design goals
- non-goals
- specification
- versioning impact
- compatibility strategy
- migration strategy
- security considerations

## Compatibility Discipline

Contributors MUST NOT introduce changes that silently redefine existing required fields within the same major version.

Unknown fields SHOULD remain safely ignorable by consumers.

## Review Criteria

Changes are typically reviewed for:

- semantic clarity
- implementation feasibility
- portability across ecosystems
- security and privacy implications
- backward compatibility

## Community Norms

Please engage with curiosity, evidence, and respect. High-quality standards work depends on clear disagreement without hostility.

