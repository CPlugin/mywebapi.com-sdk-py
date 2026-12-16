"""Real-time SignalR clients for the MT4/MT5 v2 hubs.

There is no official Python SignalR client; this module wraps the community
library ``signalrcore``, which is an OPTIONAL dependency. Install with::

    pip install "mywebapi-sdk[signalr]"

The REST surface of this SDK works without it. Only these realtime clients
require it, and they raise ``SignalRNotInstalledError`` with an install hint if
it is missing.

``signalrcore`` is callback-first (a synchronous observer model), unlike the
TypeScript ``@microsoft/signalr`` async-iterable surface. Streams therefore take
callbacks via ``.subscribe()`` and return a handle, rather than yielding via
``async for``.

Reconnect, resubscribe and streams
----------------------------------
``signalrcore``'s own reconnect reuses the old connection: it neither asks for a
fresh access token nor replays subscriptions or streams. This module therefore
runs its own reconnect. When the connection drops, the client builds a new
connection (which asks the token provider for a fresh token), waits ``0 s``,
``2 s``, ``10 s``, ``30 s`` and then ``30 s`` between attempts until it succeeds
or ``stop()`` is called, re-attaches every handler, replays every active
``subscribe_to_*`` call, re-opens every active stream, and only then raises the
"reconnected" notification.

Events that happen while the connection is down are NOT replayed by the server.
Reconcile with the REST reads when the "reconnected" notification arrives.

Usage::

    from cplugin_webapi_sdk import CPluginWebApiClient

    with CPluginWebApiClient(env="staging", client_id=..., client_secret=...) as c:
        rt = c.realtime.mt4("my-trade-platform-id")
        rt.on_mt4_connection_status(lambda *args: print("status", args))
        rt.on_tick(lambda *args: print("tick", args))
        rt.on_reconnected(lambda: print("reconnected: re-read the REST state"))

        with rt:  # calls start() / stop()
            rt.subscribe_to_ticks("EURUSD")
            import time; time.sleep(5)
"""

from __future__ import annotations

import logging
import threading
import time
from collections.abc import Callable, Sequence
from typing import Any
from urllib.parse import quote

from .realtime_payloads import (
    MT5CleanPayload,
    MT5ConnectionStatusPayload,
    MT5DealUpdatePayload,
    MT5OrderUpdatePayload,
    MT5PositionUpdatePayload,
    MT5SymbolUpdatePayload,
    MT5SyncPayload,
    MT5UpdateKind,
    MT4_STREAM_ENUM_FIELDS,
    MT4ConnectionStatusPayload,
    MT4MarginUpdatesPayload,
    MT4OnlineUpdatePayload,
    MT4SymbolUpdatePayload,
    MT4TicksOhlcPayload,
    MT4TicksPayload,
    convert_enum_fields,
    MT5UserUpdatePayload,
)

_log = logging.getLogger("cplugin_webapi_sdk.realtime")

#: Pause before each reconnect attempt, in seconds. The last value repeats
#: until the client is stopped.
DEFAULT_RECONNECT_DELAYS: tuple[float, ...] = (0.0, 2.0, 10.0, 30.0)

#: How long one connection attempt may take to complete the handshake.
DEFAULT_CONNECT_TIMEOUT: float = 30.0

# * Connection states of a client.
_STOPPED = "stopped"
_CONNECTING = "connecting"
_CONNECTED = "connected"
_RECONNECTING = "reconnecting"


# ---------------------------------------------------------------------------
# Error surface
# ---------------------------------------------------------------------------


class SignalRNotInstalledError(RuntimeError):
    """Raised when a realtime client is constructed but ``signalrcore`` is absent.

    The ``signalrcore`` package is an optional dependency of this SDK. Install it
    with the ``[signalr]`` extra::

        pip install "mywebapi-sdk[signalr]"
    """

    def __init__(self) -> None:
        super().__init__(
            "Real-time streaming requires the optional 'signalrcore' dependency. "
            'Install it with:  pip install "mywebapi-sdk[signalr]"'
        )


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _import_signalr():
    """Return ``HubConnectionBuilder`` from ``signalrcore``.

    Lazy import isolated in a helper so tests can monkeypatch it and so the
    package imports cleanly when the extra is not installed.
    """
    try:
        from signalrcore.hub_connection_builder import HubConnectionBuilder  # type: ignore
    except ImportError as exc:  # ! callers convert this to SignalRNotInstalledError
        raise ImportError("signalrcore not installed") from exc
    return HubConnectionBuilder


def _build_hub_url(base_url: str, platform: str, trade_platform: str) -> str:
    """Build the fully-qualified hub WebSocket URL.

    Strips trailing slashes off the base, appends ``/hubs/<platform>/v2``, then
    the URL-encoded ``tradePlatform`` query parameter.

    Args:
        base_url:       Resolved API base URL (trailing slash stripped here).
        platform:       Hub platform segment, ``"mt4"`` or ``"mt5"``.
        trade_platform: Trade platform identifier (URL-encoded in output).

    Returns:
        Fully-qualified URL string for the hub negotiate endpoint.
    """
    base = base_url.rstrip("/")
    return f"{base}/hubs/{platform}/v2?tradePlatform={quote(trade_platform, safe='')}"


def _is_connection_error(exc: BaseException) -> bool:
    """True when ``exc`` says the hub connection is not usable right now.

    ``signalrcore`` raises its own ``HubConnectionError`` from ``send``/``stream``
    on a closed connection; its module path differs between releases, so the
    class is recognised by name.
    """
    return isinstance(exc, OSError) or type(exc).__name__ == "HubConnectionError"


def _fire(callbacks: Sequence[Callable[[], None]], what: str) -> None:
    """Run notification callbacks; one failing callback must not stop the rest."""
    for callback in list(callbacks):
        try:
            callback()
        except Exception:  # noqa: BLE001 - a caller's callback must not kill the SDK thread
            _log.exception("realtime %s callback failed", what)


class _Link:
    """One physical connection attempt: the ``signalrcore`` connection plus its signals."""

    def __init__(self, conn: Any) -> None:
        self.conn = conn
        self.opened = threading.Event()  # handshake finished
        self.closed = threading.Event()  # the connection reported a close
        self.discarded = False  # superseded or abandoned; its close is not a drop


# ---------------------------------------------------------------------------
# Server streams
# ---------------------------------------------------------------------------


class RealtimeStream:
    """Handle of one server stream that survives reconnects.

    Returned by every ``stream_*`` method. Call :meth:`subscribe` with the same
    callbacks dict ``signalrcore`` uses::

        rt.stream_trades().subscribe({
            "next": lambda item: print(item),
            "complete": lambda msg: print("done"),
            "error": lambda msg: print("error", msg),
        })

    The stream is opened as soon as the client is connected and ``subscribe`` has
    been called. If the connection drops, the client re-invokes the stream method
    on the new connection and keeps calling the same ``next`` callback; items
    produced while the connection was down are not replayed. The stream ends when
    the server completes it or fails it (``complete`` / ``error`` is called), or
    when you call :meth:`cancel` or stop the client.
    """

    def __init__(
        self,
        client: _BaseRealtimeClient,
        method: str,
        args: list,
        enum_fields: dict | None = None,
    ) -> None:
        self._client = client
        self.method = method
        self.args = args
        self._enum_fields = enum_fields or {}
        self._next: Callable[[Any], None] = _ignore
        self._complete: Callable[[Any], None] = _ignore
        self._error: Callable[[Any], None] = _ignore
        self._subscribed = False
        self._ended = False
        self._epoch = 0  # bumped on every (re)open; stale handlers are ignored

    def subscribe(self, callbacks: dict) -> RealtimeStream:
        """Attach the callbacks and start the stream.

        Args:
            callbacks: ``{"next": fn, "complete": fn, "error": fn}``. ``next`` is
                       required; ``complete`` and ``error`` are optional. Each is
                       called with the raw ``signalrcore`` message or item.
        """
        if not isinstance(callbacks, dict) or not callable(callbacks.get("next")):
            raise TypeError(
                'subscribe() takes a dict like {"next": fn, "complete": fn, "error": fn}'
            )
        for key in ("complete", "error"):
            if key in callbacks and not callable(callbacks[key]):
                raise ValueError("Subscribe callbacks must be functions")
        self._next = callbacks["next"]
        self._complete = callbacks.get("complete") or _ignore
        self._error = callbacks.get("error") or _ignore
        self._subscribed = True
        self._client._open_stream(self)
        return self

    def cancel(self) -> None:
        """Stop delivering items and never re-open this stream.

        The server keeps producing until the connection closes; the items are
        dropped here.
        """
        self._ended = True
        self._client._forget_stream(self)

    # * --- driven by the client ---------------------------------------------

    def _open(self, conn: Any) -> None:
        """Invoke the stream method on ``conn``. Called with the client lock held."""
        self._epoch += 1
        epoch = self._epoch
        handler = conn.stream(self.method, self.args)

        def alive() -> bool:
            return epoch == self._epoch and not self._ended

        def on_next(item: Any) -> None:
            if alive():
                self._next(convert_enum_fields(item, self._enum_fields))

        def on_complete(message: Any) -> None:
            if alive():
                self._finish()
                self._complete(message)

        def on_error(message: Any) -> None:
            if alive():
                self._finish()
                self._error(message)

        handler.subscribe({"next": on_next, "complete": on_complete, "error": on_error})

    def _finish(self) -> None:
        self._ended = True
        self._client._forget_stream(self)


def _ignore(*_args: Any) -> None:
    return None


# ---------------------------------------------------------------------------
# Base connection lifecycle
# ---------------------------------------------------------------------------


class _BaseRealtimeClient:
    """Shared connection lifecycle for the MT4/MT5 realtime clients.

    Subclasses set ``_PLATFORM`` to ``"mt4"`` or ``"mt5"`` and expose
    platform-specific callbacks, subscriptions and streams on top.
    """

    # * Overridden by MT4RealtimeClient / MT5RealtimeClient.
    _PLATFORM: str = ""
    # * Hub event name of the connection-status push, set by each subclass.
    _CONNECTION_STATUS_EVENT: str = ""
    # * Enum fields of the stream items, per stream method (number or name on the wire).
    _STREAM_ENUM_FIELDS: dict = {}

    def __init__(
        self,
        *,
        base_url: str,
        token_factory: Callable[[], str],
        trade_platform: str,
        reconnect: bool = True,
        reconnect_delays: Sequence[float] = DEFAULT_RECONNECT_DELAYS,
        connect_timeout: float = DEFAULT_CONNECT_TIMEOUT,
    ) -> None:
        """Construct the client; nothing connects until :meth:`start`.

        Args:
            base_url:         Resolved API base URL (e.g. ``https://pre.mywebapi.com``).
            token_factory:    Zero-arg callable returning the current bearer token.
                              It is called for every connection attempt, so a
                              reconnect always carries a fresh token.
            trade_platform:   Platform identifier appended as ``?tradePlatform=...``
                              on the hub URL.
            reconnect:        Reconnect automatically when the connection drops
                              (default ``True``). With ``False`` a dropped
                              connection raises the "closed" notification and
                              stays closed.
            reconnect_delays: Seconds to wait before each reconnect attempt; the
                              last value repeats. Default ``(0, 2, 10, 30)``.
            connect_timeout:  Seconds one attempt may take to finish the handshake.

        Raises:
            ValueError:               If ``trade_platform`` is empty.
            SignalRNotInstalledError: If ``signalrcore`` is not installed.
        """
        if not trade_platform:
            raise ValueError("trade_platform is required")
        if not reconnect_delays:
            raise ValueError("reconnect_delays must not be empty")

        try:
            self._builder_cls = _import_signalr()
        except ImportError:
            raise SignalRNotInstalledError() from None

        self.hub_url: str = _build_hub_url(base_url, self._PLATFORM, trade_platform)
        self._token_factory: Callable[[], str] = token_factory
        self._reconnect = reconnect
        self._reconnect_delays = tuple(reconnect_delays)
        self._connect_timeout = connect_timeout

        self._lock = threading.RLock()
        self._stop_event = threading.Event()
        self._state = _STOPPED
        self._reconnect_thread: threading.Thread | None = None
        # * What to restore on a new connection, in the order it was registered.
        self._handlers: list[tuple[str, Callable[..., None]]] = []
        self._subscriptions: dict[tuple, tuple[str, list]] = {}
        self._streams: list[RealtimeStream] = []
        self._notifications: dict[str, list[Callable[[], None]]] = {
            "reconnecting": [],
            "reconnected": [],
            "closed": [],
        }

        # * The first connection is built eagerly so handlers can attach to it;
        # *   a reconnect builds a new one.
        self._link: _Link = self._new_link()
        self._conn = self._link.conn
        self._link_used = False

    # * --- connection plumbing ----------------------------------------------

    def _new_link(self) -> _Link:
        """Build a fresh ``signalrcore`` connection with all handlers attached."""
        # * access_token_factory makes signalrcore fetch a token on every start()
        # *   and send it as the bearer token of the negotiate and the handshake.
        conn = (
            self._builder_cls()
            .with_url(
                self.hub_url,
                options={"access_token_factory": self._token_factory},
            )
            .build()
        )
        link = _Link(conn)
        conn.on_open(link.opened.set)
        conn.on_close(lambda: self._on_link_closed(link))
        for event, handler in self._handlers:
            conn.on(event, handler)
        return link

    def _on(self, event: str, handler: Callable[..., None]) -> None:
        """Remember ``handler`` for ``event`` and attach it to the live connection."""
        with self._lock:
            self._handlers.append((event, handler))
            self._link.conn.on(event, handler)

    def _register_connection_status(self, handler: Callable[[list[Any]], None]) -> None:
        """Bind ``handler`` to this platform's connection-status event.

        ``signalrcore`` invokes an event handler with the argument list of the
        event — ``[payload]`` for the single-argument status event. The list is
        passed through as is: it is not unwrapped, so handlers keep one contract
        for single- and multi-argument events.
        """
        self._on(self._CONNECTION_STATUS_EVENT, handler)

    # * --- notifications ----------------------------------------------------

    def on_reconnecting(self, callback: Callable[[], None]) -> None:
        """Call ``callback()`` when a dropped connection starts to be re-established.

        Events that happen from now until :meth:`on_reconnected` are lost.
        """
        self._notifications["reconnecting"].append(callback)

    def on_reconnected(self, callback: Callable[[], None]) -> None:
        """Call ``callback()`` after a reconnect, subscriptions and streams restored.

        The server does not replay what happened while the connection was down:
        re-read the REST state here to close the gap.
        """
        self._notifications["reconnected"].append(callback)

    def on_closed(self, callback: Callable[[], None]) -> None:
        """Call ``callback()`` when the connection is closed for good.

        That is when ``stop()`` is called, or when the connection drops and
        ``reconnect`` is off.
        """
        self._notifications["closed"].append(callback)

    # * --- lifecycle --------------------------------------------------------

    @property
    def connected(self) -> bool:
        """True while the connection is up (not during a reconnect)."""
        return self._state == _CONNECTED

    def start(self) -> None:
        """Open the connection and replay what was registered before.

        Blocks until the handshake finishes. Handlers registered before or after
        ``start()`` both work; ``subscribe_to_*`` calls made before it are sent
        as soon as the connection is up.

        Raises:
            ConnectionError: If the connection does not open within
                             ``connect_timeout`` seconds, or the token provider
                             or the hub refuses the connection.
        """
        with self._lock:
            if self._state != _STOPPED:
                return
            self._stop_event.clear()
            self._state = _CONNECTING
            if self._link_used:
                self._link = self._new_link()
                self._conn = self._link.conn
            link = self._link
            self._link_used = True
        try:
            self._connect(link)
        except BaseException:
            with self._lock:
                self._state = _STOPPED
            raise

    def stop(self) -> None:
        """Close the connection for good; active streams end, subscriptions stay recorded."""
        with self._lock:
            was = self._state
            self._stop_event.set()
            self._state = _STOPPED
            link = self._link
            link.discarded = True
            for stream in self._streams:
                stream._ended = True
            self._streams.clear()
            thread = self._reconnect_thread
        _stop_quietly(link.conn)
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=5)
        if was != _STOPPED:
            _fire(self._notifications["closed"], "closed")

    def __enter__(self) -> _BaseRealtimeClient:
        self.start()
        return self

    def __exit__(self, *exc: object) -> None:
        self.stop()

    def _connect(self, link: _Link) -> None:
        """Open ``link``, wait for its handshake, restore state, make it current.

        Raises ``ConnectionError`` if the connection cannot be opened or restored.
        """
        try:
            link.conn.start()
        except Exception as exc:
            link.discarded = True
            _stop_quietly(link.conn)
            raise ConnectionError(
                f"could not connect to {self._PLATFORM} hub: {exc}"
            ) from exc

        deadline = time.monotonic() + self._connect_timeout
        while not link.opened.wait(0.05):
            reason = None
            if link.closed.is_set():
                reason = "the connection closed during the handshake"
            elif self._stop_event.is_set():
                reason = "the client was stopped"
            elif time.monotonic() > deadline:
                reason = f"no handshake within {self._connect_timeout:g} s"
            if reason:
                link.discarded = True
                _stop_quietly(link.conn)
                raise ConnectionError(
                    f"could not connect to {self._PLATFORM} hub: {reason}"
                )

        with self._lock:
            if self._stop_event.is_set():
                link.discarded = True
                _stop_quietly(link.conn)
                raise ConnectionError("the client was stopped")
            try:
                # * Handlers were attached when the connection was built; what the
                # *   server forgets with the old connection is restored here.
                for method, args in self._subscriptions.values():
                    link.conn.send(method, list(args))
                for stream in self._streams:
                    if stream._subscribed and not stream._ended:
                        stream._open(link.conn)
            except Exception as exc:
                link.discarded = True
                _stop_quietly(link.conn)
                raise ConnectionError(
                    f"could not restore subscriptions: {exc}"
                ) from exc
            self._link = link
            self._conn = link.conn
            self._state = _CONNECTED

    def _on_link_closed(self, link: _Link) -> None:
        """A connection reported a close: a drop unless we closed it ourselves."""
        link.closed.set()
        with self._lock:
            if link.discarded or link is not self._link or self._state != _CONNECTED:
                return
            if not self._reconnect:
                self._state = _STOPPED
                closed_for_good = True
            else:
                self._state = _RECONNECTING
                closed_for_good = False
                self._reconnect_thread = threading.Thread(
                    target=self._reconnect_loop,
                    name=f"mywebapi-{self._PLATFORM}-reconnect",
                    daemon=True,
                )
                self._reconnect_thread.start()
        if closed_for_good:
            _fire(self._notifications["closed"], "closed")
        else:
            _fire(self._notifications["reconnecting"], "reconnecting")

    def _reconnect_loop(self) -> None:
        attempt = 0
        while not self._stop_event.is_set():
            delay = self._reconnect_delays[
                min(attempt, len(self._reconnect_delays) - 1)
            ]
            attempt += 1
            if delay and self._stop_event.wait(delay):
                return
            if self._stop_event.is_set():
                return
            try:
                link = self._new_link()
                self._connect(link)
            except Exception as exc:  # noqa: BLE001 - any failure means "try again later"
                _log.warning(
                    "%s hub reconnect attempt %d failed: %s",
                    self._PLATFORM,
                    attempt,
                    exc,
                )
                continue
            _fire(self._notifications["reconnected"], "reconnected")
            return

    # * --- subscriptions and streams ----------------------------------------

    def _subscribe(self, key: tuple, method: str, args: list) -> None:
        """Remember a ``SubscribeTo*`` call and send it if the connection is up."""
        with self._lock:
            self._subscriptions[key] = (method, args)
            self._send_if_connected(method, args)

    def _unsubscribe(self, key: tuple, method: str, args: list) -> None:
        """Forget a subscription and tell the server if the connection is up."""
        with self._lock:
            self._subscriptions.pop(key, None)
            self._send_if_connected(method, args)

    def _send_if_connected(self, method: str, args: list) -> None:
        if self._state != _CONNECTED:
            return  # replayed from the record when the connection comes up
        try:
            self._link.conn.send(method, list(args))
        except Exception as exc:
            if not _is_connection_error(exc):
                raise
            # * The connection just dropped; the reconnect replays the record.
            _log.debug("%s not sent, connection dropped: %s", method, exc)

    def _stream(self, method: str, args: list | None = None) -> RealtimeStream:
        """Create a stream handle; it opens on ``subscribe()`` and survives reconnects."""
        stream = RealtimeStream(
            self, method, list(args or []), self._STREAM_ENUM_FIELDS.get(method)
        )
        with self._lock:
            self._streams.append(stream)
        return stream

    def _open_stream(self, stream: RealtimeStream) -> None:
        with self._lock:
            if self._state != _CONNECTED or stream._ended:
                return  # opened by the next successful connect
            try:
                stream._open(self._link.conn)
            except Exception as exc:
                if not _is_connection_error(exc):
                    raise
                _log.debug("%s not opened, connection dropped: %s", stream.method, exc)

    def _forget_stream(self, stream: RealtimeStream) -> None:
        with self._lock:
            if stream in self._streams:
                self._streams.remove(stream)

    # * --- callbacks and invocations shared by both hubs ---------------------

    def on_tick(self, handler: Callable[[list[Any]], None]) -> None:
        """Register a callback for ``OnTick`` events broadcast by the hub.

        Args:
            handler: Callable invoked with the argument list of the event; the
                     tick payload (:class:`MT5TickPayload`-shaped) is ``args[0]``.
        """
        self._on("OnTick", handler)

    def on_ticks_batch(self, handler: Callable[[list[Any]], None]) -> None:
        """Register a callback for ``OnTicksBatch`` events broadcast by the hub.

        The payload is ``{"symbol": str, "ticks": [tick, ...]}``, where each
        tick is ``symbol``, ``bid``, ``ask``, ``last``, ``lastTime``,
        ``volumeExt`` and ``flags``.

        Args:
            handler: Callable invoked with the argument list of the event; the
                     batch payload is ``args[0]``.
        """
        self._on("OnTicksBatch", handler)

    def subscribe_to_ticks(self, symbol: str) -> None:
        """Ask the server to start pushing ``OnTick`` events for ``symbol``.

        Restored automatically after a reconnect.

        Args:
            symbol: Instrument name (e.g. ``"EURUSD"``).
        """
        self._subscribe(("ticks", symbol), "SubscribeToTicks", [symbol])

    def unsubscribe_from_ticks(self, symbol: str) -> None:
        """Ask the server to stop pushing ``OnTick`` events for ``symbol``.

        Args:
            symbol: Instrument name (e.g. ``"EURUSD"``).
        """
        self._unsubscribe(("ticks", symbol), "UnsubscribeFromTicks", [symbol])

    def subscribe_to_ticks_batch(
        self,
        symbol: str,
        interval_ms: int = 200,
        max_batch_size: int = 200,
    ) -> None:
        """Ask the server to start pushing ``OnTicksBatch`` events for ``symbol``.

        Ticks arrive in batches instead of one ``OnTick`` event per tick, so a
        busy symbol costs far fewer messages. A symbol subscribed this way
        receives no per-tick ``OnTick`` events. Restored automatically after a
        reconnect.

        Args:
            symbol: Instrument name (e.g. ``"EURUSD"``).
            interval_ms: Flush interval in milliseconds, 20-60000 (default 200).
            max_batch_size: Flush a batch early after this many ticks,
                            1-10000 (default 200).
        """
        self._subscribe(
            ("ticks_batch", symbol),
            "SubscribeToTicksBatch",
            [symbol, interval_ms, max_batch_size],
        )

    def unsubscribe_from_ticks_batch(self, symbol: str) -> None:
        """Ask the server to stop pushing ``OnTicksBatch`` events for ``symbol``.

        Args:
            symbol: Instrument name (e.g. ``"EURUSD"``).
        """
        self._unsubscribe(
            ("ticks_batch", symbol), "UnsubscribeFromTicksBatch", [symbol]
        )

    def subscribe_to_all_ticks(self) -> None:
        """Start receiving tick events for every symbol of the platform.

        The MT5 hub pushes ``OnTick`` events, the MT4 hub pushes batched
        ``OnTicks`` events. Restored automatically after a reconnect.
        """
        self._subscribe(("all_ticks",), "SubscribeToAllTicks", [])

    def unsubscribe_from_all_ticks(self) -> None:
        """Stop receiving tick events for every symbol."""
        self._unsubscribe(("all_ticks",), "UnsubscribeFromAllTicks", [])

    def stream_margin_call_updates(self) -> RealtimeStream:
        """Stream margin-call status events.

        Returns:
            A :class:`RealtimeStream` - call ``.subscribe()`` on it.
        """
        return self._stream("StreamMarginCallUpdates")


def _convert_first(args: Any, fields: dict[str, Any]) -> Any:
    """Return the event arguments with the first payload's ``fields`` converted to enums.

    The hub sends the number of the enum member; a server that sends the name
    works too. The received payload is copied, not changed.
    """
    if isinstance(args, list) and args:
        return [convert_enum_fields(args[0], fields), *args[1:]]
    return args


def _with_named_kind(args: Any) -> Any:
    """:func:`_convert_first` for the ``kind`` of an MT5 record update."""
    return _convert_first(args, {"kind": MT5UpdateKind})


def _with_named_margin_levels(args: Any) -> Any:
    """Convert the enums of every margin snapshot in an ``OnMarginUpdate`` payload."""
    if isinstance(args, list) and args and isinstance(args[0], dict):
        margins = args[0].get("margins")
        if isinstance(margins, list):
            fields = MT4_STREAM_ENUM_FIELDS["StreamMarginCallUpdates"]
            converted = [convert_enum_fields(m, fields) for m in margins]
            return [{**args[0], "margins": converted}, *args[1:]]
    return args


def _stop_quietly(conn: Any) -> None:
    try:
        conn.stop()
    except Exception:  # noqa: BLE001 - tearing down a dead connection
        _log.debug("stopping a connection failed", exc_info=True)


# ---------------------------------------------------------------------------
# MT4 realtime client
# ---------------------------------------------------------------------------


class MT4RealtimeClient(_BaseRealtimeClient):
    """Real-time client for the MT4 v2 hub (``/hubs/mt4/v2``).

    Obtain via ``client.realtime.mt4(trade_platform)``; do NOT instantiate
    directly unless you manage the ``base_url`` and ``token_factory`` yourself.

    Hub method names::

        Callbacks:  OnTick, OnTicksBatch, OnTicks, OnTicksOHLC,
                    OnMarginUpdate, OnOnlineUpdate, OnSymbolUpdate,
                    OnMT4ConnectionStatus
        Invokes:    SubscribeToTicks, UnsubscribeFromTicks,
                    SubscribeToTicksBatch, UnsubscribeFromTicksBatch,
                    SubscribeToAllTicks, SubscribeToTicksOHLC,
                    SubscribeToMarginUpdates, SubscribeToOnlineUpdates,
                    SubscribeToSymbols (and the matching UnsubscribeFrom*)
        Streams:    StreamTicks, StreamAllTicks, StreamTrades,
                    StreamUserUpdates, StreamSymbolUpdates,
                    StreamMarginCallUpdates

    Every event callback receives the argument list of the event; the payload
    (a ``dict`` described by the matching ``TypedDict`` of
    ``cplugin_webapi_sdk.realtime_payloads``) is ``args[0]``.
    """

    _PLATFORM = "mt4"
    _CONNECTION_STATUS_EVENT = "OnMT4ConnectionStatus"
    _STREAM_ENUM_FIELDS = MT4_STREAM_ENUM_FIELDS

    def on_mt4_connection_status(
        self, handler: Callable[[list[MT4ConnectionStatusPayload]], None]
    ) -> None:
        """Register a callback for ``OnMT4ConnectionStatus`` events from the hub.

        Args:
            handler: Callable invoked with the argument list of the event; the
                     status payload (``{"connected": bool}``) is ``args[0]``.
                     The list is not unwrapped, matching every other event
                     callback of the client.
        """
        self._register_connection_status(handler)

    # * --- push events ------------------------------------------------------

    def on_ticks(self, handler: Callable[[list[MT4TicksPayload]], None]) -> None:
        """``OnTicks``: ticks of every symbol, batched by the server.

        Needs :meth:`subscribe_to_all_ticks`. The payload is
        ``{"ticks": [tick, ...]}``, oldest first and never empty.
        """
        self._on("OnTicks", handler)

    def on_ticks_ohlc(
        self, handler: Callable[[list[MT4TicksOhlcPayload]], None]
    ) -> None:
        """``OnTicksOHLC``: one candle per symbol that ticked during the period.

        Needs :meth:`subscribe_to_ticks_ohlc`.
        """
        self._on("OnTicksOHLC", handler)

    def on_margin_update(
        self, handler: Callable[[list[MT4MarginUpdatesPayload]], None]
    ) -> None:
        """``OnMarginUpdate``: margin-level snapshots of accounts, once per second.

        Needs :meth:`subscribe_to_margin_updates`. ``controllingType`` and
        ``levelType`` of every snapshot arrive as enums.
        """
        self._on(
            "OnMarginUpdate", lambda args: handler(_with_named_margin_levels(args))
        )

    def on_online_update(
        self, handler: Callable[[list[MT4OnlineUpdatePayload]], None]
    ) -> None:
        """``OnOnlineUpdate``: an account went online or offline.

        Needs :meth:`subscribe_to_online_updates`. ``type`` arrives as an
        :class:`~cplugin_webapi_sdk.realtime_payloads.MT4TransactionType`.
        """
        self._on(
            "OnOnlineUpdate",
            lambda args: handler(
                _convert_first(args, MT4_STREAM_ENUM_FIELDS["OnOnlineUpdate"])
            ),
        )

    def on_symbol_update(
        self, handler: Callable[[list[MT4SymbolUpdatePayload]], None]
    ) -> None:
        """``OnSymbolUpdate``: a symbol configuration was added, changed or deleted.

        Needs :meth:`subscribe_to_symbols`. ``kind`` and ``tradeMode`` arrive as enums.
        """
        self._on(
            "OnSymbolUpdate",
            lambda args: handler(
                _convert_first(args, MT4_STREAM_ENUM_FIELDS["StreamSymbolUpdates"])
            ),
        )

    # * --- push subscriptions -----------------------------------------------
    # * Each call is remembered and replayed after a reconnect.

    def subscribe_to_ticks_ohlc(self, period_seconds: int = 60) -> None:
        """Start receiving ``OnTicksOHLC`` candles aggregated over ``period_seconds``.

        Calling it again replaces the previous period. Restored automatically
        after a reconnect.

        Args:
            period_seconds: Candle length in seconds, 1-60 (default 60).

        Raises:
            ValueError: If ``period_seconds`` is outside 1-60 (the server rejects it too).
        """
        if (
            isinstance(period_seconds, bool)
            or not isinstance(period_seconds, int)
            or not 1 <= period_seconds <= 60
        ):
            raise ValueError("period_seconds must be an integer from 1 to 60")
        self._subscribe(("ticks_ohlc",), "SubscribeToTicksOHLC", [period_seconds])

    def unsubscribe_from_ticks_ohlc(self) -> None:
        """Stop receiving ``OnTicksOHLC`` candles."""
        self._unsubscribe(("ticks_ohlc",), "UnsubscribeFromTicksOHLC", [])

    def subscribe_to_margin_updates(self) -> None:
        """Start receiving ``OnMarginUpdate`` snapshots of every account of the platform."""
        self._subscribe(("margin_updates",), "SubscribeToMarginUpdates", [])

    def unsubscribe_from_margin_updates(self) -> None:
        """Stop receiving ``OnMarginUpdate`` snapshots."""
        self._unsubscribe(("margin_updates",), "UnsubscribeFromMarginUpdates", [])

    def subscribe_to_online_updates(self) -> None:
        """Start receiving ``OnOnlineUpdate`` events (accounts going online or offline)."""
        self._subscribe(("online_updates",), "SubscribeToOnlineUpdates", [])

    def unsubscribe_from_online_updates(self) -> None:
        """Stop receiving ``OnOnlineUpdate`` events."""
        self._unsubscribe(("online_updates",), "UnsubscribeFromOnlineUpdates", [])

    def subscribe_to_symbols(self) -> None:
        """Start receiving ``OnSymbolUpdate`` events."""
        self._subscribe(("symbols",), "SubscribeToSymbols", [])

    def unsubscribe_from_symbols(self) -> None:
        """Stop receiving ``OnSymbolUpdate`` events."""
        self._unsubscribe(("symbols",), "UnsubscribeFromSymbols", [])

    # * --- server-streaming methods -----------------------------------------

    def stream_all_ticks(self) -> RealtimeStream:
        """Stream server-side tick data for every symbol of the platform.

        Returns:
            A :class:`RealtimeStream` - call ``.subscribe()`` on it.
        """
        return self._stream("StreamAllTicks")

    def stream_ticks(self, symbol: str | None = None) -> RealtimeStream:
        """Stream server-side tick data.

        Args:
            symbol: Instrument name (e.g. ``"EURUSD"``); omit to stream every
                    symbol of the platform.

        Returns:
            A :class:`RealtimeStream` - call ``.subscribe()`` on it.
        """
        # ! SignalR does not apply the C# default of ``symbol = null``: the hub
        # !   method must be invoked with its argument, ``None`` for "every symbol".
        return self._stream("StreamTicks", [symbol])

    def stream_trades(self) -> RealtimeStream:
        """Stream open trade updates.

        Returns:
            A :class:`RealtimeStream` - call ``.subscribe()`` on it.
        """
        return self._stream("StreamTrades")

    def stream_user_updates(self) -> RealtimeStream:
        """Stream user account change events.

        Returns:
            A :class:`RealtimeStream` - call ``.subscribe()`` on it.
        """
        return self._stream("StreamUserUpdates")

    def stream_symbol_updates(self) -> RealtimeStream:
        """Stream symbol configuration change events.

        Returns:
            A :class:`RealtimeStream` - call ``.subscribe()`` on it.
        """
        return self._stream("StreamSymbolUpdates")


# ---------------------------------------------------------------------------
# MT5 realtime client
# ---------------------------------------------------------------------------


class MT5RealtimeClient(_BaseRealtimeClient):
    """Real-time client for the MT5 v2 hub (``/hubs/mt5/v2``).

    Obtain via ``client.realtime.mt5(trade_platform)``; do NOT instantiate
    directly unless you manage the ``base_url`` and ``token_factory`` yourself.

    Hub method names::

        Callbacks:  OnTick, OnTicksBatch, OnMT5ConnectionStatus,
                    OnUser, OnDeal, OnDealClean, OnOrder, OnOrderClean,
                    OnOrderSync, OnPosition, OnPositionClean, OnPositionSync,
                    OnSymbol, OnSymbolSync
        Invokes:    SubscribeToTicks, UnsubscribeFromTicks,
                    SubscribeToTicksBatch, UnsubscribeFromTicksBatch,
                    SubscribeToAllTicks, UnsubscribeFromAllTicks,
                    SubscribeToUsers, SubscribeToDeals, SubscribeToOrders,
                    SubscribeToPositions, SubscribeToSymbols
                    (and the matching UnsubscribeFrom*)
        Streams:    StreamTicks, StreamMarginCallUpdates

    Every event callback receives the argument list of the event; the payload
    (a ``dict`` described by the matching ``TypedDict`` of
    ``cplugin_webapi_sdk.realtime_payloads``) is ``args[0]``. In the record
    updates (users, deals, orders, positions, symbols) ``kind`` is an
    :class:`~cplugin_webapi_sdk.realtime_payloads.MT5UpdateKind`::

        rt.on_deal(lambda args: print(args[0]["kind"].value, args[0]["deal"]))
        rt.subscribe_to_deals()

    A change that happens while the connection is down is not replayed after a
    reconnect. The ``*_clean`` and ``*_sync`` events are snapshot markers; read
    the current state through the REST API when ``on_reconnected`` fires.
    """

    _PLATFORM = "mt5"
    _CONNECTION_STATUS_EVENT = "OnMT5ConnectionStatus"

    def on_mt5_connection_status(
        self, handler: Callable[[list[MT5ConnectionStatusPayload]], None]
    ) -> None:
        """Register a callback for ``OnMT5ConnectionStatus`` events from the hub.

        Args:
            handler: Callable invoked with ``[{"connected": bool}]`` when the hub
                     broadcasts a connection status change. The list is not
                     unwrapped, matching every other event callback.
        """
        self._register_connection_status(handler)

    # * --- record events ----------------------------------------------------

    def _on_record(self, event: str, handler: Callable[[list], None]) -> None:
        """Attach ``handler`` to a record update event, ``kind`` converted to a name."""
        self._on(event, lambda args: handler(_with_named_kind(args)))

    def on_user(self, handler: Callable[[list[MT5UserUpdatePayload]], None]) -> None:
        """``OnUser``: an account record was added, changed, deleted, archived or restored.

        Needs :meth:`subscribe_to_users`. The payload is the full account record
        of :class:`~cplugin_webapi_sdk.realtime_payloads.MT5UserUpdatePayload`,
        credentials included: treat ``phonePassword`` and ``otpSecret`` as
        secrets and never log the payload as is.
        """
        self._on_record("OnUser", handler)

    def on_deal(self, handler: Callable[[list[MT5DealUpdatePayload]], None]) -> None:
        """``OnDeal``: a deal record was added, changed or deleted.

        Needs :meth:`subscribe_to_deals`.
        """
        self._on_record("OnDeal", handler)

    def on_deal_clean(self, handler: Callable[[list[MT5CleanPayload]], None]) -> None:
        """``OnDealClean``: all cached deals of one account (``login``) were dropped.

        Forget what you hold for that login until fresh ``OnDeal`` events arrive.
        """
        self._on("OnDealClean", handler)

    def on_order(self, handler: Callable[[list[MT5OrderUpdatePayload]], None]) -> None:
        """``OnOrder``: an order record was added, changed or deleted.

        Needs :meth:`subscribe_to_orders`.
        """
        self._on_record("OnOrder", handler)

    def on_order_clean(self, handler: Callable[[list[MT5CleanPayload]], None]) -> None:
        """``OnOrderClean``: all cached orders of one account (``login``) were dropped."""
        self._on("OnOrderClean", handler)

    def on_order_sync(self, handler: Callable[[list[MT5SyncPayload]], None]) -> None:
        """``OnOrderSync``: the trade server finished pushing the full order snapshot."""
        self._on("OnOrderSync", handler)

    def on_position(
        self, handler: Callable[[list[MT5PositionUpdatePayload]], None]
    ) -> None:
        """``OnPosition``: a position was opened, changed or closed.

        Needs :meth:`subscribe_to_positions`. A closed position arrives as a
        delete with zeroed volume and open price.
        """
        self._on_record("OnPosition", handler)

    def on_position_clean(
        self, handler: Callable[[list[MT5CleanPayload]], None]
    ) -> None:
        """``OnPositionClean``: all cached positions of one account (``login``) were dropped."""
        self._on("OnPositionClean", handler)

    def on_position_sync(self, handler: Callable[[list[MT5SyncPayload]], None]) -> None:
        """``OnPositionSync``: the trade server finished pushing the full position snapshot."""
        self._on("OnPositionSync", handler)

    def on_symbol(
        self, handler: Callable[[list[MT5SymbolUpdatePayload]], None]
    ) -> None:
        """``OnSymbol``: a symbol configuration was added, changed or deleted.

        Needs :meth:`subscribe_to_symbols`. The payload is the full
        configuration record of
        :class:`~cplugin_webapi_sdk.realtime_payloads.MT5SymbolUpdatePayload`,
        session calendars included.
        """
        self._on_record("OnSymbol", handler)

    def on_symbol_sync(self, handler: Callable[[list[MT5SyncPayload]], None]) -> None:
        """``OnSymbolSync``: the trade server finished pushing the full symbol snapshot."""
        self._on("OnSymbolSync", handler)

    # * --- record subscriptions ---------------------------------------------
    # * One group per record type on the server, joined once per connection.
    # *   Each call is remembered and replayed after a reconnect.

    def subscribe_to_users(self) -> None:
        """Start receiving ``OnUser`` events for the bound trade platform."""
        self._subscribe(("users",), "SubscribeToUsers", [])

    def unsubscribe_from_users(self) -> None:
        """Stop receiving ``OnUser`` events."""
        self._unsubscribe(("users",), "UnsubscribeFromUsers", [])

    def subscribe_to_deals(self) -> None:
        """Start receiving ``OnDeal`` and ``OnDealClean`` events."""
        self._subscribe(("deals",), "SubscribeToDeals", [])

    def unsubscribe_from_deals(self) -> None:
        """Stop receiving ``OnDeal`` and ``OnDealClean`` events."""
        self._unsubscribe(("deals",), "UnsubscribeFromDeals", [])

    def subscribe_to_orders(self) -> None:
        """Start receiving ``OnOrder``, ``OnOrderClean`` and ``OnOrderSync`` events."""
        self._subscribe(("orders",), "SubscribeToOrders", [])

    def unsubscribe_from_orders(self) -> None:
        """Stop receiving order events."""
        self._unsubscribe(("orders",), "UnsubscribeFromOrders", [])

    def subscribe_to_positions(self) -> None:
        """Start receiving ``OnPosition``, ``OnPositionClean`` and ``OnPositionSync`` events."""
        self._subscribe(("positions",), "SubscribeToPositions", [])

    def unsubscribe_from_positions(self) -> None:
        """Stop receiving position events."""
        self._unsubscribe(("positions",), "UnsubscribeFromPositions", [])

    def subscribe_to_symbols(self) -> None:
        """Start receiving ``OnSymbol`` and ``OnSymbolSync`` events."""
        self._subscribe(("symbols",), "SubscribeToSymbols", [])

    def unsubscribe_from_symbols(self) -> None:
        """Stop receiving symbol events."""
        self._unsubscribe(("symbols",), "UnsubscribeFromSymbols", [])

    # * --- server-streaming methods -----------------------------------------

    def stream_ticks(self, symbol: str | None = None) -> RealtimeStream:
        """Stream server-side tick data.

        Args:
            symbol: Instrument name (e.g. ``"EURUSD"``); omit to stream every
                    symbol of the platform.

        Returns:
            A :class:`RealtimeStream` - call ``.subscribe()`` on it.
        """
        # ! SignalR does not apply the C# default of ``symbol = null``: the hub
        # !   method must be invoked with its argument, ``None`` for "every symbol".
        return self._stream("StreamTicks", [symbol])


# ---------------------------------------------------------------------------
# Namespace factory
# ---------------------------------------------------------------------------


class RealtimeNamespace:
    """Factory bound to a client's base URL and token provider.

    Exposed as ``client.realtime``; call ``.mt4(tp)`` / ``.mt5(tp)`` to create
    a hub client for a specific trade platform.

    Requires the optional ``signalrcore`` extra - see module docstring.
    """

    def __init__(
        self,
        *,
        base_url: str,
        token_factory: Callable[[], str],
    ) -> None:
        self._base_url = base_url
        self._token_factory = token_factory

    def mt4(self, trade_platform: str, *, reconnect: bool = True) -> MT4RealtimeClient:
        """Create an MT4 realtime hub client for the given trade platform.

        Args:
            trade_platform: Trade platform identifier (UUID string or slug).
            reconnect:      Reconnect automatically after a dropped connection
                            (default ``True``).

        Returns:
            A new :class:`MT4RealtimeClient` - call ``start()`` / ``stop()``
            or use it as a context manager.

        Raises:
            SignalRNotInstalledError: If ``signalrcore`` is not installed.
        """
        return MT4RealtimeClient(
            base_url=self._base_url,
            token_factory=self._token_factory,
            trade_platform=trade_platform,
            reconnect=reconnect,
        )

    def mt5(self, trade_platform: str, *, reconnect: bool = True) -> MT5RealtimeClient:
        """Create an MT5 realtime hub client for the given trade platform.

        Args:
            trade_platform: Trade platform identifier (UUID string or slug).
            reconnect:      Reconnect automatically after a dropped connection
                            (default ``True``).

        Returns:
            A new :class:`MT5RealtimeClient` - call ``start()`` / ``stop()``
            or use it as a context manager.

        Raises:
            SignalRNotInstalledError: If ``signalrcore`` is not installed.
        """
        return MT5RealtimeClient(
            base_url=self._base_url,
            token_factory=self._token_factory,
            trade_platform=trade_platform,
            reconnect=reconnect,
        )
