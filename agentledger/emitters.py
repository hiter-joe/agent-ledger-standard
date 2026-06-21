"""Emit ALS events to streams and serialized formats."""

from __future__ import annotations

import json
from typing import Any, Callable, Dict, Iterable, List


class JsonEmitter:
    """Serialize ALS events as JSON lines."""

    def emit(self, events: Iterable[Dict[str, Any]]) -> str:
        return "\n".join(json.dumps(event, sort_keys=True) for event in events)


class EventStreamEmitter:
    """Push ALS events to in-process subscribers."""

    def __init__(self) -> None:
        self._subscribers: List[Callable[[Dict[str, Any]], None]] = []

    def subscribe(self, handler: Callable[[Dict[str, Any]], None]) -> None:
        self._subscribers.append(handler)

    def emit(self, event: Dict[str, Any]) -> None:
        for handler in self._subscribers:
            handler(event)

