from agentledger import Ledger


ledger = Ledger(sqlite_path="agentledger.db")

result = ledger.track(
    task="generate_report",
    tool="openai",
    cost=0.12,
    outcome="success",
    tokens=842,
    approval_status="approved",
    risk_level="low",
)

print(result["json"])
print(result["otel"])

