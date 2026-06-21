import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from agentledger.storage import RestStorage


class _Handler(BaseHTTPRequestHandler):
    events = []

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)
        self.__class__.events.append(json.loads(body.decode("utf-8")))
        self.send_response(200)
        self.end_headers()

    def log_message(self, format, *args):  # noqa: A003
        return


class RestStorageTests(unittest.TestCase):
    def test_rest_storage_posts_json(self) -> None:
        _Handler.events = []
        server = HTTPServer(("127.0.0.1", 0), _Handler)
        thread = threading.Thread(target=server.serve_forever)
        thread.daemon = True
        thread.start()
        try:
            storage = RestStorage(f"http://127.0.0.1:{server.server_port}/events")
            storage.store({"event_id": "evt_1", "event_type": "als.agent.task.created", "occurred_at": "now"})
            self.assertEqual(_Handler.events[-1]["event_id"], "evt_1")
        finally:
            server.shutdown()
            thread.join()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
