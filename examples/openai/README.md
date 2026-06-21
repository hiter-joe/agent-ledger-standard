# ALS Example: OpenAI Agents Mapping

This example shows how an OpenAI Agents-style run maps into ALS.

## Mapping

- agent definition -> Agent Identity
- run -> Agent Session
- tool call -> Agent Action
- guardrail or approval checkpoint -> Agent Approval and Agent Risk
- final response -> Agent Outcome

## Example Flow

1. A support triage agent is registered as an Agent Identity.
2. A user request starts an Agent Session.
3. The run creates a Task to resolve an account issue.
4. The agent calls a CRM lookup tool, recorded as an Action.
5. A refund action exceeds policy threshold and triggers Approval plus Risk records.
6. The final disposition is written as an Outcome.

## Implementation Notes

- Provider-native run IDs SHOULD be preserved as external references.
- Trace IDs SHOULD be reused when available.
- Tool arguments containing secrets SHOULD be redacted or replaced with references.

