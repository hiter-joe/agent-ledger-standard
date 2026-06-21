import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.request import Request, urlopen

from agentledger import Ledger
from agent_blame.http_api import run_server
from agent_blame.service import AgentBlameService


class AgentBlameTests(unittest.TestCase):
    def _sample_events(self):
        ledger = Ledger()
        result = ledger.track(
            task="rotate_api_key",
            tool="mcp.secrets.write",
            cost=0.05,
            outcome="success",
            approval_status="approved",
            risk_level="moderate",
        )
        events = list(result["events"])
        action = result["action"]
        mod_event = {
            "spec_version": "0.1.0",
            "event_id": "evt_resource_1",
            "event_type": "als.agent.resource_modification.recorded",
            "event_version": "1.0.0",
            "occurred_at": events[-1]["occurred_at"],
            "subject_ref": {"type": "action", "id": action["action_id"]},
            "producer": events[0]["producer"],
            "data": {
                "spec_version": "0.1.0",
                "modification_id": "mod_1",
                "action_id": action["action_id"],
                "resource": {"resource_type": "secret", "resource_id": "secret://stripe/live_key"},
                "operation": "update",
                "occurred_at": events[-1]["occurred_at"],
                "change_summary": "rotated live key",
            },
        }
        events.append(mod_event)
        return events

    def test_service_ingest_search_and_views(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = str(Path(tmpdir) / "agent_blame.db")
            service = AgentBlameService(db_path)
            events = self._sample_events()
            response = service.ingest_events(events)
            self.assertEqual(response["accepted"], len(events))

            timeline = service.get_timeline(task_id=events[0]["data"]["task_id"])
            self.assertGreaterEqual(timeline["count"], 5)

            approvals = service.get_approval_history(subject_id=events[1]["data"]["action_id"])
            self.assertEqual(approvals["count"], 1)

            modifications = service.get_resource_modifications(resource_id="secret://stripe/live_key")
            self.assertEqual(modifications["count"], 1)

            exported = service.export_otel(task_id=events[0]["data"]["task_id"])
            self.assertEqual(exported["trace_model"]["task"], "trace")

    def test_http_api_ingest_and_search(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = str(Path(tmpdir) / "agent_blame.db")
            server = run_server(port=0, db_path=db_path)
            thread = threading.Thread(target=server.serve_forever)
            thread.daemon = True
            thread.start()
            try:
                base = f"http://127.0.0.1:{server.server_port}"
                body = json.dumps({"events": self._sample_events()}).encode("utf-8")
                request = Request(
                    f"{base}/v1/events",
                    data=body,
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urlopen(request) as response:
                    payload = json.loads(response.read().decode("utf-8"))
                self.assertGreater(payload["accepted"], 0)

                with urlopen(f"{base}/v1/events/search?event_type=als.agent.approval.recorded") as response:
                    search_payload = json.loads(response.read().decode("utf-8"))
                self.assertEqual(search_payload["count"], 1)
            finally:
                server.shutdown()
                thread.join()
                server.server_close()


if __name__ == "__main__":
    unittest.main()

