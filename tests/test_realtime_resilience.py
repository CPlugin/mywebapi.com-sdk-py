"""Reconnect, replay and stream continuation of the realtime clients.

Hermetic: ``signalrcore`` is replaced by a fake that mimics the parts of its
connection API the SDK relies on (``on``, ``on_open``, ``on_close``, ``start``,
``stop``, ``send``, ``stream`` and the ``access_token_factory`` option that is
asked for a token on every ``start()``).
"""

from __future__ import annotations

import threading
import time

import pytest

from cplugin_webapi_sdk import realtime
from cplugin_webapi_sdk.realtime import MT4RealtimeClient, MT5RealtimeClient
from cplugin_webapi_sdk.realtime_payloads import (
    MT4MarginControllingType,
    MT4MarginLevelType,
    MT4TradeCommand,
    MT4TradeMode,
    MT4TransactionType,
    MT4UpdateKind,
    MT5UpdateKind,
)


class FakeStreamHandler:
    def __init__(self, method, args):
        self.method = method
        self.args = args
        self.callbacks: dict = {}

    def subscribe(self, callbacks):
        self.callbacks = callbacks


class FakeConn:
    """One fake ``signalrcore`` connection; ``world`` is the shared test fixture."""

    def __init__(self, world, factory):
        self.world = world
        self.factory = factory
        self.handlers: dict[str, list] = {}
        self.sent: list = []
        self.streams: list[FakeStreamHandler] = []
        self.token = None
        self.running = False
        self._on_open = lambda: None
        self._on_close = lambda: None

    def on(self, event, handler):
        self.handlers.setdefault(event, []).append(handler)

    def on_open(self, cb):
        self._on_open = cb

    def on_close(self, cb):
        self._on_close = cb

    def start(self):
        # * Like AuthHubConnection.start(): a token for every start.
        self.token = self.factory()
        if self.world.fail_next_starts > 0:
            self.world.fail_next_starts -= 1
            raise RuntimeError("negotiate refused")
        self.running = True
        if self.world.auto_open:
            self._on_open()

    def stop(self):
        if self.running:
            self.running = False
            self._on_close()

    def send(self, method, args):
        if not self.running:
            raise _HubConnectionError("Cannot connect to SignalR hub")
        if self.world.fail_sends_of == method:
            raise RuntimeError("boom")
        self.sent.append((method, list(args)))

    def stream(self, method, args):
        if not self.running:
            raise _HubConnectionError("Cannot connect to SignalR hub")
        handler = FakeStreamHandler(method, list(args))
        self.streams.append(handler)
        return handler

    # * --- test controls ------------------------------------------------------

    def drop(self):
        """The server side went away."""
        self.running = False
        self._on_close()

    def fire(self, event, *args):
        for handler in self.handlers.get(event, []):
            handler(list(args))


class _HubConnectionError(Exception):
    pass


_HubConnectionError.__name__ = "HubConnectionError"


class World:
    def __init__(self):
        self.conns: list[FakeConn] = []
        self.fail_next_starts = 0
        self.fail_sends_of = None
        self.auto_open = True

    def builder_cls(self):
        world = self

        class _Builder:
            def with_url(self, url, options=None):
                self.url = url
                self.factory = options["access_token_factory"]
                return self

            def build(self):
                conn = FakeConn(world, self.factory)
                world.conns.append(conn)
                return conn

        return _Builder


@pytest.fixture
def world(monkeypatch):
    w = World()
    monkeypatch.setattr(realtime, "_import_signalr", lambda: w.builder_cls())
    return w


def make(cls, *, tokens=None, **kw):
    counter = iter(range(1, 1000))
    factory = tokens or (lambda: f"token-{next(counter)}")
    kw.setdefault("reconnect_delays", (0.0,))
    kw.setdefault("connect_timeout", 1.0)
    return cls(
        base_url="https://x.example", token_factory=factory, trade_platform="tp", **kw
    )


def wait_for(predicate, timeout=3.0):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.01)
    return predicate()


# ---------------------------------------------------------------------------
# Reconnect
# ---------------------------------------------------------------------------


def test_drop_reconnects_with_a_fresh_token_and_new_connection(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    first = world.conns[0]
    assert first.token == "token-1"

    first.drop()

    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    assert world.conns[1].token == "token-2"  # token provider asked again
    assert rt._conn is world.conns[1]
    rt.stop()


def test_handlers_are_reattached_after_reconnect(world):
    rt = make(MT5RealtimeClient)
    seen = []
    rt.on_mt5_connection_status(lambda args: seen.append(("status", args)))
    rt.on_tick(lambda args: seen.append(("tick", args)))
    rt.start()
    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    world.conns[1].fire("OnTick", {"symbol": "EURUSD"})
    world.conns[1].fire("OnMT5ConnectionStatus", {"connected": True})

    assert seen == [("tick", [{"symbol": "EURUSD"}]), ("status", [{"connected": True}])]
    rt.stop()


# * signalrcore invokes an event handler as handler(message.arguments): one
# * positional argument, a list. These cases reproduce that shape for every
# * public event callback; the single-argument payloads must stay wrapped.
EVENT_CALLBACKS = [
    (MT4RealtimeClient, "on_tick", "OnTick", {"symbol": "EURUSD"}),
    (
        MT4RealtimeClient,
        "on_ticks_batch",
        "OnTicksBatch",
        {"symbol": "EURUSD", "ticks": []},
    ),
    (MT4RealtimeClient, "on_ticks", "OnTicks", {"ticks": []}),
    (MT4RealtimeClient, "on_ticks_ohlc", "OnTicksOHLC", {"ticks": []}),
    (MT4RealtimeClient, "on_margin_update", "OnMarginUpdate", {"margins": []}),
    (
        MT4RealtimeClient,
        "on_online_update",
        "OnOnlineUpdate",
        {"type": "Add", "login": 1},
    ),
    (
        MT4RealtimeClient,
        "on_symbol_update",
        "OnSymbolUpdate",
        {"kind": "Added", "tradeMode": "Full"},
    ),
    (
        MT4RealtimeClient,
        "on_mt4_connection_status",
        "OnMT4ConnectionStatus",
        {"connected": True},
    ),
    (MT5RealtimeClient, "on_tick", "OnTick", {"symbol": "EURUSD"}),
    (
        MT5RealtimeClient,
        "on_ticks_batch",
        "OnTicksBatch",
        {"symbol": "EURUSD", "ticks": []},
    ),
    (MT5RealtimeClient, "on_user", "OnUser", {"kind": "Added"}),
    (MT5RealtimeClient, "on_deal", "OnDeal", {"kind": "Updated"}),
    (MT5RealtimeClient, "on_deal_clean", "OnDealClean", {"login": 1}),
    (MT5RealtimeClient, "on_order", "OnOrder", {"kind": "Added"}),
    (MT5RealtimeClient, "on_order_clean", "OnOrderClean", {"login": 1}),
    (MT5RealtimeClient, "on_order_sync", "OnOrderSync", {}),
    (MT5RealtimeClient, "on_position", "OnPosition", {"kind": "Deleted"}),
    (MT5RealtimeClient, "on_position_clean", "OnPositionClean", {"login": 1}),
    (MT5RealtimeClient, "on_position_sync", "OnPositionSync", {}),
    (MT5RealtimeClient, "on_symbol", "OnSymbol", {"kind": "Updated"}),
    (MT5RealtimeClient, "on_symbol_sync", "OnSymbolSync", {}),
    (
        MT5RealtimeClient,
        "on_mt5_connection_status",
        "OnMT5ConnectionStatus",
        {"connected": True},
    ),
]


@pytest.mark.parametrize(("cls", "method", "event", "payload"), EVENT_CALLBACKS)
def test_event_callbacks_receive_the_signalr_argument_list(
    world, cls, method, event, payload
):
    rt = make(cls)
    seen = []
    getattr(rt, method)(seen.append)
    rt.start()

    world.conns[0].fire(event, payload)

    assert seen == [[payload]]
    rt.stop()


@pytest.mark.parametrize(
    ("cls", "method", "event"),
    [
        (MT4RealtimeClient, "on_mt4_connection_status", "OnMT4ConnectionStatus"),
        (MT5RealtimeClient, "on_mt5_connection_status", "OnMT5ConnectionStatus"),
    ],
)
def test_status_callback_keeps_multi_argument_events_wrapped(world, cls, method, event):
    rt = make(cls)
    seen = []
    getattr(rt, method)(seen.append)
    rt.start()

    world.conns[0].fire(event, {"connected": True}, "extra")

    assert seen == [[{"connected": True}, "extra"]]
    rt.stop()


@pytest.mark.parametrize(
    ("method", "event", "payload"),
    [
        ("on_tick", "OnTick", {"symbol": "EURUSD"}),
        ("on_symbol_update", "OnSymbolUpdate", {"kind": "Added", "tradeMode": "Full"}),
    ],
)
def test_callback_errors_are_not_swallowed(world, method, event, payload):
    rt = make(MT4RealtimeClient)

    def fail(_args):
        raise RuntimeError("boom")

    getattr(rt, method)(fail)
    rt.start()
    try:
        with pytest.raises(RuntimeError, match="boom"):
            world.conns[0].fire(event, payload)
    finally:
        rt.stop()


def test_notifications_reconnecting_reconnected_closed(world):
    rt = make(MT4RealtimeClient)
    order = []
    rt.on_reconnecting(lambda: order.append("reconnecting"))
    rt.on_reconnected(lambda: order.append("reconnected"))
    rt.on_closed(lambda: order.append("closed"))
    rt.start()

    world.conns[0].drop()
    assert wait_for(lambda: order == ["reconnecting", "reconnected"])

    rt.stop()
    assert order == ["reconnecting", "reconnected", "closed"]


def test_backoff_retries_until_it_succeeds(world, monkeypatch):
    rt = make(MT4RealtimeClient, reconnect_delays=(0.0, 0.01, 0.01))
    rt.start()
    world.fail_next_starts = 3  # three refused attempts, the fourth works

    world.conns[0].drop()

    assert wait_for(lambda: rt.connected and len(world.conns) == 5)
    rt.stop()


def test_delays_follow_the_schedule_and_repeat_the_last(world):
    waited = []
    rt = make(MT4RealtimeClient, reconnect_delays=(0.0, 2.0, 10.0, 30.0))

    class _Event:
        def __init__(self, inner):
            self.inner = inner

        def wait(self, timeout=None):
            waited.append(timeout)
            return False  # pretend the time passed; never "stopped"

        def __getattr__(self, name):
            return getattr(self.inner, name)

    rt.start()
    rt._stop_event = _Event(rt._stop_event)
    world.fail_next_starts = 5
    world.conns[0].drop()

    assert wait_for(lambda: rt.connected)
    # * attempts 1..6: 0 (skipped, no wait), 2, 10, 30, 30, 30
    assert [w for w in waited if w and w >= 1] == [2.0, 10.0, 30.0, 30.0, 30.0]
    rt.stop()


def test_reconnect_disabled_closes_for_good(world):
    rt = make(MT5RealtimeClient, reconnect=False)
    closed = []
    rt.on_closed(lambda: closed.append(1))
    rt.start()

    world.conns[0].drop()

    assert wait_for(lambda: closed == [1])
    assert not rt.connected
    assert len(world.conns) == 1


def test_stop_ends_the_reconnect_loop(world):
    rt = make(MT5RealtimeClient, reconnect_delays=(0.0, 30.0))
    rt.start()
    world.fail_next_starts = 10_000
    world.conns[0].drop()
    assert wait_for(lambda: len(world.conns) >= 2)  # now waiting 30 s

    started = time.monotonic()
    rt.stop()

    assert time.monotonic() - started < 3  # did not sit out the 30 s delay
    count = len(world.conns)
    time.sleep(0.1)
    assert len(world.conns) == count
    assert not rt.connected


def test_a_late_second_close_of_the_same_connection_is_not_a_second_drop(world):
    rt = make(MT5RealtimeClient)
    seen = []
    rt.on_reconnecting(lambda: seen.append("r"))
    rt.start()
    first = world.conns[0]

    first.drop()
    first._on_close()  # signalrcore 0.9.x can report a close twice
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    first._on_close()  # ...even after the reconnect

    time.sleep(0.05)
    assert seen == ["r"]
    assert len(world.conns) == 2
    rt.stop()


def test_start_raises_when_the_hub_refuses(world):
    rt = make(MT4RealtimeClient)
    world.fail_next_starts = 1
    with pytest.raises(ConnectionError):
        rt.start()
    assert not rt.connected
    rt.start()  # a later start works
    assert rt.connected
    rt.stop()


def test_start_times_out_without_a_handshake(world):
    world.auto_open = False
    rt = make(MT4RealtimeClient, connect_timeout=0.2)
    with pytest.raises(ConnectionError, match="no handshake"):
        rt.start()
    assert not rt.connected


def test_restart_after_stop_builds_a_new_connection(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    rt.stop()
    rt.start()
    assert len(world.conns) == 2
    assert rt.connected
    rt.stop()


def test_context_manager_starts_and_stops(world):
    with make(MT5RealtimeClient) as rt:
        assert rt.connected
    assert not rt.connected


# ---------------------------------------------------------------------------
# Subscriptions
# ---------------------------------------------------------------------------


def test_subscriptions_are_replayed_in_order_before_reconnected(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    rt.subscribe_to_ticks("EURUSD")
    rt.subscribe_to_ticks_batch("GBPUSD", 100, 50)
    rt.subscribe_to_deals()
    rt.subscribe_to_positions()
    snapshot_at_reconnected = []
    rt.on_reconnected(lambda: snapshot_at_reconnected.extend(world.conns[1].sent))

    world.conns[0].drop()
    assert wait_for(lambda: len(snapshot_at_reconnected) == 4)

    assert world.conns[1].sent == [
        ("SubscribeToTicks", ["EURUSD"]),
        ("SubscribeToTicksBatch", ["GBPUSD", 100, 50]),
        ("SubscribeToDeals", []),
        ("SubscribeToPositions", []),
    ]
    # * the notification saw them already sent
    assert snapshot_at_reconnected == world.conns[1].sent
    rt.stop()


def test_unsubscribe_removes_the_replay_record(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    rt.subscribe_to_ticks("EURUSD")
    rt.subscribe_to_ticks("GBPUSD")
    rt.subscribe_to_orders()
    rt.unsubscribe_from_ticks("EURUSD")
    rt.unsubscribe_from_orders()

    assert ("UnsubscribeFromTicks", ["EURUSD"]) in world.conns[0].sent
    assert ("UnsubscribeFromOrders", []) in world.conns[0].sent

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    assert world.conns[1].sent == [("SubscribeToTicks", ["GBPUSD"])]
    rt.stop()


def test_resubscribing_a_key_replaces_the_record(world):
    rt = make(MT4RealtimeClient)
    rt.start()
    rt.subscribe_to_ticks_batch("EURUSD", 200, 200)
    rt.subscribe_to_ticks_batch("EURUSD", 50, 10)

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    assert world.conns[1].sent == [("SubscribeToTicksBatch", ["EURUSD", 50, 10])]
    rt.stop()


def test_subscribing_before_start_is_sent_on_start(world):
    rt = make(MT5RealtimeClient)
    rt.subscribe_to_symbols()
    rt.start()
    assert world.conns[0].sent == [("SubscribeToSymbols", [])]
    rt.stop()


def test_subscribing_while_reconnecting_is_replayed(world):
    rt = make(MT5RealtimeClient, reconnect_delays=(0.0, 0.05))
    rt.start()
    world.fail_next_starts = 1
    world.conns[0].drop()
    assert wait_for(lambda: rt._state == "reconnecting" or rt.connected)

    rt.subscribe_to_users()  # may land before or after the new connection

    assert wait_for(lambda: rt.connected and len(world.conns) >= 2)
    assert world.conns[-1].sent == [("SubscribeToUsers", [])]
    rt.stop()


def test_a_send_that_races_with_a_drop_is_not_an_error(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    world.conns[0].running = False  # dropped, close callback not delivered yet

    rt.subscribe_to_deals()  # raises HubConnectionError inside; must be swallowed

    world.conns[0]._on_close()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    assert world.conns[1].sent == [("SubscribeToDeals", [])]
    rt.stop()


def test_other_send_errors_are_not_swallowed(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    world.fail_sends_of = "SubscribeToDeals"
    with pytest.raises(RuntimeError, match="boom"):
        rt.subscribe_to_deals()
    rt.stop()


def test_a_failing_replay_counts_as_a_failed_attempt(world):
    rt = make(MT5RealtimeClient, reconnect_delays=(0.0, 0.01))
    rt.start()
    rt.subscribe_to_deals()
    world.conns[0].drop()
    world.fail_sends_of = "SubscribeToDeals"
    assert wait_for(lambda: len(world.conns) >= 3)  # keeps trying
    world.fail_sends_of = None

    assert wait_for(lambda: rt.connected)
    assert world.conns[-1].sent == [("SubscribeToDeals", [])]
    rt.stop()


# ---------------------------------------------------------------------------
# Streams
# ---------------------------------------------------------------------------


def test_stream_continues_into_the_same_callbacks_after_a_reconnect(world):
    rt = make(MT4RealtimeClient)
    rt.start()
    items, completed = [], []
    stream = rt.stream_ticks("EURUSD")
    stream.subscribe(
        {"next": items.append, "complete": completed.append, "error": lambda m: None}
    )

    first = world.conns[0].streams[0]
    assert (first.method, first.args) == ("StreamTicks", ["EURUSD"])
    first.callbacks["next"]("t1")

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    second = world.conns[1].streams[0]
    assert (second.method, second.args) == ("StreamTicks", ["EURUSD"])
    second.callbacks["next"]("t2")
    first.callbacks["next"]("stale")  # the dead connection's handler is ignored

    assert items == ["t1", "t2"]
    assert completed == []
    rt.stop()


def test_stream_subscribed_before_start_opens_on_connect(world):
    rt = make(MT5RealtimeClient)
    items = []
    rt.stream_margin_call_updates().subscribe({"next": items.append})
    assert world.conns[0].streams == []

    rt.start()
    world.conns[0].streams[0].callbacks["next"]("m1")

    assert items == ["m1"]
    rt.stop()


def test_stream_without_subscribe_is_not_opened(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    rt.stream_ticks()
    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    assert world.conns[1].streams == []
    rt.stop()


@pytest.mark.parametrize("cls", [MT4RealtimeClient, MT5RealtimeClient])
def test_stream_ticks_without_symbol_sends_none(world, cls):
    # * SignalR does not apply C# default parameter values: every argument is sent.
    rt = make(cls)
    rt.start()
    rt.stream_ticks().subscribe({"next": lambda i: None})
    rt.stream_ticks("EURUSD").subscribe({"next": lambda i: None})
    sent = [(st.method, st.args) for st in world.conns[0].streams]
    assert sent == [("StreamTicks", [None]), ("StreamTicks", ["EURUSD"])]

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    assert [(st.method, st.args) for st in world.conns[1].streams] == sent
    rt.stop()


def test_server_completion_ends_the_stream_for_good(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    completed = []
    rt.stream_ticks("EURUSD").subscribe(
        {"next": lambda i: None, "complete": completed.append}
    )
    world.conns[0].streams[0].callbacks["complete"]("done")

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    assert completed == ["done"]
    assert world.conns[1].streams == []  # not resumed
    rt.stop()


def test_server_error_ends_the_stream_and_reaches_the_error_callback(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    errors = []
    rt.stream_ticks("EURUSD").subscribe(
        {"next": lambda i: None, "error": errors.append}
    )
    world.conns[0].streams[0].callbacks["error"]("bad symbol")

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    assert errors == ["bad symbol"]
    assert world.conns[1].streams == []
    rt.stop()


def test_cancel_stops_delivery_and_resumption(world):
    rt = make(MT4RealtimeClient)
    rt.start()
    items = []
    stream = rt.stream_trades()
    stream.subscribe({"next": items.append})
    world.conns[0].streams[0].callbacks["next"]("a")
    stream.cancel()
    world.conns[0].streams[0].callbacks["next"]("b")

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    assert items == ["a"]
    assert world.conns[1].streams == []
    rt.stop()


def test_stop_ends_streams(world):
    rt = make(MT4RealtimeClient)
    rt.start()
    items = []
    rt.stream_trades().subscribe({"next": items.append})
    rt.stop()
    world.conns[0].streams[0].callbacks["next"]("late")
    assert items == []

    rt.start()
    assert world.conns[1].streams == []


def test_stream_subscribe_validates_callbacks(world):
    rt = make(MT4RealtimeClient)
    stream = rt.stream_trades()
    with pytest.raises(TypeError):
        stream.subscribe(None)
    with pytest.raises(TypeError):
        stream.subscribe({"complete": print})
    with pytest.raises(ValueError):
        stream.subscribe({"next": print, "error": 5})


# ---------------------------------------------------------------------------
# MT5 event wiring
# ---------------------------------------------------------------------------

MT5_EVENTS = {
    "on_user": "OnUser",
    "on_deal": "OnDeal",
    "on_deal_clean": "OnDealClean",
    "on_order": "OnOrder",
    "on_order_clean": "OnOrderClean",
    "on_order_sync": "OnOrderSync",
    "on_position": "OnPosition",
    "on_position_clean": "OnPositionClean",
    "on_position_sync": "OnPositionSync",
    "on_symbol": "OnSymbol",
    "on_symbol_sync": "OnSymbolSync",
}


@pytest.mark.parametrize(("method", "event"), sorted(MT5_EVENTS.items()))
def test_mt5_event_callbacks_bind_the_hub_event_names(world, method, event):
    rt = make(MT5RealtimeClient)
    got = []
    getattr(rt, method)(got.append)
    rt.start()

    world.conns[0].fire(event, {"login": 1})

    assert got == [[{"login": 1}]]
    rt.stop()


MT5_SUBSCRIPTIONS = {
    "users": ("SubscribeToUsers", "UnsubscribeFromUsers"),
    "deals": ("SubscribeToDeals", "UnsubscribeFromDeals"),
    "orders": ("SubscribeToOrders", "UnsubscribeFromOrders"),
    "positions": ("SubscribeToPositions", "UnsubscribeFromPositions"),
    "symbols": ("SubscribeToSymbols", "UnsubscribeFromSymbols"),
}


@pytest.mark.parametrize("name", sorted(MT5_SUBSCRIPTIONS))
def test_mt5_subscriptions_invoke_the_hub_methods(world, name):
    sub, unsub = MT5_SUBSCRIPTIONS[name]
    rt = make(MT5RealtimeClient)
    rt.start()

    getattr(rt, f"subscribe_to_{name}")()
    getattr(rt, f"unsubscribe_from_{name}")()

    assert world.conns[0].sent == [(sub, []), (unsub, [])]
    rt.stop()


RECORD_EVENTS = ["on_user", "on_deal", "on_order", "on_position", "on_symbol"]
KIND_NAMES = ["Added", "Updated", "Deleted", "Archived", "Restored"]


@pytest.mark.parametrize("method", RECORD_EVENTS)
@pytest.mark.parametrize("number", range(5))
def test_record_kind_arrives_as_a_name_from_the_wire_number(world, method, number):
    rt = make(MT5RealtimeClient)
    got = []
    getattr(rt, method)(got.append)
    rt.start()
    payload = {"kind": number, "login": 7}

    world.conns[0].fire(MT5_EVENTS[method], payload)

    kind = got[0][0]["kind"]
    assert kind is MT5UpdateKind(KIND_NAMES[number])
    assert kind == KIND_NAMES[number]  # a str enum: compares equal to the name
    assert got[0][0]["login"] == 7
    assert payload["kind"] == number  # the received payload is not changed
    rt.stop()


@pytest.mark.parametrize("method", RECORD_EVENTS)
@pytest.mark.parametrize("name", ["Added", "updated", "DELETED"])
def test_record_kind_accepts_a_name_from_the_wire(world, method, name):
    rt = make(MT5RealtimeClient)
    got = []
    getattr(rt, method)(got.append)
    rt.start()

    world.conns[0].fire(MT5_EVENTS[method], {"kind": name})

    assert got[0][0]["kind"] is MT5UpdateKind(name.capitalize())
    rt.stop()


def test_unknown_record_kind_is_passed_through(world):
    rt = make(MT5RealtimeClient)
    got = []
    rt.on_deal(got.append)
    rt.start()

    world.conns[0].fire("OnDeal", {"kind": 99})
    world.conns[0].fire("OnDeal", {"kind": "Frozen"})

    assert [g[0]["kind"] for g in got] == [99, "Frozen"]
    rt.stop()


def test_record_kind_is_converted_after_a_reconnect_too(world):
    rt = make(MT5RealtimeClient)
    got = []
    rt.on_position(got.append)
    rt.start()
    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    world.conns[1].fire("OnPosition", {"kind": 2})

    assert got[0][0]["kind"] is MT5UpdateKind.DELETED
    rt.stop()


def test_non_record_events_are_passed_untouched(world):
    rt = make(MT5RealtimeClient)
    got = []
    rt.on_order_clean(got.append)
    rt.start()

    world.conns[0].fire("OnOrderClean", {"login": 5, "kind": 1})

    assert got == [[{"login": 5, "kind": 1}]]
    rt.stop()


def test_every_mt5_event_is_reattached_after_a_reconnect(world):
    rt = make(MT5RealtimeClient)
    got = []
    for method in MT5_EVENTS:
        getattr(rt, method)(got.append)
    rt.start()
    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)

    for event in MT5_EVENTS.values():
        world.conns[1].fire(event, event)

    assert [g[0] for g in got] == list(MT5_EVENTS.values())
    rt.stop()


def test_mt4_hub_has_no_mt5_only_methods():
    assert not hasattr(MT4RealtimeClient, "subscribe_to_deals")
    assert not hasattr(MT4RealtimeClient, "on_user")


# ---------------------------------------------------------------------------
# Concurrency
# ---------------------------------------------------------------------------


def test_concurrent_subscribes_during_a_drop_are_all_replayed(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    symbols = [f"S{i}" for i in range(50)]

    def worker():
        for s in symbols:
            rt.subscribe_to_ticks(s)

    t = threading.Thread(target=worker)
    t.start()
    world.conns[0].drop()
    t.join()

    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    # * every symbol is either sent on the new connection or was already
    # *   recorded; after settling, a further drop replays all of them
    world.conns[1].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 3)
    assert sorted(a[0] for _, a in world.conns[2].sent) == sorted(symbols)
    rt.stop()


def test_token_provider_failure_is_a_failed_attempt_not_a_crash(world):
    calls = {"n": 0}

    def tokens():
        calls["n"] += 1
        if calls["n"] == 2:
            raise RuntimeError("token endpoint down")
        return f"t{calls['n']}"

    rt = make(MT5RealtimeClient, tokens=tokens, reconnect_delays=(0.0, 0.01))
    rt.start()
    world.conns[0].drop()

    assert wait_for(lambda: rt.connected and calls["n"] >= 3)
    rt.stop()


def test_all_ticks_subscription_is_recorded_replayed_and_removed(world):
    rt = make(MT5RealtimeClient)
    rt.start()
    rt.subscribe_to_all_ticks()
    assert world.conns[0].sent == [("SubscribeToAllTicks", [])]

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    assert world.conns[1].sent == [("SubscribeToAllTicks", [])]

    rt.unsubscribe_from_all_ticks()
    assert world.conns[1].sent[-1] == ("UnsubscribeFromAllTicks", [])
    world.conns[1].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 3)
    assert world.conns[2].sent == []
    rt.stop()


# ---------------------------------------------------------------------------
# MT4 stream enums: number, name, lower-case name, unknown
# ---------------------------------------------------------------------------

MT4_ENUM_CASES = [
    ("stream_trades", "kind", MT4UpdateKind, ["Added", "Updated", "Deleted"]),
    (
        "stream_trades",
        "cmd",
        MT4TradeCommand,
        [
            "Buy",
            "Sell",
            "BuyLimit",
            "SellLimit",
            "BuyStop",
            "SellStop",
            "Balance",
            "Credit",
        ],
    ),
    ("stream_user_updates", "kind", MT4UpdateKind, ["Added", "Updated", "Deleted"]),
    ("stream_symbol_updates", "kind", MT4UpdateKind, ["Added", "Updated", "Deleted"]),
    ("stream_symbol_updates", "tradeMode", MT4TradeMode, ["No", "Close", "Full"]),
    (
        "stream_margin_call_updates",
        "controllingType",
        MT4MarginControllingType,
        ["Percent", "Currency"],
    ),
    (
        "stream_margin_call_updates",
        "levelType",
        MT4MarginLevelType,
        ["Ok", "MarginCall", "StopOut"],
    ),
]


def _mt4_item(world, method, field, wire):
    rt = make(MT4RealtimeClient)
    got = []
    getattr(rt, method)().subscribe({"next": got.append})
    rt.start()
    world.conns[0].streams[0].callbacks["next"]({field: wire, "other": 1})
    rt.stop()
    return got[0]


@pytest.mark.parametrize(("method", "field", "enum_cls", "names"), MT4_ENUM_CASES)
def test_mt4_stream_enum_from_number_name_lowercase_and_unknown(
    world, method, field, enum_cls, names
):
    for number, name in enumerate(names):
        for wire in (number, name, name.lower()):
            world.conns.clear()
            item = _mt4_item(world, method, field, wire)
            assert item[field] is enum_cls(name), (field, wire)
            assert item[field] == name
            assert item["other"] == 1
    for unknown in (len(names), 99, "Frozen"):
        world.conns.clear()
        assert _mt4_item(world, method, field, unknown)[field] == unknown


def test_mt4_stream_item_is_copied_and_missing_field_is_fine(world):
    rt = make(MT4RealtimeClient)
    got = []
    rt.stream_trades().subscribe({"next": got.append})
    rt.start()
    original = {"kind": 1, "cmd": 0}
    world.conns[0].streams[0].callbacks["next"](original)
    world.conns[0].streams[0].callbacks["next"]({"ticket": 5})
    world.conns[0].streams[0].callbacks["next"]("not a dict")

    assert original == {"kind": 1, "cmd": 0}
    assert got[0] == {"kind": MT4UpdateKind.UPDATED, "cmd": MT4TradeCommand.BUY}
    assert got[1] == {"ticket": 5}
    assert got[2] == "not a dict"
    rt.stop()


def test_mt4_stream_enums_are_converted_after_a_reconnect(world):
    rt = make(MT4RealtimeClient)
    got = []
    rt.stream_trades().subscribe({"next": got.append})
    rt.start()
    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    world.conns[1].streams[0].callbacks["next"]({"kind": "deleted", "cmd": 7})
    assert got[0] == {"kind": MT4UpdateKind.DELETED, "cmd": MT4TradeCommand.CREDIT}
    rt.stop()


def test_mt5_streams_are_not_converted(world):
    rt = make(MT5RealtimeClient)
    got = []
    rt.stream_margin_call_updates().subscribe({"next": got.append})
    rt.start()
    world.conns[0].streams[0].callbacks["next"](
        {"login": 1, "type": "MarginCall", "levelType": 1}
    )
    assert got[0]["levelType"] == 1
    rt.stop()


# ---------------------------------------------------------------------------
# MT4 push subscriptions and events (realtime parity)
# ---------------------------------------------------------------------------

MT4_SUBSCRIPTIONS = {
    "all_ticks": ("SubscribeToAllTicks", "UnsubscribeFromAllTicks"),
    "margin_updates": ("SubscribeToMarginUpdates", "UnsubscribeFromMarginUpdates"),
    "online_updates": ("SubscribeToOnlineUpdates", "UnsubscribeFromOnlineUpdates"),
    "symbols": ("SubscribeToSymbols", "UnsubscribeFromSymbols"),
}


@pytest.mark.parametrize("name", sorted(MT4_SUBSCRIPTIONS))
def test_mt4_subscriptions_invoke_the_hub_methods(world, name):
    sub, unsub = MT4_SUBSCRIPTIONS[name]
    rt = make(MT4RealtimeClient)
    rt.start()

    getattr(rt, f"subscribe_to_{name}")()
    getattr(rt, f"unsubscribe_from_{name}")()

    assert world.conns[0].sent == [(sub, []), (unsub, [])]
    rt.stop()


def test_mt4_ohlc_subscription_sends_the_period_and_unsubscribes(world):
    rt = make(MT4RealtimeClient)
    rt.start()

    rt.subscribe_to_ticks_ohlc()
    rt.subscribe_to_ticks_ohlc(5)
    rt.unsubscribe_from_ticks_ohlc()

    assert world.conns[0].sent == [
        ("SubscribeToTicksOHLC", [60]),
        ("SubscribeToTicksOHLC", [5]),
        ("UnsubscribeFromTicksOHLC", []),
    ]
    rt.stop()


@pytest.mark.parametrize("period", [0, 61, -1, 1.5, "5", True])
def test_mt4_ohlc_period_is_validated_like_the_server(world, period):
    rt = make(MT4RealtimeClient)
    with pytest.raises(ValueError, match="period_seconds"):
        rt.subscribe_to_ticks_ohlc(period)
    assert world.conns == [] or world.conns[0].sent == []


@pytest.mark.parametrize("period", [1, 60])
def test_mt4_ohlc_period_bounds_are_accepted(world, period):
    rt = make(MT4RealtimeClient)
    rt.start()
    rt.subscribe_to_ticks_ohlc(period)
    assert world.conns[0].sent == [("SubscribeToTicksOHLC", [period])]
    rt.stop()


def test_every_mt4_push_subscription_is_replayed_after_a_reconnect(world):
    rt = make(MT4RealtimeClient)
    rt.start()
    rt.subscribe_to_all_ticks()
    rt.subscribe_to_ticks_ohlc(5)
    rt.subscribe_to_margin_updates()
    rt.subscribe_to_online_updates()
    rt.subscribe_to_symbols()
    expected = [
        ("SubscribeToAllTicks", []),
        ("SubscribeToTicksOHLC", [5]),
        ("SubscribeToMarginUpdates", []),
        ("SubscribeToOnlineUpdates", []),
        ("SubscribeToSymbols", []),
    ]
    assert world.conns[0].sent == expected

    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    assert world.conns[1].sent == expected

    rt.unsubscribe_from_ticks_ohlc()
    world.conns[1].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 3)
    assert ("SubscribeToTicksOHLC", [5]) not in world.conns[2].sent
    assert len(world.conns[2].sent) == 4
    rt.stop()


MT4_EVENTS = {
    "on_ticks": "OnTicks",
    "on_ticks_ohlc": "OnTicksOHLC",
}


@pytest.mark.parametrize(("method", "event"), sorted(MT4_EVENTS.items()))
def test_mt4_event_callbacks_bind_the_hub_event_names(world, method, event):
    rt = make(MT4RealtimeClient)
    got = []
    getattr(rt, method)(got.append)
    rt.start()

    world.conns[0].fire(event, {"login": 1})
    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    world.conns[1].fire(event, {"login": 2})

    assert got == [[{"login": 1}], [{"login": 2}]]
    rt.stop()


@pytest.mark.parametrize("wire", [1, "Updated", "updated"])
def test_mt4_symbol_update_enums_are_converted(world, wire):
    rt = make(MT4RealtimeClient)
    got = []
    rt.on_symbol_update(got.append)
    rt.start()
    payload = {"kind": wire, "tradeMode": 2, "symbol": "EURUSD"}

    world.conns[0].fire("OnSymbolUpdate", payload)

    item = got[0][0]
    assert item["kind"] is MT4UpdateKind.UPDATED
    assert item["tradeMode"] is MT4TradeMode.FULL
    assert payload["kind"] == wire  # the received payload is not changed
    rt.stop()


def test_mt4_margin_update_converts_every_snapshot(world):
    rt = make(MT4RealtimeClient)
    got = []
    rt.on_margin_update(got.append)
    rt.start()
    payload = {
        "margins": [
            {"login": 1, "controllingType": 0, "levelType": "StopOut"},
            {"login": 2, "controllingType": "currency", "levelType": 1},
        ]
    }

    world.conns[0].fire("OnMarginUpdate", payload)

    first, second = got[0][0]["margins"]
    assert first["controllingType"] is MT4MarginControllingType.PERCENT
    assert first["levelType"] is MT4MarginLevelType.STOP_OUT
    assert second["controllingType"] is MT4MarginControllingType.CURRENCY
    assert second["levelType"] is MT4MarginLevelType.MARGIN_CALL
    assert payload["margins"][0]["controllingType"] == 0
    rt.stop()


def test_mt4_margin_update_without_a_margin_list_is_passed_through(world):
    rt = make(MT4RealtimeClient)
    got = []
    rt.on_margin_update(got.append)
    rt.start()

    world.conns[0].fire("OnMarginUpdate", {"other": 1})

    assert got == [[{"other": 1}]]
    rt.stop()


def test_mt4_stream_all_ticks_opens_the_hub_stream_and_resumes(world):
    rt = make(MT4RealtimeClient)
    got = []
    rt.stream_all_ticks().subscribe({"next": got.append})
    rt.start()
    assert [(st.method, st.args) for st in world.conns[0].streams] == [
        ("StreamAllTicks", [])
    ]

    world.conns[0].streams[0].callbacks["next"]({"symbol": "EURUSD"})
    world.conns[0].drop()
    assert wait_for(lambda: rt.connected and len(world.conns) == 2)
    world.conns[1].streams[0].callbacks["next"]({"symbol": "GBPUSD"})

    assert got == [{"symbol": "EURUSD"}, {"symbol": "GBPUSD"}]
    rt.stop()


def test_mt5_has_no_mt4_only_methods():
    for name in (
        "subscribe_to_ticks_ohlc",
        "subscribe_to_margin_updates",
        "subscribe_to_online_updates",
        "stream_all_ticks",
        "on_ticks_ohlc",
    ):
        assert not hasattr(MT5RealtimeClient, name)


@pytest.mark.parametrize("wire", [0, "Add", "add"])
def test_mt4_online_update_type_is_converted(world, wire):
    rt = make(MT4RealtimeClient)
    got = []
    rt.on_online_update(got.append)
    rt.start()

    world.conns[0].fire("OnOnlineUpdate", {"type": wire, "login": 7})

    assert got[0][0]["type"] is MT4TransactionType.ADD
    assert got[0][0]["login"] == 7
    rt.stop()


def test_mt4_online_update_type_numbers_and_unknown(world):
    rt = make(MT4RealtimeClient)
    got = []
    rt.on_online_update(got.append)
    rt.start()
    for wire in (1, 2, 3, 9, "Whatever"):
        world.conns[0].fire("OnOnlineUpdate", {"type": wire, "login": 1})

    assert [g[0]["type"] for g in got] == [
        MT4TransactionType.DELETE,
        MT4TransactionType.UPDATE,
        MT4TransactionType.CHANGE_GRP,
        9,
        "Whatever",
    ]
    rt.stop()


# * Parameter count of every hub method the SDK invokes, as the server declares it
# *   (defaults included): SignalR binds arguments by position and ignores C# defaults.
HUB_ARITY = {
    "SubscribeToTicks": 1,
    "UnsubscribeFromTicks": 1,
    "SubscribeToTicksBatch": 3,
    "UnsubscribeFromTicksBatch": 1,
    "SubscribeToTicksOHLC": 1,
    "StreamTicks": 1,
}


def _call_every_hub_method(rt):
    rt.subscribe_to_ticks("EURUSD")
    rt.unsubscribe_from_ticks("EURUSD")
    rt.subscribe_to_ticks_batch("EURUSD")
    rt.unsubscribe_from_ticks_batch("EURUSD")
    for name in dir(rt):
        if name.startswith(("subscribe_to_", "unsubscribe_from_")) and name not in (
            "subscribe_to_ticks",
            "unsubscribe_from_ticks",
            "subscribe_to_ticks_batch",
            "unsubscribe_from_ticks_batch",
        ):
            getattr(rt, name)()
    rt.stream_ticks().subscribe({"next": lambda i: None}) if isinstance(
        rt, MT5RealtimeClient
    ) else rt.stream_ticks("EURUSD").subscribe({"next": lambda i: None})


@pytest.mark.parametrize("cls", [MT4RealtimeClient, MT5RealtimeClient])
def test_every_hub_call_passes_all_declared_parameters(world, cls):
    rt = make(cls)
    rt.start()
    _call_every_hub_method(rt)
    calls = [
        *world.conns[0].sent,
        *((s.method, s.args) for s in world.conns[0].streams),
    ]
    assert len(calls) > 10
    for method, args in calls:
        assert len(args) == HUB_ARITY.get(method, 0), (method, args)
    sent = dict(world.conns[0].sent)
    assert sent["SubscribeToTicksBatch"] == ["EURUSD", 200, 200]
    if cls is MT4RealtimeClient:
        assert sent["SubscribeToTicksOHLC"] == [60]
    rt.stop()
