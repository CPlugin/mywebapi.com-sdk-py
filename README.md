# CPlugin SaaS WebAPI — Python SDK

Python client for the MyWebAPI.com trading platform management API (v2).

The WebAPI works with MetaTrader 4 and MetaTrader 5 servers, so a Python script or back-office service gets REST and WebSocket (SignalR) access to a broker's trade server without installing native Windows platform libraries.

- Product and sign-up: <https://mywebapi.com>
- API reference: <https://cplugin.com/docs/webapi> · interactive: <https://cloud.mywebapi.com/swagger>
- Pricing: <https://cplugin.com/docs/pricing-and-terms>

## What brokers do with it

Typical back-office tasks, each with the SDK call that performs it. `client` is created as in [Quick start](#quick-start) and `tp` is the trade platform id. Endpoints without a convenience method are called through `raw()` with the generated operation module; `unwrap()` returns the response data.

**List open positions of a group** (MT4 `TradesRequest`, MT5 `PositionRequestByGroup`):

```python
trades, meta = client.mt4.trades_request(tp, group="real-usd")
positions = client.mt5.positions_by_group(tp, "real\\*")
for p in positions:
    print(p["login"], p["symbol"], p["volume"], p["profit"])
```

**Stream trades in real time** (SignalR, `pip install "mywebapi-sdk[signalr]"`; the MT4 hub streams trades, ticks, candles, account and symbol changes, margin levels and accounts going online; the MT5 hub streams deals, orders, positions and more):

```python
rt = client.realtime.mt4(tp)
rt.start()
rt.stream_trades().subscribe({
    "next": lambda t: print(t),
    "error": lambda err: print("error:", err),
})
```

**Open an account from a CRM** (`UserRecordNew`, then `UserPasswordSet`):

```python
from cplugin_webapi_sdk._generated.api.mt4_v_2_users import post_api_v_2_mt4_trade_platform_user_record_new as user_new
from cplugin_webapi_sdk._generated.api.mt4_v_2_authentication import post_api_v_2_mt4_trade_platform_user_password_set_login as password_set
from cplugin_webapi_sdk._generated.models import MT4UserCreate

body = MT4UserCreate(login=0, group="real-usd", name="John Smith", email="john@example.com", leverage=100)
user = unwrap(client.mt4.raw(user_new, trade_platform=tp, body=body, idempotency_key=crm_request_id))
unwrap(client.mt4.raw(password_set, trade_platform=tp, login=user["login"], body=new_password))
```

**Post a deposit or a withdrawal** (`TradeTransaction` balance operation; a negative amount withdraws):

```python
from cplugin_webapi_sdk._generated.api.mt4_v_2_trades import post_api_v_2_mt4_trade_platform_trade_transaction as trade_tx
from cplugin_webapi_sdk._generated.models import MT4TradeTransaction

deposit = MT4TradeTransaction(trade_transaction_type="BrBalance", trade_command="Balance",
                              order_by=1001, price=500.0, comment="Deposit #8812")
unwrap(client.mt4.raw(trade_tx, trade_platform=tp, body=deposit, idempotency_key=payment_id))
```

**Move an account to another group or change its leverage** (JSON Merge Patch):

```python
client.mt4.patch_user_record(tp, 1001, {"group": "real-vip", "leverage": 200})
```

**Read trade history for reports and statements** (`TradesUserHistory`):

```python
from datetime import datetime, timezone
from cplugin_webapi_sdk._generated.api.mt4_v_2_history import get_api_v_2_mt4_trade_platform_trades_user_history_login as history

closed = unwrap(client.mt4.raw(history, trade_platform=tp, login=1001,
                               from_time=datetime(2026, 9, 1, tzinfo=timezone.utc),
                               to_time=datetime(2026, 10, 1, tzinfo=timezone.utc)))
```

**Watch margin levels** (cached snapshot of every account; the live stream is `rt.stream_margin_call_updates()`):

```python
from cplugin_webapi_sdk._generated.api.mt4_v_2_margins import get_api_v_2_mt4_trade_platform_margins_get as margins_get

margins = unwrap(client.mt4.raw(margins_get, trade_platform=tp))
at_risk = [m for m in margins if 0 < m["level"] < 100]
```

**Read the dealer summary and the broker's currency exposure** (`SummaryGetAll`, `ExposureGetAll`):

```python
summary = client.mt5.summary_get_all(tp)          # MT4: client.mt4.summary_get_all(tp)
exposure = client.mt5.exposure_get_all(tp)        # MT4: client.mt4.exposure_get(tp)
gold = client.mt5.summary_get(tp, "XAUUSD")
in_eur = client.mt5.exposure_get_all(tp, currency="EUR")   # MT5 only: report currency; default = the manager's current one
```

**Work with subscriptions and user certificates** (`SubscriptionCfgRequest`, `UserCertGet`):

```python
subscription = client.mt5.subscription_cfg_request(tp, "Gold")   # read from the trade server
active = client.mt5.subscription_request(tp, 1001)               # subscriptions of one account
cert = client.mt5.user_cert_get(tp, 1001)                        # export the account certificate
client.mt5.user_cert_confirm(tp, 1001, idempotency_key=req_id)   # confirm the pending certificate
```

**Answer dealer requests** (`RequestGetAll`, `OrderAdd`, `DealRequest`):

```python
for req in client.mt5.request_get_all(tp):          # trade requests awaiting a dealer
    print(req["id"], req["login"], req["symbol"])
client.mt5.order_add(tp, {"login": 1001, "symbol": "EURUSD", "type": "OrderTypeBuy"}, idempotency_key=req_id)
deals = client.mt5.deal_request(tp, 1001)           # deals of one account
```

**Change symbol settings, for example swaps** (`SymbolConfig`, JSON Merge Patch):

```python
from cplugin_webapi_sdk._generated.api.mt4_v_2_symbols import patch_api_v_2_mt4_trade_platform_symbol_config_symbol as symbol_patch
from cplugin_webapi_sdk._generated.models import PatchApiV2MT4TradePlatformSymbolConfigSymbolJsonBody as SymbolPatch

unwrap(client.mt4.raw(symbol_patch, trade_platform=tp, symbol="EURUSD",
                      body=SymbolPatch.from_dict({"swapLong": -6.1, "swapShort": 1.2})))
```

`unwrap` is imported from `cplugin_webapi_sdk`. Every other endpoint (trading groups, server configuration, backups, journal, charts, news) has a generated module under `cplugin_webapi_sdk._generated.api`; the full list is in the [API reference](https://cplugin.com/docs/webapi).

## Install

```bash
pip install mywebapi-sdk            # REST client
pip install "mywebapi-sdk[signalr]" # plus the real-time client
```

The package is on [PyPI](https://pypi.org/project/mywebapi-sdk/) and needs Python 3.10 or later. The distribution is `mywebapi-sdk`; the import name is `cplugin_webapi_sdk`. While it is at `0.x`, a minor release may break compatibility, so pin an exact version (`mywebapi-sdk==0.12.0`).

To work on the SDK itself, install from a checkout of this repository:

```bash
pip install -e ".[test]"
```

This installs `cplugin_webapi_sdk` plus the test dependencies. Use `.[codegen]` to add the code-generation toolchain (see [Regenerate](#regenerate)).

## Environment presets

The client ships with two environment presets. Pass `env=` at construction time — no URL configuration needed:

| `env=`       | API base URL                        | Auth URL                            |
|--------------|-------------------------------------|-------------------------------------|
| `"prod"`     | `https://cloud.mywebapi.com`        | `https://auth.cplugin.net`          |
| `"staging"`  | `https://pre.mywebapi.com`          | `https://pre.auth.cplugin.net`      |
| `"custom"`   | supply `api_base_url=` + `authority=` | —                                 |

Credentials (client ID and secret) are managed through the **CPlugin Toolbox**:

- Staging: <https://pre.toolbox.cplugin.com>
- Production: <https://toolbox.cplugin.com>

## Quick start

```python
import os
from cplugin_webapi_sdk import CPluginWebApiClient, ApiError

# * The client manages OAuth2 token acquisition, caching, and refresh
# * transparently — pass credentials once, call methods on .mt4 / .mt5.
with CPluginWebApiClient(
    env="staging",
    client_id=os.environ["CPLUGIN_WEBAPI_CLIENT_ID"],
    client_secret=os.environ["CPLUGIN_WEBAPI_CLIENT_SECRET"],
) as client:
    # Discover configured trade platforms
    platforms = client.list_trade_platforms()
    tp = platforms[0]["id"]

    # server time (mt4 namespace)
    print("server time (mt4):", client.mt4.get_server_time(tp))

    # server time (mt5 namespace)
    print("server time (mt5):", client.mt5.get_server_time(tp))

    # Error handling
    try:
        client.mt4.get_user_record(tp, 99999999)
    except ApiError as e:
        print(f"Error [{e.code}]: {e.description}")
        if e.activity_id:
            print("  Activity ID:", e.activity_id)
```

### Static token (advanced / testing)

```python
from cplugin_webapi_sdk import CPluginWebApiClient

client = CPluginWebApiClient(env="staging", token="your-bearer-token")
```

### Async

An `async with`-compatible counterpart is available as `CPluginWebApiAsyncClient`:

```python
import asyncio, os
from cplugin_webapi_sdk import CPluginWebApiAsyncClient

async def main():
    async with CPluginWebApiAsyncClient(
        env="staging",
        client_id=os.environ["CPLUGIN_WEBAPI_CLIENT_ID"],
        client_secret=os.environ["CPLUGIN_WEBAPI_CLIENT_SECRET"],
    ) as client:
        t = await client.mt4.get_server_time(tp)
        print(t)

asyncio.run(main())
```

## MT4 text encoding

MT4 stores names, comments and similar fields as 8-bit text. By default the API reads and writes them with the text encoding configured on the trade platform connection. To choose another one, set `mt4_text_encoding` for the whole client or for one call:

```python
from cplugin_webapi_sdk import CPluginWebApiClient

client = CPluginWebApiClient(env="staging", client_id=..., client_secret=..., mt4_text_encoding="windows-1251")

client.mt4.get_user_record(tp, 1001)                              # read and written as windows-1251
client.mt4.get_user_record(tp, 1001, mt4_text_encoding="utf-8")   # this call only, utf-8
resp = client.mt4.raw(op_module, trade_platform=tp, mt4_text_encoding="utf-8")  # any generated operation
```

The value is sent as the `X-MT4-Text-Encoding` header, only on MT4 v2 calls; it is never sent on MT5 calls, where the API ignores it. A per-call value replaces the client-wide one. It applies to what you send and to what you get back in that call. Without it, the header is not sent and the connection's configured encoding is used. The SDK does not check the name: the API answers `Validation` for an empty or unsupported one (UTF-16 and UTF-32 included) and never falls back to another encoding. The header is part of the `Idempotency-Key` check, so repeating a key with a different encoding is a `Conflict`. The generated operation functions take the same value as `x_mt4_text_encoding`.

## Timeouts and retries

Every call addressed to a trade platform has a deadline on the server. When the trading platform does not answer in time, the API still answers — with an error that says whether the operation can have been applied. Default deadlines per operation: trade 5 s, read 10 s, change 15 s, history and reports 30 s, server maintenance 60 s. The API reference lists the default of each operation.

Set your own deadline, in seconds from 1 to 300, for the whole client or for one call:

```python
from cplugin_webapi_sdk import CPluginWebApiClient

client = CPluginWebApiClient(env="staging", client_id=..., client_secret=..., request_timeout=20)

client.mt4.get_server_time(tp, request_timeout=3)  # one call
resp = client.mt4.raw(op_module, trade_platform=tp, request_timeout=120)  # any generated operation
```

The value is sent as the `X-Request-Timeout` header; a value outside 1–300 raises `ValueError` before anything is sent. The HTTP client waits at least 30 s longer than the deadline you set: the server may add up to 20 s for connecting to the trading platform, and the rest covers the network. The server's deadline starts after it has read the request and taken the idempotency key, so on a very slow network or database the client can still give up first — raise `timeout=` for such an environment. Without `request_timeout` the same margin is added to the operation's default deadline from the API reference (60 s for an operation that documents none). The client-wide HTTP timeout (`timeout=`, default 30 s) is the floor and is never shortened.

When the deadline passes, `ApiError` carries the code and the `X-Request-Outcome` header:

| `e.code` | `e.outcome` | What happened | Retry? |
|---|---|---|---|
| `Timeout` | `timeout` | A read did not finish. Nothing was changed. | Safe |
| `Busy` | `not-started` | Too many requests wait for this trading platform; this one was not sent. | Safe |
| `OutcomeUnknown` | `unknown` | A trade or change did not finish and **may still be applied**. | Check first |
| `OutcomeUnknown` | `in-progress` | A request with the same `Idempotency-Key` is still running; this one was not executed. | Same key |

An answer outside 2xx is always an `ApiError`, never a silently empty result, and its code comes from the status: `Validation` for 400/422 (the server's `title` and field `errors` become the description), `Forbidden` for 401/403, `NotFound` for 404, otherwise `Internal`. A 2xx answer whose body is not a v2 envelope is an `InvalidResponse` error.

A `422 Validation` on a write that carried an `Idempotency-Key` needs care. It can mean the key was reused with a different request, that the caller binding of the key does not match, or that the key predates caller scoping and its owner is unknown. **None of these prove that the original trade or change was not applied: it may already have executed.** The SDK never retries a 422 on its own. Check the result of the original request (orders, positions, balance, the changed record) before repeating; do not switch to a new key blindly, because a new key turns the repeat into a new operation.

`e.applied_timeout` is the deadline the server used (`X-Request-Timeout-Applied`), `e.headers` all response headers. `is_safe_to_retry(e)` and `is_outcome_unknown(e)` (also `e.safe_to_retry` / `e.outcome_unknown`) classify an error; `ErrorCode` and `RequestOutcome` hold the values:

```python
import uuid
from cplugin_webapi_sdk import ApiError, is_outcome_unknown, is_safe_to_retry

key = str(uuid.uuid4())  # one key per logical operation, kept across repeats
try:
    client.mt4.patch_user_record(tp, login, {"leverage": 200}, idempotency_key=key)
except ApiError as e:
    if is_outcome_unknown(e):
        # * Never repeat blindly — for a trade that means a second trade.
        #   Repeat with the SAME key: while the first request still runs you get
        #   OutcomeUnknown / in-progress again; once it has finished you get its
        #   real result, and it is not executed a second time.
        ...
    elif is_safe_to_retry(e):
        ...  # Timeout or Busy: nothing was applied, repeat when you like
    else:
        raise
```

After `OutcomeUnknown`, repeating with the same key returns the real result for at least one hour after the operation finished on the trading platform. (An answer that arrived in time is kept for the key for one minute.) Without an idempotency key, or when in doubt, check the result yourself (orders, positions, balance, the changed record) before repeating an `OutcomeUnknown` request. If the outcome of a timed-out operation cannot be determined, the server keeps the key taken for one hour; after that, verify the outcome before using a new key.

The SDK does not repeat a request because of a timeout or an error code. `retries=` (default 2) only repeats opening the connection, before any byte of the request is sent. With client-credentials auth, a request answered `401` is sent once more with a fresh token; the server refuses an unauthenticated request before running it. An `httpx` transport error (`httpx.ReadTimeout`, a dropped connection) or a non-2xx answer from a proxy page leaves a trade or change just as unknown as `OutcomeUnknown` does — treat it the same way.

Real-time: hub calls addressed to a trading platform, and connecting to a hub, fail after 60 s; streams are not affected.

## Flag fields

User rights, group permissions and symbol flags are strings with the names of the set bits: `"Enabled, Password"`, `"None"` when no bit is set. A bit the API has no name for arrives as `"Bit<n>"` — keep it when you write the value back. The helpers work on that form:

```python
from cplugin_webapi_sdk import has_flag, with_flag

if not has_flag(user.rights, "Readonly"):
    user.rights = with_flag(user.rights, "Readonly")  # other bits are kept
```

`parse_flags` / `format_flags` convert to and from a list of names. The bit values of every flag type are in the OpenAPI spec (`x-enum-varnames`, `x-enum-values`).

## Pagination

Paginated endpoints return `(items, meta)`. Use the built-in helpers to iterate:

```python
import os

from cplugin_webapi_sdk import CPluginWebApiClient, paginate_sync, collect_all_sync

with CPluginWebApiClient(
    env="staging",
    client_id=os.environ["CPLUGIN_WEBAPI_CLIENT_ID"],
    client_secret=os.environ["CPLUGIN_WEBAPI_CLIENT_SECRET"],
) as client:
    tp = client.list_trade_platforms()[0]["id"]

    # * Iterate page by page — no full dataset loaded into memory at once.
    for page in paginate_sync(
        lambda cur: client.mt4.users_request(tp, cursor=cur, limit=100)
    ):
        for user in page:
            print(user.get("login"), user.get("balance"))

    # * Or collect everything into a single flat list.
    all_trades = collect_all_sync(
        lambda cur: client.mt4.trades_request(tp, cursor=cur, limit=200)
    )
    print(f"Total open trades: {len(all_trades)}")
```

Async equivalents: `paginate_async` / `collect_all_async`.

## Real-time / SignalR

Real-time streaming is available via the optional `signalr` extra, which installs the community `signalrcore` library (`pip install "mywebapi-sdk[signalr]"`). The REST client works without it.

```python
rt = client.realtime.mt4(trade_platform)   # or client.realtime.mt5(trade_platform)
rt.on_reconnected(lambda: print("back online: re-read the state over REST"))
rt.start()
rt.subscribe_to_ticks("EURUSD")
rt.stream_trades().subscribe({
    "next": lambda trade: print(trade),
    "complete": lambda msg: print("done"),
    "error": lambda msg: print("error:", msg),
})
...
rt.stop()
```

`start()` waits until the connection is open and raises `ConnectionError` if it cannot be opened. The client is also a context manager (`with rt: ...`). Event callbacks receive the argument list of the event, so the payload is `args[0]`.

### What you can stream

Subscribe calls are plain methods (`rt.subscribe_to_*()`); each has a matching `unsubscribe_from_*()`. A stream (`rt.stream_*()`) returns a handle whose `.subscribe({"next": ...})` opens it.

**MT4 hub** (`client.realtime.mt4(tp)`):

| What | Subscribe | Callback / stream |
|---|---|---|
| Ticks of one symbol | `subscribe_to_ticks(symbol)` | `on_tick` |
| Ticks of one symbol, batched | `subscribe_to_ticks_batch(symbol, interval_ms=200, max_batch_size=200)` | `on_ticks_batch` |
| Ticks of every symbol, batched by the server | `subscribe_to_all_ticks()` | `on_ticks` |
| OHLC candles of every symbol that ticked | `subscribe_to_ticks_ohlc(period_seconds=60)` (1-60) | `on_ticks_ohlc` |
| Margin levels of accounts, once per second | `subscribe_to_margin_updates()` | `on_margin_update` |
| Accounts going online or offline | `subscribe_to_online_updates()` | `on_online_update` |
| Symbol configuration changes | `subscribe_to_symbols()` | `on_symbol_update` |
| Ticks of one symbol / of every symbol | | `stream_ticks(symbol)` / `stream_all_ticks()` |
| Trades, user and symbol changes, margin calls | | `stream_trades()`, `stream_user_updates()`, `stream_symbol_updates()`, `stream_margin_call_updates()` |

**MT5 hub** (`client.realtime.mt5(tp)`):

| What | Subscribe | Callback / stream |
|---|---|---|
| Ticks of one symbol | `subscribe_to_ticks(symbol)` | `on_tick` |
| Ticks of one symbol, batched | `subscribe_to_ticks_batch(symbol, interval_ms=200, max_batch_size=200)` | `on_ticks_batch` |
| Ticks of every symbol | `subscribe_to_all_ticks()` | `on_tick` |
| Users, deals, orders, positions, symbols | `subscribe_to_users()`, `subscribe_to_deals()`, `subscribe_to_orders()`, `subscribe_to_positions()`, `subscribe_to_symbols()` | see [MT5 events](#mt5-events) |
| Ticks of one symbol / of every symbol | | `stream_ticks(symbol)` / `stream_ticks()` |
| Margin calls | | `stream_margin_call_updates()` |

MT4 candles carry `open`, `maximum`, `minimum` and `close` as bid/ask pairs, aggregated separately, so a pair may not come from one tick. Runnable examples are in [`examples/`](examples/): live ticks and MT5 deals and positions.

Push callbacks are registered per platform: `rt.on_mt4_connection_status(handler)` for the MT4 hub (`OnMT4ConnectionStatus` events) and `rt.on_mt5_connection_status(handler)` for the MT5 hub (`OnMT5ConnectionStatus` events); both hubs also have `on_tick` and `on_ticks_batch`; the MT4 hub has the further callbacks listed above. The server sends one connection-status event right after each handshake.

Every push callback receives one positional argument: the event's argument list exactly as `signalrcore` delivers it, so the payload is `args[0]` (for a status event, `{"connected": bool}`). The list is not unwrapped, so a handler that takes `args` works for both single- and multi-argument events. Stream `next` callbacks are different: they receive the item itself, not a list.

### Reconnect, resubscribe and streams

If the connection drops, the client reconnects by itself, which is on by default (`client.realtime.mt5(tp, reconnect=False)` turns it off):

- It waits 0 s, 2 s, 10 s and 30 s before the attempts, then retries every 30 s until it succeeds or you call `stop()`.
- Every attempt asks the client's token provider for a **fresh access token**, so a token that expired while the connection was down does not block the reconnect.
- Your callbacks stay attached. Every `subscribe_to_*` call that is still active is sent again, and every open stream is started again on the new connection and keeps calling the same `next` callback. All of this happens before `on_reconnected` fires. `unsubscribe_from_*` removes the record, so a subscription you cancelled does not come back; so does `stream.cancel()`.
- A stream ends only when the server completes it or fails it (`complete` / `error`), when you call `cancel()`, or when you call `stop()`.

Three notifications tell you what happens: `on_reconnecting(cb)`, `on_reconnected(cb)` and `on_closed(cb)` (after `stop()`, or after a drop when `reconnect` is off). Callbacks take no arguments.

> **Events that happen while the connection is down are not replayed.** The server does not buffer them. Treat `on_reconnected` as the signal to reconcile: read the current state (trades, positions, orders, users, symbols, margin levels) over REST, and from then on trust the pushed events.

Enum values in hub payloads (`kind`, `cmd`, `tradeMode`, `controllingType`, `levelType`; also in the pushed `OnSymbolUpdate` and `OnMarginUpdate` events) arrive by name as `str` enums such as `MT4TradeCommand` (numbers from older servers are accepted too); an unknown value is passed through unchanged.

### MT5 events

The MT5 hub pushes changes to users, deals, orders, positions and symbols. Register the callbacks, then subscribe:

```python
rt = client.realtime.mt5(trade_platform)
rt.on_deal(lambda args: print(args[0]["kind"].value, args[0]["deal"], args[0]["profit"]))
rt.on_position(lambda args: print(args[0]["position"], args[0]["volume"]))
rt.on_order_sync(lambda args: print("order snapshot complete"))
rt.start()
rt.subscribe_to_deals()
rt.subscribe_to_positions()
rt.subscribe_to_orders()
```

| Subscribe / unsubscribe | Events delivered |
|---|---|
| `subscribe_to_users()` / `unsubscribe_from_users()` | `on_user` |
| `subscribe_to_deals()` / `unsubscribe_from_deals()` | `on_deal`, `on_deal_clean` |
| `subscribe_to_orders()` / `unsubscribe_from_orders()` | `on_order`, `on_order_clean`, `on_order_sync` |
| `subscribe_to_positions()` / `unsubscribe_from_positions()` | `on_position`, `on_position_clean`, `on_position_sync` |
| `subscribe_to_symbols()` / `unsubscribe_from_symbols()` | `on_symbol`, `on_symbol_sync` |
| `subscribe_to_all_ticks()` / `unsubscribe_from_all_ticks()` | `on_tick` for every symbol of the platform |

- The record events (`on_user`, `on_deal`, `on_order`, `on_position`, `on_symbol`) carry a `kind`: `Added`, `Updated` or `Deleted` (users also `Archived` and `Restored`). It arrives as `MT5UpdateKind`, a string enum, so `payload["kind"] == "Added"` works. The server sends a number today; the SDK accepts the number or the name.
- `*_clean`: all cached records of one account (`login`) were dropped. Forget what you hold for that login until new records arrive.
- `*_sync`: the trade server finished pushing the full snapshot, so your view is complete from here on.
- A closed position arrives as a `Deleted` update with zero volume and open price. User updates never carry passwords, OTP secrets or MQID.
- The payload types are `TypedDict` classes in `cplugin_webapi_sdk.realtime_payloads` (`MT5DealUpdatePayload` and so on); keys are the camelCase wire names and dates are ISO 8601 strings.

> **Note:** The `realtime` namespace requires `signalrcore` to be installed. The REST surface (`mt4`, `mt5`, `list_trade_platforms`) works without it. The reconnect logic is tested against `signalrcore` 1.1.0.

## Regenerate

The endpoint layer is generated from the vendored OpenAPI spec `src/cplugin_webapi_sdk/spec/v2.json`:

```bash
# Install codegen dependencies
pip install -e ".[codegen]"

# Refresh the vendored spec from staging (main service and x86 sidecar, merged)
python scripts/fetch_spec.py

# Regenerate the generated client layer
python scripts/generate_client.py
```

The regenerated output lands in `src/cplugin_webapi_sdk/_generated/` and is never edited by hand. `generate_client.py` drops the documented default of the `X-Request-Timeout` header before generating, so a generated call sends the header only when a timeout is set, and writes those defaults to `_generated/operation_timeouts.py`, from which the client sizes its HTTP timeout.

## Develop

```bash
# Run the hermetic unit/contract suite (fast, no network)
python -m pytest -q

# Run the gated staging E2E (requires live credentials)
WEBAPI_E2E=1 \
  CPLUGIN_WEBAPI_CLIENT_ID=your-id \
  CPLUGIN_WEBAPI_CLIENT_SECRET=your-secret \
  WEBAPI_TRADE_PLATFORM=your-tp-uuid \
  python -m pytest e2e -q
```

The E2E suite also reads the older `WEBAPI_CLIENT_ID` / `WEBAPI_CLIENT_SECRET` when the `CPLUGIN_WEBAPI_*` names are not set.

## Layout

```
.
├── src/cplugin_webapi_sdk/
│   ├── _generated/        # auto-generated endpoint modules and DTOs
│   ├── spec/v2.json       # vendored OpenAPI spec the generated layer is built from
│   ├── auth.py            # OAuth2 client credentials + static bearer auth
│   ├── client.py          # CPluginWebApiClient / CPluginWebApiAsyncClient
│   ├── discovery.py       # OIDC discovery for the token endpoint
│   ├── envelope.py        # response envelope Pydantic models
│   ├── environments.py    # env presets (prod / staging / custom)
│   ├── errors.py          # ApiError exception type
│   ├── flags.py           # flag-field helpers
│   ├── pagination.py      # paginate_sync/async, collect_all_sync/async
│   ├── realtime.py        # SignalR clients (reconnect, resubscribe, MT4 and MT5 events)
│   ├── timeouts.py        # request timeouts, error codes, retry classification
│   └── unwrap.py          # envelope unwrap helpers
├── examples/
│   ├── 01_hello.py        # runnable quickstart
│   ├── 02_realtime_ticks.py             # live MT4 ticks
│   └── 03_mt5_deals_and_positions.py    # MT5 deals and positions as they happen
├── e2e/
│   └── test_e2e.py        # gated staging E2E test
├── tests/                 # hermetic unit and contract tests
└── scripts/               # fetch_spec.py, generate_client.py
```

## Trademarks

MetaTrader, MT4, MT5, and MetaQuotes are trademarks or registered trademarks of MetaQuotes Ltd. This project is not affiliated with, endorsed by, or sponsored by MetaQuotes Ltd.
