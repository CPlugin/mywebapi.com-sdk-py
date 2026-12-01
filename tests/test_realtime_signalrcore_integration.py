"""Reconnect against the real ``signalrcore`` and a tiny local SignalR server.

Skipped unless ``signalrcore`` and ``websockets`` are installed (the CI job
installs neither; run it locally with ``pip install signalrcore websockets``).
The server speaks just enough of the SignalR JSON protocol: negotiate,
handshake, stream invocations answered with one item, and a forced close.
"""
from __future__ import annotations

import asyncio
import json
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

pytest.importorskip("signalrcore.hub.negotiation")  # signalrcore 1.x layout
websockets = pytest.importorskip("websockets")

from signalrcore.hub.negotiation import NegotiationHandler

from cplugin_webapi_sdk.realtime import MT5RealtimeClient

SEP = "\x1e"


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class _Server:
    def __init__(self) -> None:
        self.http_port = _free_port()
        self.ws_port = _free_port()
        self.connections: list = []
        self.auth_headers: list[str | None] = []
        self.received: list[tuple[int, dict]] = []
        self.loop: asyncio.AbstractEventLoop | None = None
        self._ready = threading.Event()

    def start(self) -> None:
        server = self

        class Negotiate(BaseHTTPRequestHandler):
            def do_POST(self):
                server.auth_headers.append(self.headers.get("Authorization"))
                body = json.dumps(
                    {
                        "negotiateVersion": 1,
                        "connectionId": "c",
                        "connectionToken": f"t{len(server.auth_headers)}",
                        "availableTransports": [
                            {"transport": "WebSockets", "transferFormats": ["Text", "Binary"]}
                        ],
                    }
                ).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self._http = HTTPServer(("127.0.0.1", self.http_port), Negotiate)
        threading.Thread(target=self._http.serve_forever, daemon=True).start()

        async def handler(ws):
            self.connections.append(ws)
            index = len(self.connections)
            await ws.recv()  # protocol handshake
            await ws.send("{}" + SEP)
            try:
                async for raw in ws:
                    for part in raw.split(SEP):
                        if not part:
                            continue
                        message = json.loads(part)
                        self.received.append((index, message))
                        if message.get("type") == 4:  # stream invocation: answer one item
                            item = {"type": 2, "invocationId": message["invocationId"], "item": f"item-{index}"}
                            await ws.send(json.dumps(item) + SEP)
            except Exception:  # noqa: BLE001 - the test closes connections on purpose
                pass

        def run() -> None:
            self.loop = asyncio.new_event_loop()

            async def main() -> None:
                async with websockets.serve(handler, "127.0.0.1", self.ws_port):
                    self._ready.set()
                    await asyncio.Future()

            self.loop.run_until_complete(main())

        threading.Thread(target=run, daemon=True).start()
        assert self._ready.wait(5)

    def drop_connection(self, index: int) -> None:
        asyncio.run_coroutine_threadsafe(self.connections[index].close(), self.loop).result(5)

    def stop(self) -> None:
        self._http.shutdown()
        self.loop.call_soon_threadsafe(self.loop.stop)


def _wait(predicate, timeout: float = 10.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.05)
    return predicate()


def test_server_drop_reconnects_with_a_new_token_and_restores_everything(monkeypatch):
    server = _Server()
    server.start()

    # * The server answers negotiate and the socket on two ports; point the
    # *   socket URL at the second one. Everything after that is signalrcore's own.
    original = NegotiationHandler.negotiate

    def negotiate(self):
        url, headers, response = original(self)
        return url.replace(f":{server.http_port}", f":{server.ws_port}"), headers, response

    monkeypatch.setattr(NegotiationHandler, "negotiate", negotiate)

    counter = iter(range(1, 100))
    rt = MT5RealtimeClient(
        base_url=f"http://127.0.0.1:{server.http_port}",
        token_factory=lambda: f"tok{next(counter)}",
        trade_platform="tp",
        reconnect_delays=(0.0, 0.2),
    )
    events: list[str] = []
    rt.on_reconnecting(lambda: events.append("reconnecting"))
    rt.on_reconnected(lambda: events.append("reconnected"))
    rt.on_closed(lambda: events.append("closed"))
    items: list = []
    try:
        rt.start()
        rt.subscribe_to_deals()
        rt.subscribe_to_ticks("EURUSD")
        rt.stream_ticks("EURUSD").subscribe({"next": items.append, "complete": print, "error": print})
        assert _wait(lambda: items == ["item-1"])

        server.drop_connection(0)

        assert _wait(lambda: "reconnected" in events)
        assert _wait(lambda: items == ["item-1", "item-2"])
        assert events == ["reconnecting", "reconnected"]
        assert server.auth_headers == ["Bearer tok1", "Bearer tok2"]
        replayed = [
            (m.get("target"), m.get("arguments"))
            for index, m in server.received
            if index == 2 and m.get("type") in (1, 4)
        ]
        assert replayed == [
            ("SubscribeToDeals", []),
            ("SubscribeToTicks", ["EURUSD"]),
            ("StreamTicks", ["EURUSD"]),
        ]
    finally:
        rt.stop()
        server.stop()
    assert events[-1] == "closed"
