from agentledger import Ledger


ledger = Ledger(rest_endpoint="http://localhost:8080/als/events")

ledger.track(
    task="summarize_ticket",
    tool="anthropic",
    cost=0.03,
    outcome="success",
    tokens=215,
)

