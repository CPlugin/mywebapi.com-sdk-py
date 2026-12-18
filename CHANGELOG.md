# Changelog

All notable changes to `mywebapi-sdk` (import name `cplugin_webapi_sdk`). The package follows [semver](https://semver.org/); while it is at `0.x`, a minor release may contain breaking changes.

## [0.12.0] - 2026-12-18

MT5 summary and exposure reports can be read in a report currency, and the REST client is regenerated from the current canonical v2 document of 18.12.2026 (456 operations). Existing method names and parameters are unchanged; the default API address and the way the SDK signs in are unchanged too. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- `currency=` on `client.mt5.summary_get_all`, `summary_get`, `exposure_get_all` and `exposure_get` (sync and async), and on the matching generated operations: the report currency, for example `"EUR"`. Without it the answer uses the manager's current currency, as before; the parameter is sent only when you give it.
- `MT5Exposure` and `MT5Summary` carry a `currency` field naming the currency the figures are expressed in.

### Changed

- The API now describes its sign-in as an HTTP bearer token (JWT) plus OAuth2 client credentials. Nothing changes for you: the SDK still obtains tokens by client credentials and sends `Authorization: Bearer <token>` on every call.
- Identifiers that are unsigned 64-bit numbers (logins, tickets, deal and order ids and similar, 350 fields and parameters in all) are now marked as such in the documentation of the generated models. They stay `int` in Python, so existing code is unaffected and no precision is lost. Only a JavaScript client reading JSON numbers above 2^53 loses precision.
- Reworded operation descriptions: a request takes at most 1,000 ids; paged v2 answers always carry `meta.paging` (the SDK paging helpers work as before); an MT4 user record update answers `Conflict` when the record changed in the meantime.

## [0.11.0] - 2026-12-18

MT4 v2 calls can choose the text encoding of their 8-bit strings, and the REST client is regenerated from the current canonical v2 document. Existing method names and parameters are unchanged; the default API address is unchanged too (`https://cloud.mywebapi.com` for `env="prod"`, `https://pre.mywebapi.com` for `env="staging"`).

### Added

- `mt4_text_encoding` on `CPluginWebApiClient` and `CPluginWebApiAsyncClient`: the default text encoding for MT4 v2 calls, for example `"windows-1251"` or `"utf-8"`. It is sent as the `X-MT4-Text-Encoding` header on MT4 v2 calls only and never on MT5 calls. Without it the header is not sent and the trade platform connection's configured encoding is used.
- Every `client.mt4.*` method (sync and async) and `client.mt4.raw()` take a per-call `mt4_text_encoding=` that replaces the client default for that call. The choice applies to the text you send and to the text you get back in the same call. The SDK does not check the name: the API answers `Validation` for an empty or unsupported one (UTF-16 and UTF-32 included), and does not fall back to another encoding.
- The generated MT4 v2 operation functions (175 of them) take the optional header as `x_mt4_text_encoding`; `raw()` accepts either name.

### Changed

- The vendored OpenAPI document now lists the production and sandbox servers, and many operation descriptions are reworded. This changes only generated docstrings: the SDK still takes its API address from `env` / `api_base_url`.
- Repeating an `Idempotency-Key` with a different text encoding is a `Conflict`, because the encoding is part of the request the key is checked against.

## [0.10.0] - 2026-12-15

The realtime payloads now describe the whole records the v2 hubs send, credentials included, and the REST client is regenerated from the final canonical v2 document of 15.12.2026 (456 operations: 443 main + 13 MT4 x86 sidecar). Existing 0.9.0 method names and parameters are unchanged; the regenerated surface adds the group-symbol and external-account schemas below. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- The MT4 and MT5 `TypedDict` payloads in `cplugin_webapi_sdk.realtime_payloads` cover every field of the server records. MT4 `stream_trades` gains a typed `MT4TradeUpdatePayload` with `state`, `reason` and `activationType` as the new `MT4TradeRecordState`, `MT4TradeRecordReason` and `MT4ActivationType` enums; `stream_user_updates` and `stream_symbol_updates` gain `MT4UserUpdatePayload` and the full `MT4SymbolUpdatePayload`, including the seven weekday session calendars. MT5 user, deal, order, position and symbol payloads gain the remaining record fields, including the symbol session calendars and the per-margin-type rate maps `marginRateInitial` / `marginRateMaintenance` (a dictionary keyed by margin type name).
- MT4 user events carry the account credentials the trade server reports: the fixed 16-byte `password` and `passwordInvestor`, the 32-byte `otpSecret`, plus `passwordPhone`, `apiData`, `secureReserved`, the raw integer enable flags (`enableChangePassword`, `enableOtp`, `sendReports`) and the reserved blocks (`enableReserved`, and `reserved2` as Base64 of its 16 raw bytes). Byte blocks arrive as Base64 strings (the hub's JSON encoding), so `base64.b64decode(payload["password"])` gives the bytes.
- MT5 user events carry `phonePassword` and `otpSecret`, and `apiData`: an array of `{appId, id, bits}` records (`bits` is exactly 16 lowercase hexadecimal digits), or `null` when the record has none. The same `apiData` shape is on the MT5 deal, order and position events.
- MT5 user events also carry the external-system links and per-account limits: `externalAccounts` is a `null`-able list of `{gatewayId, account}`, `visitorID` is the platform visitor identifier, and `limitOrders` / `limitPositionsValue` are the per-account limits (zero means no limit). Both `gatewayId` and `visitorID` are unsigned 64-bit values sent as exact decimal strings (`"18446744073709551615"`), because a JSON number would lose precision in a JavaScript client; parse them as integers to get the platform value back.
- The reserved blocks are published exactly as the trade server reported them: `MT5TickPayload.reserved` is 26 unsigned words and `MT4SymbolSessionPayload.align` is 7 signed 16-bit words.
- REST: `GET /api/v2/MT5/{tradePlatform}/GroupSymbols/{group}` — symbol settings of a group, returned as `MT5GroupSymbolListApiResponse`. Its `MT5GroupSymbol` carries the session calendars and the per-margin-type rate maps; there is no facade method, so call it through `client.mt5.raw()` like the other unwrapped operations.
- REST: the MT5 account record publishes its per-application ApiData store as `api_data` (`MT5ApiDataEntry`: `app_id`, `id`, `bits` — exactly 16 lowercase hexadecimal digits) and its external-system links as `external_accounts` (`MT5ExternalAccount`: `gateway_id` as an exact unsigned 64-bit decimal string, `account` as an opaque string); `visitor_id` is the platform visitor identifier as an exact decimal string.
- REST: `MT4NewsTopic` carries the body of the topic itself: `body` (the text, or `None` when the record does not carry it), `body_state` (`Mt4BodyState`: `NotReported`, `NotIncluded`, `Available`; `Malformed` is refused by the trade server and does not occur in a successful answer) and `reported_body_byte_length` (nullable diagnostic declared length). `NewsBodyGet` documents `NotFound` when no cached body exists for the key.
- REST: the MT4 user record and its restore input carry the reserved blocks as Base64 byte strings: `MT4User.reserved2` is 16 bytes, `MT4UserRestoreInput.reserved2` / `.unused` / `.api_data` are sent back verbatim, and `enable_reserved` stays a list of raw integers. The bits are never routed through a float, so signaling NaN payloads survive.
- `py.typed` ships with the package, so a type checker reads the SDK instead of skipping it as untyped. On Python 3.10, `typing-extensions` provides `NotRequired` and the PEP 655 `TypedDict`.

### Fixed

- The documented contract of the realtime push callbacks now matches `signalrcore`: every callback receives the event's argument list as one positional argument (`args[0]` is the payload), including `on_mt4_connection_status`, whose docstring and type hint had described a bare payload. The list is not unwrapped, so multi-argument events and handlers written for the previous releases keep working; handler exceptions still propagate unchanged.
- The generated docstrings of `UsersSyncRead` and `TradesSyncRead` describe their timeout correctly: a result that is unknown is reported as `OutcomeUnknown` with `X-Request-Outcome: unknown`, not as a safe-to-repeat `Timeout`. The operations, schemas and parameters are unchanged.
- A POST action with an array body, such as `BackupRestoreUsers` or `BackupRestoreOrders`, no longer fails in the generated wrapper with a `TypeError` from an `isinstance(..., list[Model])` check. The generator reduces ASP.NET's duplicate JSON media types to one in its private generation copy; the vendored specification stays byte-identical.

### Changed

- Fields added after 0.9.0 in the existing payloads are `NotRequired`. An older trade server does not send them, so a typed payload literal written against 0.9.0 stays valid; the fields that existed in 0.9.0 remain required. A nullable added field is still typed `| None` inside the optional marker, for example `NotRequired[list[MT5ApiDataPayload] | None]`.
- `on_user` and `on_symbol` of the MT5 client document the payload as the full record: the account event includes credentials, so `phonePassword` and `otpSecret` must be treated as secrets and never logged as is; the symbol event includes the session calendars.
- The idempotency guidance documents `422 Validation` accurately: a reused key with a different request, a caller-binding mismatch, or a legacy key of unknown owner all answer it, and none proves that the original trade or change was not applied. The SDK never retries a 422; the caller checks the original request's result before repeating and does not switch to a new key blindly.

## [0.9.0] - 2026-12-15

Regenerated from the WebAPI v2 specification of 15.12.2026. The vendored document is still the union of the main service and the MT4 x86 sidecar. The surface changes below are breaking. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- `MT4MailBox.body_state` (`Mt4BodyState`) and `reported_body_byte_length` — what the trade server proved about the body, sent as `bodyState` and `reportedBodyByteLength`. `Mt4BodyState.Available` with an empty `body` is a genuinely empty body; `NotReported` means the record attached nothing and `NotIncluded` that a body exists but was not part of the record, so neither confirms an empty body, and `Malformed` does not occur in a successful answer. `reported_body_byte_length` is the raw declared length (`bodylen`), diagnostic only — do not use it to infer the state.
- `MT4ServerFeed` — one datafeed DLL description of the server (`name`, `file`, `module`, `modes`, `description`, `copyright`, `email`, `web`, `server`, `username`, `version`), listed by `GET SrvFeeders` as `MT4ServerFeedListApiResponse`. A different source than `MT4Feeder`, which is a `ConFeeder` projection without the DLL description block.
- `client.mt5.geo_resolve(trade_platform, address, flags=0)` — describe an IPv4 or IPv6 address from the geo database of the platform; `flags` is the bit mask of the requested fields.

### Changed

- **Breaking — the 28 MT4 configuration row endpoints are identity-addressed instead of position-addressed:** `CfgDelete*` (11), `CfgShift*` (13) and the four `CfgUpdate*` row operations no longer take `{pos}` in the path. The row is named by its own key — `ipFrom`/`ipTo`/`action` for access rules, `login`, `group`, `name`, `id`, `server`, the symbol, the holiday date, and so on — sent as query parameters; `CfgShift*` takes the relative `shift` next to that key. Generated modules lose the `_pos` suffix (`..._cfg_delete_access_pos` → `..._cfg_delete_access`) and the old ones are gone. The facade (`client.mt4` / `client.mt5`) does not wrap these operations, so only code that imports a generated module or calls the low-level tag package is affected.
- **Breaking — MT5 `SelectedShift` removed:** `POST /api/v2/MT5/{tradePlatform}/SelectedShift` and `MT5SelectedShiftRequest` are gone. The selected-symbol list is shared server state, so the order a reorder produces depends on what other managers did between calls; the list stays readable with `SelectedNext` and changeable with `SelectedAdd*` / `SelectedDelete*`.
- **Breaking — the low-level tag `MT4 v2 :: Authentication` is renamed to `MT4 v2 :: Account passwords`:** the generated package is now `cplugin_webapi_sdk._generated.api.mt4_v_2_account_passwords`. Its two operations, `UserPasswordCheck/{login}` and `UserPasswordSet/{login}`, are unchanged. Only direct imports of the tag package are affected.
- `MT5TickV2` is gone: the schema was a field-for-field duplicate of `MT5MarketTickShort` (the same JSON names and types, no operation referenced it), so it is consolidated into `MT5MarketTickShort`.
- `data` of the value-type generic envelopes is nullable, matching the wire: a failed call that answers HTTP 200 sends `data: null` next to the error. Affected models: `BooleanApiResponse`, `DateTimeApiResponse`, `DoubleApiResponse`, `Int32ApiResponse`, `MT5ConManagerApiResponse`, `MT5ResultApiResponse` and `UInt64ApiResponse`; a decoded error answer carries `None` there instead of a value-type annotation. `tests/test_generated_smoke.py` covers both the error shape and a successful `DateTimeApiResponse` that keeps its value.
- **Breaking — `client.mt5.setting_get` requires `section` and `key`.** The server answers a `Validation` error when either is missing, so the SDK now asks for both before sending; a call that omitted them failed on the server anyway.
- **Breaking — 44 query parameters the server always required are now marked required in the contract.** Generated modules no longer default them, and two facade methods require them: `client.mt4.get_symbol_info(trade_platform, symbol)` and `client.mt5.symbol_exist(trade_platform, symbol, *, group)`. Affected operations include `MT4 DailyReportsRequest`/`DailyReportsRequestEx`/`PerformanceRequest`/`ReportsRequest` (`from`, `to`, `logins`), `SymbolInfoGet`, `TradesGetBySymbol`, `MT5 ClientRequestByGroup`, `GeoResolve`/`GeoResolveBatch`, `LoggerServerRequest`, `SymbolExist` (`group`), `SettingGet`/`SettingDelete`, and the `CfgDelete*`/`CfgShift*`/`CfgUpdate*` row keys.
- MT5 colour fields are 64-bit integers in the contract (`MT5Symbol.color`/`colorBackground`, `MT5User.color`, `MT5UserAddRequest.color`, `MT5UserUpdate.color`); ARGB values above the signed 32-bit range decode unchanged.

### Fixed

- `TickInfoLast` (`GET /api/v2/MT4/{platform}/TickInfoLast` and `…/TickInfoLast/{symbol}`) is documented as served from the platform's stored newest quote per symbol: a live symbol answers the same last bid/ask on every call instead of alternating with `OutcomeUnknown`, the all-symbols answer has one entry per symbol sorted by name and never a duplicate, a symbol with no observed quote answers `NotFound` (single call) and is absent from the list, an empty list means no quote has been received yet rather than an error, and an unusable platform still answers `NoConnect`. The generated docstrings carry this wording; the schema and the parameters did not change.
- An HTTP answer outside 2xx is now always an `ApiError` named by its status: `Validation` for 400/422 (the server's ProblemDetails `title` and field `errors` become the description), `Forbidden` for 401/403, `NotFound` for 404, otherwise `Internal`. Previously a 400 `ValidationProblemDetails` body was parsed as an empty envelope and `unwrap` returned `None` without an error. A 2xx answer whose body is not a v2 envelope remains `InvalidResponse`; the outcome headers, 200 envelopes with `data: null` and their errors are unchanged.


## [0.8.0]

Realtime parity: the MT4 hub gets every push subscription the server offers. Versions move together with the JavaScript, .NET and PowerShell SDKs. Released 2026-12-02.

### Added

- MT4 hub push subscriptions, each with a matching `unsubscribe_from_*` and each replayed after a reconnect like the existing ones:
  - `subscribe_to_all_ticks()` with `on_ticks` (ticks of every symbol, batched by the server);
  - `subscribe_to_ticks_ohlc(period_seconds=60)` with `on_ticks_ohlc` (candles; a period outside 1-60 raises `ValueError`, as the server rejects it);
  - `subscribe_to_margin_updates()` with `on_margin_update` (margin levels of accounts, once per second);
  - `subscribe_to_online_updates()` with `on_online_update` (accounts going online or offline);
  - `subscribe_to_symbols()` with `on_symbol_update` (symbol configuration changes).
- `stream_all_ticks()` on the MT4 client (every symbol as a stream).
- `on_margin_update` and `on_symbol_update` deliver `kind`, `tradeMode`, `controllingType` and `levelType` as the enums of 0.7.1, like the MT4 streams.
- `on_online_update` delivers `type` as the `str` enum `MT4TransactionType` (`Add`, `Delete`, `Update`, `ChangeGrp`; number or name accepted, unknown values passed through).
- `TypedDict` payload types for the new MT4 events in `cplugin_webapi_sdk.realtime_payloads` (`MT4TicksPayload`, `MT4TicksOhlcPayload`, `MT4MarginUpdatesPayload`, `MT4OnlineUpdatePayload`, `MT4SymbolUpdatePayload` and their parts); the MT4 enums are now listed in `__all__`.
- Examples `02_realtime_ticks.py` (live MT4 ticks) and `03_mt5_deals_and_positions.py` (MT5 deals and positions as they happen), and `examples/README.md`.
- README: tables of what each hub can stream.

### Fixed

- `MT5RealtimeClient.stream_ticks()` without a symbol (all symbols of the platform) failed on the server: SignalR does not apply the default of a hub method's parameter, so every argument must be sent. It now sends an explicit `None`.
- `MT4RealtimeClient.stream_ticks()` required a symbol although the hub accepts none (every symbol of the platform, as in the other SDKs and in `MT5RealtimeClient`); the symbol is now optional and sent as `None` when omitted. Every other hub call already sent all its parameters (the batch options and the candle period with their defaults); a test now asserts it for every subscription and stream, also after a reconnect.

### Changed

- `subscribe_to_all_ticks()` / `unsubscribe_from_all_ticks()` are now on both hubs (MT5 had them since 0.7.0). On MT4 the events arrive as `OnTicks`, on MT5 as `OnTick`.
- The examples, the README snippets and the E2E suite read the credentials from `CPLUGIN_WEBAPI_CLIENT_ID` and `CPLUGIN_WEBAPI_CLIENT_SECRET`, as the website and the guide do; the E2E suite still falls back to the old `WEBAPI_CLIENT_ID` / `WEBAPI_CLIENT_SECRET`.

## [0.7.1]

Hub enums by name. The v2 hubs will send every enum by name, as v2 REST does; today they send numbers. This release accepts both, so it works before and after the server change. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- MT4 stream items (`stream_trades`, `stream_user_updates`, `stream_symbol_updates`, `stream_margin_call_updates`): `kind`, `cmd`, `tradeMode`, `controllingType` and `levelType` are delivered as the `str` enums `MT4UpdateKind`, `MT4TradeCommand`, `MT4TradeMode`, `MT4MarginControllingType` and `MT4MarginLevelType` (in `cplugin_webapi_sdk.realtime_payloads`). A number or a name, in any letter case, is accepted. A value the SDK does not know is passed through unchanged (the raw number or string), so a stream never stops on a new member. The received item is copied, not changed.

### Changed

- The MT5 `kind` conversion of 0.7.0 now matches names in any letter case; its behaviour is otherwise the same.
- Compatibility: the new enums are `str` enums, so code that compared these fields with the names (`item["kind"] == "Added"`) keeps working after the server change. Code that compared them with the numbers the hub sends today (`item["cmd"] == 0`) must compare with the enum or the name instead.

## [0.7.0]

Real-time clients that survive a dropped connection, and the MT5 record events. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- Automatic reconnect for `client.realtime.mt4(...)` and `client.realtime.mt5(...)`, on by default (`reconnect=False` turns it off). Waits 0 s, 2 s, 10 s and 30 s, then retries every 30 s until it succeeds or `stop()` is called. Every attempt asks the token provider for a fresh access token.
- Subscriptions survive a reconnect: every active `subscribe_to_*` call is sent again before the "reconnected" notification, and `unsubscribe_from_*` removes the record. `subscribe_to_*` calls made before `start()` are sent when the connection opens.
- Streams survive a reconnect: `stream_*` re-invokes the stream method on the new connection and keeps calling the same `next` callback. The returned `RealtimeStream` keeps the `.subscribe({"next", "complete", "error"})` surface of `signalrcore` and adds `.cancel()`. `complete` and `error` are optional.
- Notifications `on_reconnecting`, `on_reconnected` and `on_closed`; property `connected`.
- MT5 events and subscriptions for users, deals, orders, positions and symbols: `on_user`, `on_deal`, `on_deal_clean`, `on_order`, `on_order_clean`, `on_order_sync`, `on_position`, `on_position_clean`, `on_position_sync`, `on_symbol`, `on_symbol_sync`, and `subscribe_to_*` / `unsubscribe_from_*` for users, deals, orders, positions and symbols, plus `subscribe_to_all_ticks` / `unsubscribe_from_all_ticks`.
- `cplugin_webapi_sdk.realtime_payloads`: `TypedDict` payload types for every MT5 hub event and `MT5UpdateKind`. `kind` of the record updates is delivered as a name (a string enum); the hub sends the number today and the SDK accepts the number or the name.

### Changed

- `start()` waits until the connection is open and raises `ConnectionError` if it cannot be opened within 30 s (`connect_timeout`). Before, it returned at once.
- `stream_*` returns a `RealtimeStream` instead of the `signalrcore` handler, and the stream is opened by `.subscribe()`. Before, it was opened at once and could be opened only after `start()`.
- `subscribe_to_*` and `unsubscribe_from_*` no longer raise when the connection is down; the call is recorded and sent when the connection is back.
- The real-time clients are no longer labelled experimental.

### Known limits

- Events that happen while the connection is down are not replayed by the server. Read the state over REST when `on_reconnected` fires.
- The reconnect logic is tested against `signalrcore` 1.1.0 (with a local SignalR server) and against a fake connection; `signalrcore` 0.9.5, the lowest version the extra allows, is covered by the fake connection only.

## [0.6.1]

### Fixed

- Release re-cut: `MyWebApi.Sdk` 0.6.0 did not reach nuget.org while `MyWebApi.Sdk.Models` 0.6.0 did, so the four SDKs move to 0.6.1 together. The API surface is identical to 0.6.0.

## 0.6.0

Regenerated from the WebAPI v2 specification of 24.11.2026: 453 paths and 456 operations, 452 schemas (438 model modules). The vendored document is the union of the main service and the MT4 x86 sidecar, as before. Contains no new operations. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- `MT5ConSubscription.price_cost` — the real cost of a subscription, the amount the client is actually charged, next to the list `price` and `price_pro`. Sent as `priceCost`.
- `MT5SubscriptionHistory.time` — when the action happened, in seconds since 1970-01-01, next to `amount`. Sent as `time`.

### Changed

- The `limit` parameter of `TickHistoryRequestRaw` describes its cap as applying within the window; `0` still returns the whole window.
- `servers` of the vendored document list the sandbox and production hosts in that order; the development host of the previous document is gone. No generated code reads it.
- `tests/test_generated_smoke.py` covers `price_cost` and the history `time`.

## 0.5.1

Regenerated from the WebAPI v2 specification of 23.11.2026: 453 paths and 456 operations, 452 schemas. The vendored document is the union of the main service and the MT4 x86 sidecar, as before. Contains no new operations. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- Tick statistics (`MT5MarketTickStat`) carry the option pricing fields of the trade server: `price_greeks_delta`, `price_greeks_theta`, `price_greeks_gamma`, `price_greeks_vega`, `price_greeks_rho`, `price_greeks_omega` and `price_sensitivity`, sent as `priceGreeksDelta`, `priceGreeksTheta`, `priceGreeksGamma`, `priceGreeksVega`, `priceGreeksRho`, `priceGreeksOmega` and `priceSensitivity`.
- Named subscription enumerations: `MT5SubscriptionType`, `MT5SubscriptionPeriod`, `MT5SubscriptionStatus`, `MT5SubscriptionFreePeriod`, `MT5SubscriptionControlMode`, `MT5SubscriptionAction`, `MT5SubscriptionSymbolLevel` and `MT5SubscriptionTickHistory`. A configuration or a subscription now reads `cfg.type_ is MT5SubscriptionType.FOLDER`, `sub.period_mode is MT5SubscriptionPeriod.MONTHLY` and so on; every value is the name the API sends (`"Folder"`, `"Monthly"`, `"Cancel"`).

### Changed

- Subscription and subscription-history fields that used to be integer codes are now these enumerations: `MT5ConSubscription.type_`, `control_mode`, `period_mode`, `period_free_mode`; `MT5Subscription.status`; `MT5SubscriptionHistory.action`; `MT5ConSubscriptionSymbol.level`, `tick_history`. Reading code that compared them to numbers needs the enumeration members. A numeric value still decodes unchanged, so a mixed document does not fail.
- `flags` of a subscription configuration (`MT5ConSubscription.flags`) and of a subscription (`MT5Subscription.flags`) is a string of the names of the set bits (`"FreePeriod"`, `"None"`) instead of a bit mask. `parse_flags` / `format_flags` work on it like on the other flag fields.
- `MT5News.time` and `MT5NewsSendRequest` publication time are the wall-clock time of the trade server, not UTC: the value carries no zone, so a naive `datetime` is returned. Convert it with the server offset of the platform before showing it to a user.
- Default read timeouts follow the specification: the client and group read operations (`OnlineGet`, `OnlineRequest`, `ClientRequest*`, `CommentRequest*`, `DocumentRequest*`, `NewsRequest` and the other communication reads) now document 30 s instead of 10 s. Passing `request_timeout=` still overrides them.
- `tests/test_generated_smoke.py` covers the named subscription codes, the subscription flags string, the option greek fields and the zone-less news time.

## 0.5.0

Regenerated from the WebAPI v2 specification of 23.11.2026 that carries the full Manager API surface: 453 paths and 456 operations (was 223 paths and 224 operations), 442 schemas. The vendored document is the union of the main service and the MT4 x86 sidecar, as before. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- **Generated layer covers every new v2 group** — `MT4 v2 :: Dealer`; `MT5 v2 :: Clients`, `Communications`, `Configuration`, `Market Data`, `Market Insight`, `Reports`, `Subscriptions`, `Trade Operations`, `Trading` and the extended `Users`. Each operation is its own module and reaches the SDK without a hand-written wrapper.
- **MT4 dealer facade**: `mt4.summary_get_all()`, `summary_get(symbol)`, `summary_currency()`, `exposure_get()`, `exposure_value(currency)`, `trade_calc_profit(body)`.
- **MT5 reports facade**: `mt5.summary_get_all()`, `summary_get(symbol)`, `summary_currency()`, `exposure_get_all()`, `exposure_get(symbol)`, `daily_request(login)`, `daily_request_light(login)`.
- **MT5 subscriptions facade**: `subscription_cfg_request(name)`, `subscription_cfg_get(name)`, `subscription_request(login)`, `subscription_history_request(login)`.
- **MT5 users facade**: `user_cert_get(login)`, `user_account_get(login)`, `user_get_by_logins(logins)`, `user_group(login)`, `user_logins(group)`, `user_cert_confirm(login)`.
- **MT5 trading and dealer facade**: `request_get_all(from_, count)`, `request_get(id)`, `trade_profit(body)`, `order_get(ticket)`, `order_add(body)`, `order_cancel(ticket)`, `deal_request(login, from_, to)`, `history_request(login, from_, to)`, plus `time_get()`.
- **MT5 market data and insight facade**: `tick_last(symbol)`, `tick_stat(symbol)`, `book_get(symbol)`, `online_request(from_, count)`.
- **MT5 configuration, communications and clients facade**: `symbol_request(symbol, group)`, `symbol_exist(symbol, group)`, `leverage_get(name)`, `mail_request()`, `news_request()`, `setting_get(section, key)`, `mail_send(body)`, `client_user_request(client_id)`, `document_request(document_id)`, `client_update(body)`.
- Request-body methods accept a plain mapping with wire (camelCase) names as well as a ready generated model; the mapping is turned into the generated request model.
- `tests/test_v2_operations.py` — route, verb, optional-filter, body-mapping and async-mirror tests for the new groups.

### Changed

- The generated tree is rebuilt from the merged document: 456 operation modules and 430 model modules. `operation_timeouts.py` now maps 456 operations to their server default timeout.
- No existing facade method changed its name, signature or behaviour; the previous release's methods keep working.

## 0.4.0

Regenerated from the WebAPI v2 specification of 23.11.2026 (223 paths, 293 schemas). The v2 routes now carry the names of v1 and the duplicates are gone, and the MT5 area covers the manager surface v1 had. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- MT5 client operations and models: `GET ClientRequest/{clientId}`, `POST ClientAdd`, `POST ClientDelete/{clientId}`, `POST ClientUserAdd/{clientId}/{login}`; `MT5Client`, `MT5ClientApiResponse`, `ClientTypes`, `ClientStatuses`, `ClientOrigins`.
- MT5 account operations: `GET UserRequest/{login}`, `GET UserAccountRequest/{login}`, `GET UserAccountGet/{login}`, `GET UserGetByGroup/{mask}`, `GET UserGetByLogins`, `POST UserAdd`, `POST UserUpdate`, `POST UserDelete/{login}`, `POST UserPasswordCheck/{login}/{type}`, `POST UserPasswordChange/{login}/{type}`; `MT5UserAddRequest`, `MT5UserAddResult`, `MT5UserUpdate`, `MT5Account`, `MT5UserListApiResponse`.
- MT5 deal and trade-history operations: `GET DealRequest/{login}`, `GET DealRequestByGroup/{mask}`, `GET DealRequestByGroupSymbol/{mask}/{symbol}`, `GET DealRequestByLogins`, `GET DealRequestByTicket/{ticket}`, `GET` and `POST DealRequestByTickets`, `POST DealDeleteBatch`, `POST DealUpdate`, `POST DealerBalance`, `POST DealerBalanceRaw`, `POST DealerSend`; `GET HistoryRequest/{login}`, `GET HistoryRequestByGroup/{mask}`, `GET` and `POST HistoryRequestByTickets`; `MT5DealApiResponse`, `MT5Request`, `MT5Result`, `DealerBalanceRequest`, `EnDealAction`.
- MT5 order operations: `GET OrderGet/{ticket}`, `GET OrderGetByGroup/{mask}`, `GET OrderGetByLogins`, `GET OrderGetBySymbol/{mask}/{symbol}`, `GET OrderGetByTickets`, `GET OrderRequestByGroup/{mask}`, `GET OrderRequestByGroupSymbol/{mask}/{symbol}`, `POST OrderRequestByTickets`, `POST OrderDeleteBatch`; `MT5OrderApiResponse`.
- MT5 position operations: `GET PositionGet/{login}`, `GET PositionGetByLogins`, `GET PositionGetBySymbol/{mask}/{symbol}`, `GET PositionGetByTickets`, `POST PositionDeleteBatch`.
- MT5 group and symbol reads: `GET GroupRequest/{group}`, `GET GroupRequestArray/{mask}`, `GET SymbolRequestArray/{mask}`, `POST SymbolUpdate/{symbol}`; `MT5ConGroupListApiResponse`, `MT5SymbolListApiResponse`, `MT5SymbolUpdate`.
- MT4 operations: `GET CfgRequestGroup`, `GET CfgRequestSymbolGroup`, `GET ManagerCommonEx`, `GET SymbolsGetAll`, `GET SymbolsGetAll/{symbol}`, `GET UsersGet`, `POST CfgUpdateGroup`, `POST UserRecordUpdate`; body models `MT4GroupUpdate` and `MT4UserUpdate`, and `MT4CommonShort`.
- Generated models for the MT5 request enums: `DemoAccountType`, `EducationLevel`, `Employment`, `EmploymentIndustry`, `Genders`, `KYCStatuses`, `LiveUpdateMode`, `MonthlyStatementMode`, `PreferredCommunication`, `RolloverMode`, `ServerStopReason`, `SoActivation`, `StatementMode`.
- Real-time: the connection-status callback is now per platform — `on_mt4_connection_status()` binds `OnMT4ConnectionStatus` and `on_mt5_connection_status()` binds `OnMT5ConnectionStatus`, the names the v2 hubs actually broadcast.

### Changed

- **Breaking — MT5 routes renamed to their v1 names:** `ServerTime` → `TimeServer`, `PositionByGroup/{mask}` → `PositionRequestByGroup/{mask}`, `OrderByGroup/{mask}` → `OrderGetByGroup/{mask}`, `DealByGroup/{mask}` → `DealRequestByGroup/{mask}`. `GroupGet` is again offered next to `GroupRequest`. The facade methods (`mt5.get_server_time()`, `mt5.positions_by_group()`) keep their names; only code that imports a generated operation module by its old name is affected.
- **Breaking — duplicate routes removed:** MT4 `GET SymbolsGroupsGet`, `POST GroupRecordUpdate/{group}`, `POST UserRecordUpdate/{login}`; use `SymbolsGetAll`, `PATCH GroupRecord` and `PATCH UserRecord` or `POST UserRecordUpdate`. The MT4 module `get_api_v_2_mt4_trade_platform_symbols_groups_get` no longer exists.
- **Breaking — the real-time callback `on_connection_status()` is gone**; register `on_mt4_connection_status()` or `on_mt5_connection_status()` on the platform client instead.
- Update operations accept only the fields the caller sends; omitted fields keep their server value, and an empty body is refused. `CfgUpdateCommon` additionally accepts a plain `application/json` body next to `application/json-patch+json`.
- Trade-platform permissions are checked by the effect of the operation: `AdmBalanceFix`, `SymbolAdd`, `SymbolHide` and `SymbolsRefresh` require `Update` rather than `Request`, and `TradeTransaction` requires `Update` rather than `Create`; MT5 `DealRequestByTicket` is checked against the order permission. The behaviour belongs to the server and applies to every SDK version — check the rights of the accounts your script runs under.
- The vendored `spec/v2.json` is the specification of 23.11.2026. `UsersRights` is replaced by `MT5UserRights`, a flag field that stays `str` — the names of the set bits joined by `, `.

## 0.3.4

MT5 chart and tick history, ticks on the MT5 real-time hub, and batched ticks on both real-time hubs. Versions move together with the JavaScript, .NET and PowerShell SDKs.

### Added

- Generated MT5 history calls, from the new tag `MT5 v2 :: History Data`:
  - `GET /api/v2/MT5/{tradePlatform}/ChartRequest/{symbol}` — OHLC bars of a symbol for a time window, ordered by time ascending. `period` is one of `M1`, `M5`, `M15`, `M30`, `H1`, `H4`, `D1`, `W1`, `MN1` (default `M1`); `from` and `to` are trading times of the trade server, both optional — the beginning of the history and the current server time respectively; `limit` caps the number of bars, `0` (the default) returns the whole window. The answer is `MT5ChartBarPage` — `bars`, `total`, `truncated`.
  - `GET /api/v2/MT5/{tradePlatform}/TicksHistory/{symbol}` — historical ticks of a symbol for a time window, filtered by the symbol's tick filters, ordered by time ascending. `from` and `to` are optional in the same way, `limit` works as it does for bars. The answer is `MT5TickPage` — `ticks`, `total`, `truncated`; there is no pagination, so read further by moving `from` past the last returned tick.
  - Models `MT5ChartBarV2`, `MT5ChartBarPage`, `MT5ChartBarPageApiResponse`, `MT5ChartPeriod`, `MT5TickV2`, `MT5TickPage`, `MT5TickPageApiResponse`.
- MT5 real-time (`/hubs/mt5/v2`): `on_tick()` (`OnTick` events), `subscribe_to_ticks(symbol)` / `unsubscribe_from_ticks(symbol)` and `stream_ticks(symbol=None)`, where the symbol of the stream is optional — omit it to receive every symbol subscribed on the connection. Each tick carries `symbol`, `bid`, `ask`, `last`, `lastTime`, `volumeExt` and `flags`.
- Batched ticks on both real-time hubs: `on_ticks_batch()` (`OnTicksBatch` events), `subscribe_to_ticks_batch(symbol, interval_ms=200, max_batch_size=200)` and `unsubscribe_from_ticks_batch(symbol)`. The payload is `{"symbol": …, "ticks": [...]}`. `interval_ms` is 20–60000 and `max_batch_size` is 1–10000; out-of-range values are refused by the server. A symbol subscribed to batches receives no per-tick `OnTick` events until it is subscribed the plain way again, and the subscriptions last until the connection closes.

### Changed

- The vendored `spec/v2.json` is the specification of 30.10.2026 (174 paths): the two MT5 history operations above are added to the previous document, and every operation it already had is unchanged.
- `scripts/fetch_spec.py` reads a local main-service document when `WEBAPI_SPEC_FILE` is set, without a network call; in that mode the previous vendored file supplies the MT4 x86 sidecar routes, which the x64 document does not contain. The merge keeps the document-level keys of that previous union as well.

## 0.3.3

Regenerated from the WebAPI v2 specification of 05.10.2026; no change to the API surface or to the generated models' fields and types.

### Changed

- The docstrings of the generated operations and models, and the vendored `spec/v2.json` header they come from, no longer name the server's internal library; the texts speak about the trading platform itself. Documentation only; no change in behaviour.

## 0.3.1

Regenerated from the WebAPI v2 specification of 03.10.2026; no change to the API surface or to the generated models' fields and types.

### Changed

- The MT4 enum fields of `MT4TradeTransaction` (`trade_transaction_type`, `trade_command`, `trade_request_flags`, used by the TradeTransaction and TradeCheckStops operations) and `MT4UsersGroupOp.command` now document the values the server accepts; the old docstrings listed names such as `ModifyTrade` and `BalanceAdd` that the server does not know. Values are case-insensitive, and the numeric value is accepted too.
- An unknown value in `trade_transaction_type`, `trade_command` or `MT4UsersGroupOp.command` is now refused by the server with `ApiError` code `Validation`; until 03.10.2026 it was silently replaced by the enum's default. The behaviour belongs to the server, so it applies to every SDK version; check code that builds these values from user input.
- The vendored `spec/v2.json` is the specification of 03.10.2026.

### Documentation

- README: "What brokers do with it" — eight common back-office tasks (open positions of a group, trade stream, account creation, deposits and withdrawals, group and leverage changes, trade history, margin levels, symbol swaps), each with the SDK call that performs it; links to the product site, API reference and pricing; the trademark notice is now a section of its own.
- Package metadata: the PyPI homepage is now <https://mywebapi.com>, with documentation, API reference and pricing links; the description, keywords and classifiers name the compatible trading platforms (MetaTrader 4 and MetaTrader 5) and the financial audience.
- The `raw()` docstring example imported a generated module that does not exist; it now uses `TradesUserHistory`.

## 0.3.0

First release on PyPI. The version continues the numbering of the JavaScript, .NET and PowerShell SDKs, which ship the same features as 0.3.0. Request timeouts need a server that answers with `X-Request-Outcome`; older servers ignore the new header and keep working.

### Added

- `request_timeout=` (seconds, 1–300) on every namespace method and on `raw()`, and client-wide on `CPluginWebApiClient` / `CPluginWebApiAsyncClient`. Sent as `X-Request-Timeout`; an out-of-range value raises `ValueError` before anything is sent. `raw()` also accepts the generated name `x_request_timeout`.
- The HTTP timeout of every trade-platform call is stretched to at least its server deadline + 30 s — `request_timeout`, else the operation's default from the spec (60 s for an operation that documents none): the server may add up to 20 s for connecting to the trading platform, and the client must not give up before the server says whether the operation was applied. The client-wide `timeout` (still 30 s by default) is the floor and is never shortened.
- `idempotency_key=` on `patch_user_record()` and `raw()`, sent as `Idempotency-Key` — the safe way to recover from `OutcomeUnknown`.
- `ApiError.outcome` (`X-Request-Outcome`: `timeout`, `unknown`, `not-started`, `in-progress`), `ApiError.applied_timeout` (`X-Request-Timeout-Applied`), `ApiError.headers`, and the `outcome_unknown` / `safe_to_retry` properties.
- `is_outcome_unknown(err)`, `is_safe_to_retry(err)`, `ErrorCode` (including the new `Timeout`, `OutcomeUnknown`, `Busy`), `RequestOutcome`, `MIN_REQUEST_TIMEOUT`, `MAX_REQUEST_TIMEOUT`.
- Flag-field helpers `parse_flags`, `format_flags`, `has_flag`, `with_flag`.
- README sections "Timeouts and retries" and "Flag fields".

### Changed

- Regenerated from the current server spec (172 paths). Every trade-platform operation, the MT4 x86 sidecar ones included (plugins, mails and news, batch snapshots and sync reads, `ExternalCommandBinary`), documents its default timeout in its docstring; the generated functions take `x_request_timeout` and send it only when set.
- Flag fields (user rights, group permissions, symbol, order, position and deal flags) are `str` — the names of the set bits joined by `", "` — instead of single-value enums that rejected every combination. The enum modules `users_rights`, `group_rights`, the `en_*_flags` modules except `en_gateway_account_flags`, `trade_activation_flags`, `trade_modify_flags` and `tick_request_flags` under `_generated.models` are removed.
- The six v2 `PATCH` operations (MT4 `GroupRecord`, `SymbolConfig`, `UserRecord`; MT5 `GroupRecord`, `UserRecord`, `SymbolRecord`) now take a required `body` — a JSON Merge Patch object with only the fields to change — and `ExternalCommandJSON` takes a required `body` (any JSON value). Previously the spec declared no body, so the generated functions could not send one.
- `patch_user_record(trade_platform, login, changes)` takes the changed fields as a mapping (wire names, e.g. `{"leverage": 200}`) and sends them; before, it sent no body at all. An empty or non-mapping `changes` is rejected before sending.
- History calls (30 s server default) and server maintenance (60 s) are no longer cut off by the 30 s client timeout before the server answers.
- `ApiError` takes an optional fourth argument, the response headers; `unwrap()` passes them from any response that has `.headers`.

### Unchanged on purpose

- No request is repeated because of a timeout or an error — not on `OutcomeUnknown`, `in-progress`, `Timeout` or `Busy`, not on a transport error. `retries=` repeats only opening the connection, before any byte of the request is sent; the one re-send after a `401` (fresh token) is unchanged, the server refuses an unauthenticated request before running it.

### Fixed

- README: the real-time extra is `signalr`, not `realtime`; the streaming example used a handler as an iterator.
