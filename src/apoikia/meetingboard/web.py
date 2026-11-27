"""Loopback HTTP server and single-file export.

The server exposes exactly two resources: the page and the board as JSON. It
serves no other file, and refuses requests whose Host header is not a loopback
name, which blocks DNS-rebinding access from other websites.
"""

from __future__ import annotations

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

from .github import GitHubError
from .providers import BoardProvider

PAGE = Path(__file__).with_name("page.html")
DATA_SLOT = '<script id="board-data" type="application/json">null</script>'
LOOPBACK_HOSTS = {"127.0.0.1", "localhost", "[::1]"}


def _json_for_script(value: Any) -> str:
    """JSON that is safe inside a ``<script>`` element."""
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def export_page(board: dict[str, Any], page: Path = PAGE) -> str:
    """Return the page with the board embedded, usable without the server."""
    html = page.read_text(encoding="utf-8")
    if DATA_SLOT not in html:
        raise RuntimeError("The page has no data slot; export is not possible.")
    filled = DATA_SLOT.replace("null", _json_for_script(board))
    return html.replace(DATA_SLOT, filled)


def make_handler(provider: BoardProvider, page: Path = PAGE) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        server_version = "meetingboard"

        def do_GET(self) -> None:  # noqa: N802 (name imposed by http.server)
            host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
            if host not in LOOPBACK_HOSTS:
                self._send(HTTPStatus.FORBIDDEN, "text/plain", b"Loopback access only.")
                return
            url = urlsplit(self.path)
            if url.path == "/":
                self._send(HTTPStatus.OK, "text/html; charset=utf-8", page.read_bytes())
            elif url.path == "/api/board":
                self._board(refresh="refresh" in parse_qs(url.query))
            else:
                self._send(HTTPStatus.NOT_FOUND, "text/plain", b"Not found.")

        def _board(self, *, refresh: bool) -> None:
            try:
                body, status = provider.get(refresh=refresh), HTTPStatus.OK
            except GitHubError as exc:
                body, status = {"error": str(exc)}, HTTPStatus.BAD_GATEWAY
            self._send(status, "application/json", json.dumps(body).encode())

        def _send(self, status: HTTPStatus, content_type: str, body: bytes) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            pass  # Request lines would only clutter the terminal.

    return Handler


def serve(provider: BoardProvider, port: int) -> ThreadingHTTPServer:
    """Create a server bound to the loopback interface only."""
    return ThreadingHTTPServer(("127.0.0.1", port), make_handler(provider))
