"""Entrypoint for running the Agent Blame hosted service."""

from __future__ import annotations

from .http_api import run_server


def main() -> None:
    server = run_server()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

