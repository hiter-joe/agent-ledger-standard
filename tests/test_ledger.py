import json
import tempfile
import unittest
from pathlib import Path

from agentledger import Ledger


class LedgerTests(unittest.TestCase):
    def test_track_generates_events_and_exports(self) -> None:
        ledger = Ledger()
        result = ledger.track(
            task="generate_report",
            tool="openai",
            cost=0.12,
            outcome="success",
            tokens=500,
            approval_status="approved",
            risk_level="low",
        )

        self.assertEqual(result["task"]["title"], "generate_report")
        self.assertEqual(result["action"]["target"]["id"], "openai")
        self.assertEqual(result["cost"]["monetary_amount"], 0.12)
        self.assertEqual(result["outcome"]["status"], "succeeded")
        self.assertEqual(len(result["events"]), 6)
        self.assertIn('"event_type": "als.agent.action.executed"', result["json"])
        self.assertEqual(result["otel"]["trace_model"]["task"], "trace")

    def test_sqlite_storage_persists_events(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = str(Path(tmpdir) / "agentledger.db")
            ledger = Ledger(sqlite_path=db_path)
            ledger.track(task="sync_crm", tool="openai", cost=0.22, outcome="success")
            self.assertEqual(len(ledger.sqlite.list_events()), 4)

    def test_export_otel_from_stored_events(self) -> None:
        ledger = Ledger()
        ledger.track(task="draft_email", tool="mcp-mailer", cost=0.01, outcome="success")
        otel_trace = ledger.export_otel()
        self.assertEqual(len(otel_trace["spans"]), 2)
        self.assertEqual(otel_trace["spans"][1]["attributes"]["action.type"], "tool_call")

    def test_event_stream_subscriber_receives_events(self) -> None:
        ledger = Ledger()
        seen = []
        ledger.stream.subscribe(seen.append)
        ledger.track(task="triage_ticket", tool="anthropic", cost=0.07, outcome="success")
        self.assertEqual(len(seen), 4)
        self.assertEqual(seen[0]["event_type"], "als.agent.task.created")


if __name__ == "__main__":
    unittest.main()

