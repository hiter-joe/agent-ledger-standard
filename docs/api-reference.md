# API Reference

## `Ledger`

Primary developer-facing class exported from `agentledger`.

### Constructor

```python
Ledger(
    *,
    agent: Optional[Agent] = None,
    sqlite_path: Optional[str] = None,
    rest_endpoint: Optional[str] = None,
    service_name: str = "agentledger-sdk",
    session_id: Optional[str] = None,
)
```

### `track`

```python
track(
    *,
    task: str,
    tool: str,
    cost: float,
    outcome: str,
    risk_level: Optional[str] = None,
    risk_category: str = "operational",
    approval_status: Optional[str] = None,
    approval_justification: str = "approved by policy",
    tokens: Optional[int] = None,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]
```

Creates a compact ALS lifecycle for a task and returns:

- generated ALS objects
- emitted ALS events
- JSON export
- OpenTelemetry-compatible export

### `export_json`

```python
export_json(events: Optional[List[Dict[str, Any]]] = None) -> str
```

Serializes ALS events as JSON lines.

### `export_otel`

```python
export_otel(events: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]
```

Converts ALS events into OpenTelemetry-compatible span dictionaries.

### `list_events`

```python
list_events() -> List[Dict[str, Any]]
```

Returns in-memory ALS events in emission order.

## Supporting Classes

### `Agent`

Represents the acting agent identity, including provenance and version metadata.

### `SQLiteStorage`

Stores ALS events locally in SQLite.

### `RestStorage`

POSTs ALS event payloads to a remote HTTP endpoint.

### `EventStreamEmitter`

Pushes events to in-process subscribers for streaming workflows.

