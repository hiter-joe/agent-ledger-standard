# Quickstart

## Install

This repository is a source-first reference implementation. From the repository root:

```bash
python -m unittest discover -s tests
```

## Basic Usage

```python
from agentledger import Ledger

ledger = Ledger()

result = ledger.track(
    task="generate_report",
    tool="openai",
    cost=0.12,
    outcome="success"
)
```

## Add Local Persistence

```python
ledger = Ledger(sqlite_path="agentledger.db")
```

## Add Remote Export

```python
ledger = Ledger(rest_endpoint="http://localhost:8080/als/events")
```

## Inspect Outputs

```python
print(result["events"])
print(result["json"])
print(result["otel"])
```

## Example

See [examples/quickstart.py](E:\ALS\examples\quickstart.py) for a complete runnable example.
