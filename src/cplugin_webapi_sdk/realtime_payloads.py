"""Typed payloads and enums of the MT4 and MT5 v2 hub events.

Every payload is a plain ``dict`` as received from the hub; the ``TypedDict``
classes below only describe it for type checkers and editors. Keys are the wire
names (camelCase), exactly as the hub serialises them. A nullable field is always
present and is ``None`` when the trade server did not report it. Dates are
ISO 8601 strings.

Byte blocks (passwords, OTP secrets, reserved buffers, the MT4 deal conversion
reserve) arrive as Base64 strings, because the hub serialises them with the
standard JSON encoder: ``base64.b64decode(payload["convReserv"])`` gives the
bytes back. Flag sets that the server formats itself (MT5 ``rights``, ``flags``,
``modificationFlags`` and similar) arrive as comma-separated member names, for
example ``"Bid, Ask"``.

Enum fields (MT5 ``kind``; MT4 ``kind``, ``cmd``, ``state``, ``reason``,
``activationType``, ``tradeMode``, ``controllingType``, ``levelType``) are
delivered as ``str`` enums, for example an :class:`MT5UpdateKind`, so
``payload["kind"] == "Added"`` and ``payload["kind"] is MT5UpdateKind.ADDED`` are
both true. The hub sends the member NAME (``"Added"``); the SDK also accepts the
number of the member, so an older server that sends ``0`` keeps working. A value
this SDK does not know is passed through unchanged (the raw number or string).

Fields added after 0.9.0 are ``NotRequired``: an older trade server does not
send them, so a typed payload literal written against 0.9.0 stays valid. A
nullable field is still typed ``| None`` inside the optional marker; the fields
that existed in 0.9.0 stay required, as they were.
"""

from __future__ import annotations

import enum
from typing import Any

try:
    from typing import NotRequired, TypedDict
except (
    ImportError
):  # * Python 3.10: typing has neither NotRequired nor PEP 655 TypedDict.
    from typing_extensions import NotRequired, TypedDict


class _WireEnum(str, enum.Enum):
    """Base of the hub enums: a ``str`` enum that reads the wire number or name.

    Members are declared in the order of the server enum, so the position is
    the number an older server sends. An enum whose numbers are not positional
    overrides :meth:`_from_number`.
    """

    @classmethod
    def from_wire(cls, value: Any) -> Any:
        """Convert the wire value (number or name, any case) to a member.

        Returns ``value`` unchanged when it is neither a known number nor a
        known name, so a newer server never breaks an older SDK.
        """
        if isinstance(value, (cls, bool)):
            return value
        if isinstance(value, int):
            return cls._from_number(value)
        if isinstance(value, str):
            for member in cls:
                if member.value.lower() == value.lower():
                    return member
        return value

    @classmethod
    def _from_number(cls, value: int) -> Any:
        members = list(cls)
        return members[value] if 0 <= value < len(members) else value


class MT5UpdateKind(_WireEnum):
    """What happened to a record, the ``kind`` of the MT5 record update payloads."""

    ADDED = "Added"
    UPDATED = "Updated"
    DELETED = "Deleted"
    #: Users only.
    ARCHIVED = "Archived"
    #: Users only.
    RESTORED = "Restored"


class MT4UpdateKind(_WireEnum):
    """What happened to a record, the ``kind`` of the MT4 trade, user and symbol updates."""

    ADDED = "Added"
    UPDATED = "Updated"
    DELETED = "Deleted"


class MT4TradeCommand(_WireEnum):
    """``cmd`` of an MT4 trade update."""

    BUY = "Buy"
    SELL = "Sell"
    BUY_LIMIT = "BuyLimit"
    SELL_LIMIT = "SellLimit"
    BUY_STOP = "BuyStop"
    SELL_STOP = "SellStop"
    BALANCE = "Balance"
    CREDIT = "Credit"


class MT4TradeRecordState(_WireEnum):
    """``state`` of an MT4 trade update."""

    OPEN_NORMAL = "OpenNormal"
    OPEN_REMAND = "OpenRemand"
    OPEN_RESTORED = "OpenRestored"
    CLOSED_NORMAL = "ClosedNormal"
    CLOSED_PART = "ClosedPart"
    CLOSED_BY = "ClosedBy"
    DELETED = "Deleted"


class MT4TradeRecordReason(_WireEnum):
    """``reason`` of an MT4 trade update."""

    CLIENT = "Client"
    EXPERT = "Expert"
    DEALER = "Dealer"
    SIGNAL = "Signal"
    GATEWAY = "Gateway"
    MOBILE = "Mobile"
    WEB = "Web"
    API = "API"


class MT4ActivationType(_WireEnum):
    """``activationType`` of an MT4 trade update."""

    NONE = "None"
    SL = "SL"
    TP = "TP"
    PENDING = "Pending"
    STOPOUT = "Stopout"
    SL_ROLLBACK = "SLRollback"
    TP_ROLLBACK = "TPRollback"
    STOP_OUT_ROLLBACK = "StopOutRollback"
    PENDING_ROLLBACK = "PendingRollback"

    @classmethod
    def _from_number(cls, value: int) -> Any:
        # * The native enum counts the rollback members downwards from -1, so a
        # *   positional lookup would return the wrong member.
        return _ACTIVATION_TYPE_BY_NUMBER.get(value, value)


_ACTIVATION_TYPE_BY_NUMBER = {
    0: MT4ActivationType.NONE,
    1: MT4ActivationType.SL,
    2: MT4ActivationType.TP,
    3: MT4ActivationType.PENDING,
    4: MT4ActivationType.STOPOUT,
    -1: MT4ActivationType.SL_ROLLBACK,
    -2: MT4ActivationType.TP_ROLLBACK,
    -3: MT4ActivationType.PENDING_ROLLBACK,
    -4: MT4ActivationType.STOP_OUT_ROLLBACK,
}


class MT4TradeMode(_WireEnum):
    """``tradeMode`` of an MT4 symbol update."""

    NO = "No"
    CLOSE = "Close"
    FULL = "Full"


class MT4ProfitCalculationMode(_WireEnum):
    """``profitCalculationMode`` of an MT4 symbol update."""

    FOREX = "Forex"
    CFD = "CFD"
    FUTURES = "Futures"


class MT4SymbolExecMode(_WireEnum):
    """``symbolExecMode`` of an MT4 symbol update."""

    REQUEST = "Request"
    INSTANT = "Instant"
    MARKET = "Market"


class MT4SwapType(_WireEnum):
    """``swapType`` of an MT4 symbol update."""

    POINTS = "Points"
    DOLLARS = "Dollars"
    INTEREST = "Interest"
    MARGIN_CURRENCY = "MarginCurrency"


class MT4GtcMode(_WireEnum):
    """``gtcMode`` of an MT4 symbol update."""

    DAILY = "Daily"
    GTC = "GTC"
    DAILY_NO_STOPS = "DailyNoStops"


class MT4MarginCalculationMode(_WireEnum):
    """``marginCalculationMode`` of an MT4 symbol update."""

    FOREX = "Forex"
    CFD = "CFD"
    FUTURES = "Futures"
    CFD_INDEX = "CFDIndex"
    CFD_LEVERAGE = "CFDLeverage"


class MT4MarginControllingType(_WireEnum):
    """``controllingType`` of an MT4 margin-call update."""

    PERCENT = "Percent"
    CURRENCY = "Currency"


class MT4MarginLevelType(_WireEnum):
    """``levelType`` of an MT4 margin-call update."""

    OK = "Ok"
    MARGIN_CALL = "MarginCall"
    STOP_OUT = "StopOut"


class MT4TransactionType(_WireEnum):
    """``type`` of an MT4 ``OnOnlineUpdate`` event: what happened to the account."""

    ADD = "Add"
    DELETE = "Delete"
    UPDATE = "Update"
    CHANGE_GRP = "ChangeGrp"


#: Fields of an MT4 hub payload that arrive as enums, per stream method or push event.
MT4_STREAM_ENUM_FIELDS: dict[str, dict[str, type[_WireEnum]]] = {
    "StreamTrades": {
        "kind": MT4UpdateKind,
        "cmd": MT4TradeCommand,
        "state": MT4TradeRecordState,
        "reason": MT4TradeRecordReason,
        "activationType": MT4ActivationType,
    },
    "StreamUserUpdates": {"kind": MT4UpdateKind},
    "StreamSymbolUpdates": {
        "kind": MT4UpdateKind,
        "tradeMode": MT4TradeMode,
        "profitCalculationMode": MT4ProfitCalculationMode,
        "symbolExecMode": MT4SymbolExecMode,
        "swapType": MT4SwapType,
        "gtcMode": MT4GtcMode,
        "marginCalculationMode": MT4MarginCalculationMode,
    },
    "OnOnlineUpdate": {"type": MT4TransactionType},
    "StreamMarginCallUpdates": {
        "controllingType": MT4MarginControllingType,
        "levelType": MT4MarginLevelType,
    },
}


def convert_enum_fields(payload: Any, fields: dict[str, type[_WireEnum]]) -> Any:
    """Return a copy of ``payload`` with the named fields converted to enum members.

    Anything that is not a ``dict``, and a missing field, is left alone; the
    received payload is never changed.
    """
    if not isinstance(payload, dict):
        return payload
    changed = {k: e.from_wire(payload[k]) for k, e in fields.items() if k in payload}
    return {**payload, **changed} if changed else payload


class MT5ConnectionStatusPayload(TypedDict):
    """``OnMT5ConnectionStatus``: whether the API is connected to the trade platform."""

    connected: bool


class MT5MarginCallPayload(TypedDict):
    """``StreamMarginCallUpdates``: margin-call or stop-out event of one account."""

    login: int
    type: str
    direction: str


class MT5TickPayload(TypedDict):
    symbol: str
    bid: float
    ask: float
    last: float
    lastTime: str
    volumeExt: int
    #: Names of the set tick flags, for example ``"Bid, Ask"``.
    flags: str
    #: Reserved words of the tick record, exactly as the trade server reported
    #: them; always 26 elements.
    reserved: NotRequired[list[int]]


class MT5TicksBatchPayload(TypedDict):
    symbol: str
    ticks: list[MT5TickPayload]


class MT5CleanPayload(TypedDict):
    login: int


class MT5SyncPayload(TypedDict):
    """Empty marker: the trade server finished pushing the full snapshot."""


class MT5ApiDataPayload(TypedDict):
    """One API data record attached to an MT5 account, order, deal or position."""

    appId: int
    id: int
    #: Payload bits as exactly 16 lowercase hexadecimal digits.
    bits: str


class MT5ExternalAccountPayload(TypedDict):
    """One account the user holds in an external trading system."""

    #: Gateway identifier as an unsigned 64-bit decimal string, for example
    #: ``"18446744073709551615"``: a JSON number would lose precision on the
    #: JavaScript side.
    gatewayId: str
    #: Account number in the external system, exactly as stored; opaque.
    account: str


class MT5UserUpdatePayload(TypedDict):
    """Full trading-account record, credentials included."""

    kind: MT5UpdateKind
    login: int | None
    group: str
    name: str | None
    firstName: str | None
    lastName: str | None
    middleName: str | None
    company: str | None
    country: str | None
    city: str | None
    state: str | None
    zipCode: str | None
    address: str | None
    phone: str | None
    email: str | None
    status: str | None
    comment: str | None
    #: Names of the set access rights, for example ``"Trader, Manager"``.
    rights: str | None
    leverage: int
    balance: float | None
    credit: float | None
    agent: int | None
    clientId: int | None
    language: int | None
    registration: str | None
    lastAccess: str | None
    lastPassChange: str | None
    certSerialNumber: NotRequired[int | None]
    account: NotRequired[str | None]
    id: NotRequired[str | None]
    color: NotRequired[int | None]
    interestRate: NotRequired[float | None]
    commissionDaily: NotRequired[float | None]
    commissionMonthly: NotRequired[float | None]
    commissionAgentDaily: NotRequired[float | None]
    commissionAgentMonthly: NotRequired[float | None]
    balancePrevDay: NotRequired[float | None]
    balancePrevMonth: NotRequired[float | None]
    equityPrevDay: NotRequired[float | None]
    equityPrevMonth: NotRequired[float | None]
    lastIp: NotRequired[str | None]
    leadCampaign: NotRequired[str | None]
    leadSource: NotRequired[str | None]
    phonePassword: NotRequired[str | None]
    otpSecret: NotRequired[str | None]
    mqid: NotRequired[str | None]
    #: API data records; ``None`` when the record carries none.
    apiData: NotRequired[list[MT5ApiDataPayload] | None]
    #: Accounts the user holds in external trading systems; ``None`` when the
    #: record has none.
    externalAccounts: NotRequired[list[MT5ExternalAccountPayload] | None]
    #: Platform-assigned visitor identifier of the account as an unsigned 64-bit
    #: decimal string, for example ``"18446744073709551615"``: a JSON number
    #: would lose precision on the JavaScript side. The wire name keeps the
    #: platform's capital ``ID``.
    visitorID: NotRequired[str]
    #: Maximum number of open orders; zero means no per-account limit.
    limitOrders: NotRequired[int]
    #: Maximum total value of open positions; zero means no per-account limit.
    limitPositionsValue: NotRequired[float]


class MT5DealUpdatePayload(TypedDict):
    """A completed trading operation."""

    kind: MT5UpdateKind
    deal: int
    externalId: str | None
    login: int | None
    dealer: int | None
    partyId: int | None
    order: int | None
    positionId: int | None
    action: str | None
    entry: str | None
    reason: str | None
    time: str | None
    timeMsc: str | None
    symbol: str | None
    digits: int | None
    digitsCurrency: int | None
    contractSize: float | None
    price: float | None
    priceSl: float | None
    priceTp: float | None
    pricePosition: float | None
    volume: int | None
    volumeExt: int | None
    volumeClosed: int | None
    volumeClosedExt: int | None
    profit: float | None
    profitRaw: float | None
    value: float | None
    storage: float | None
    commission: float | None
    fee: float | None
    rateProfit: float | None
    rateMargin: float | None
    tickValue: float | None
    tickSize: float | None
    expertId: int | None
    comment: str | None
    gateway: str | None
    flags: int | None
    obsoleteValue: NotRequired[float | None]
    priceGateway: NotRequired[float | None]
    actionGateway: NotRequired[int | None]
    volumeGatewayExt: NotRequired[int | None]
    marketBid: NotRequired[float | None]
    marketAsk: NotRequired[float | None]
    marketLast: NotRequired[float | None]
    #: Names of the set modification flags, for example ``"Price, Volume"``.
    modificationFlags: NotRequired[str | None]
    #: API data records; ``None`` when the record carries none.
    apiData: NotRequired[list[MT5ApiDataPayload] | None]


class MT5OrderUpdatePayload(TypedDict):
    """A pending order and its state."""

    kind: MT5UpdateKind
    order: int | None
    externalId: str | None
    login: int | None
    dealer: int | None
    partyId: int | None
    symbol: str | None
    digits: int | None
    digitsCurrency: int | None
    contractSize: float | None
    state: str | None
    reason: str | None
    type: str | None
    typeFill: str | None
    typeTime: str | None
    timeSetup: str | None
    timeExpiration: str | None
    timeDone: str | None
    timeSetupMsc: str | None
    timeDoneMsc: str | None
    priceOrder: float | None
    priceTrigger: float | None
    priceCurrent: float | None
    priceSl: float | None
    priceTp: float | None
    volumeInitial: int | None
    volumeCurrent: int | None
    volumeInitialExt: int | None
    volumeCurrentExt: int | None
    expertId: int | None
    positionId: int | None
    comment: str | None
    rateMargin: float | None
    activationMode: NotRequired[int | None]
    activationTime: NotRequired[str | None]
    activationPrice: NotRequired[float | None]
    #: Names of the set activation flags of the order.
    activationFlags: NotRequired[str | None]
    positionById: NotRequired[int | None]
    #: Names of the set modification flags, for example ``"Price, Volume"``.
    modificationFlags: NotRequired[str | None]
    #: API data records; ``None`` when the record carries none.
    apiData: NotRequired[list[MT5ApiDataPayload] | None]


class MT5PositionUpdatePayload(TypedDict):
    """An open position and its state."""

    kind: MT5UpdateKind
    position: int | None
    externalId: str | None
    login: int | None
    symbol: str | None
    action: str | None
    reason: str | None
    timeCreate: str | None
    timeUpdate: str | None
    timeCreateMsc: str | None
    timeUpdateMsc: str | None
    priceOpen: float | None
    priceCurrent: float | None
    priceSl: float | None
    priceTp: float | None
    volume: int | None
    volumeExt: int | None
    profit: float | None
    storage: float | None
    rateProfit: float | None
    rateMargin: float | None
    expertId: int | None
    expertPositionId: int | None
    comment: str | None
    dealer: int | None
    activationMode: str | None
    activationTime: str | None
    activationPrice: float | None
    #: Names of the set modification flags of the position.
    modificationFlags: str | None
    digits: NotRequired[int | None]
    digitsCurrency: NotRequired[int | None]
    contractSize: NotRequired[float | None]
    obsoleteValue: NotRequired[float | None]
    #: Names of the set activation flags of the position.
    activationFlags: NotRequired[str | None]
    actionGateway: NotRequired[int | None]
    priceGateway: NotRequired[float | None]
    volumeGatewayExt: NotRequired[int | None]
    #: API data records; ``None`` when the record carries none.
    apiData: NotRequired[list[MT5ApiDataPayload] | None]


class MT5SymbolSessionPayload(TypedDict):
    """One quoting or trading session window of a symbol."""

    open: int | None
    openHours: int | None
    openMinutes: int | None
    close: int | None
    closeHours: int | None
    closeMinutes: int | None


class MT5SymbolUpdatePayload(TypedDict):
    """Full symbol-configuration record, including calendars and tick filters."""

    kind: MT5UpdateKind
    symbol: str | None
    path: str | None
    description: str | None
    currencyBase: str | None
    currencyProfit: str | None
    currencyMargin: str | None
    digits: int | None
    tradeMode: str | None
    calcMode: str | None
    execMode: str | None
    gtcMode: str | None
    spread: int | None
    spreadBalance: int | None
    spreadDiff: int | None
    spreadDiffBalance: int | None
    tickValue: float | None
    tickSize: float | None
    contractSize: float | None
    stopsLevel: int | None
    freezeLevel: int | None
    volumeMin: int | None
    volumeMax: int | None
    volumeStep: int | None
    volumeLimit: int | None
    volumeMinExt: int | None
    volumeMaxExt: int | None
    volumeStepExt: int | None
    volumeLimitExt: int | None
    marginInitial: float | None
    marginMaintenance: float | None
    marginLong: float | None
    marginShort: float | None
    marginLimit: float | None
    #: Initial margin rate per margin type, keyed by the type's name.
    marginRateInitial: NotRequired[dict[str, float] | None]
    #: Maintenance margin rate per margin type, keyed by the type's name.
    marginRateMaintenance: NotRequired[dict[str, float] | None]
    swapMode: str | None
    swapLong: float | None
    swapShort: float | None
    swap3Day: str | None
    timeStart: str | None
    timeExpiration: str | None
    isin: NotRequired[str | None]
    international: NotRequired[str | None]
    basis: NotRequired[str | None]
    source: NotRequired[str | None]
    page: NotRequired[str | None]
    currencyBaseDigits: NotRequired[int | None]
    currencyProfitDigits: NotRequired[int | None]
    currencyMarginDigits: NotRequired[int | None]
    color: NotRequired[int | None]
    colorBackground: NotRequired[int | None]
    point: NotRequired[float | None]
    multiply: NotRequired[float | None]
    #: Names of the set tick flags of the instrument.
    tickFlags: NotRequired[str | None]
    tickBookDepth: NotRequired[int | None]
    filterSoft: NotRequired[int | None]
    filterSoftTicks: NotRequired[int | None]
    filterHard: NotRequired[int | None]
    filterHardTicks: NotRequired[int | None]
    filterDiscard: NotRequired[int | None]
    filterSpreadMax: NotRequired[int | None]
    filterSpreadMin: NotRequired[int | None]
    #: Names of the set order-filling flags the instrument allows.
    fillFlags: NotRequired[str | None]
    #: Names of the set order-expiration flags the instrument allows.
    expirFlags: NotRequired[str | None]
    quotesTimeout: NotRequired[int | None]
    #: Names of the set margin calculation flags.
    marginFlags: NotRequired[str | None]
    marginStop: NotRequired[float | None]
    marginStopLimit: NotRequired[float | None]
    #: Quote sessions, one list per weekday, Sunday first; ``None`` when the
    #: record carries none. Every list keeps the server's positional layout, so
    #: unused slots are present as zeroed sessions.
    sessionQuote: NotRequired[list[list[MT5SymbolSessionPayload]] | None]
    #: Trade sessions, same layout as ``sessionQuote``.
    sessionTrade: NotRequired[list[list[MT5SymbolSessionPayload]] | None]
    #: Names of the set request-execution flags.
    reFlags: NotRequired[str | None]
    reTimeout: NotRequired[int | None]
    ieCheckMode: NotRequired[str | None]
    ieTimeout: NotRequired[int | None]
    ieSlipProfit: NotRequired[int | None]
    ieSlipLosing: NotRequired[int | None]
    ieVolumeMax: NotRequired[int | None]
    priceSettle: NotRequired[float | None]
    priceLimitMax: NotRequired[float | None]
    priceLimitMin: NotRequired[float | None]
    #: Names of the set trading flags of the instrument.
    tradeFlags: NotRequired[str | None]
    #: Names of the set order flags of the instrument.
    orderFlags: NotRequired[str | None]
    optionsMode: NotRequired[str | None]
    priceStrike: NotRequired[float | None]
    marginRateLiquidity: NotRequired[float | None]
    faceValue: NotRequired[float | None]
    accruedInterest: NotRequired[float | None]
    spliceType: NotRequired[str | None]
    spliceTimeType: NotRequired[str | None]
    spliceTimeDays: NotRequired[int | None]
    marginHedged: NotRequired[float | None]
    marginRateCurrency: NotRequired[float | None]
    filterGap: NotRequired[int | None]
    filterGapTicks: NotRequired[int | None]
    chartMode: NotRequired[str | None]
    #: Names of the set instant-execution flags.
    ieFlags: NotRequired[str | None]
    ieVolumeMaxExt: NotRequired[int | None]
    category: NotRequired[str | None]
    exchange: NotRequired[str | None]
    cfi: NotRequired[str | None]
    sector: NotRequired[str | None]
    industry: NotRequired[str | None]
    country: NotRequired[str | None]
    subscriptionsDelay: NotRequired[int | None]
    swapYearDays: NotRequired[int | None]
    #: Names of the set swap flags.
    swapFlags: NotRequired[str | None]
    swapRateSunday: NotRequired[float | None]
    swapRateMonday: NotRequired[float | None]
    swapRateTuesday: NotRequired[float | None]
    swapRateWednesday: NotRequired[float | None]
    swapRateThursday: NotRequired[float | None]
    swapRateFriday: NotRequired[float | None]
    swapRateSaturday: NotRequired[float | None]


class MT4ConnectionStatusPayload(TypedDict):
    """``OnMT4ConnectionStatus``: whether the API is connected to the trade platform."""

    connected: bool


class MT4TickPayload(TypedDict):
    symbol: str
    bid: float
    ask: float
    lastTime: str | None


class MT4TicksBatchPayload(TypedDict):
    """``OnTicksBatch``: ticks of one symbol since the previous batch, oldest first."""

    symbol: str
    ticks: list[MT4TickPayload]


class MT4TicksPayload(TypedDict):
    """``OnTicks``: ticks of every symbol, oldest first, never empty."""

    ticks: list[MT4TickPayload]


class MT4BidAskPayload(TypedDict):
    bid: float
    ask: float


class MT4OhlcPayload(TypedDict):
    """One candle; bid and ask are aggregated separately, so a pair may not come from one tick."""

    symbol: str
    open: MT4BidAskPayload
    maximum: MT4BidAskPayload
    minimum: MT4BidAskPayload
    close: MT4BidAskPayload
    lastTime: str | None
    #: Number of ticks the candle was built from.
    volume: int


class MT4TicksOhlcPayload(TypedDict):
    """``OnTicksOHLC``: a candle for every symbol that ticked during the period, never empty."""

    ticks: list[MT4OhlcPayload]


class MT4MarginCallPayload(TypedDict):
    login: int
    group: str | None
    leverage: int
    #: Time of the last update, as Unix time in seconds.
    updated: int
    balance: float
    equity: float
    volumeLots: float
    margin: float
    free: float
    level: float
    controllingType: MT4MarginControllingType
    levelType: MT4MarginLevelType


class MT4MarginUpdatesPayload(TypedDict):
    """``OnMarginUpdate``: margin snapshots of several accounts, once per second."""

    margins: list[MT4MarginCallPayload]


class MT4OnlineUpdatePayload(TypedDict):
    """``OnOnlineUpdate``: ``type`` says whether the account went online or offline."""

    type: MT4TransactionType
    login: int


class MT4DebugPayload(TypedDict):
    """Diagnostic message about the bound trade platform connection."""

    category: str
    message: str
    data: Any | None


class MT4TradeUpdatePayload(TypedDict):
    """``StreamTrades``: an order changing state on the trade server."""

    kind: MT4UpdateKind
    order: int
    login: int
    symbol: str
    cmd: MT4TradeCommand
    volumeLots: float
    openPrice: float
    openTime: str
    sl: float
    tp: float
    closePrice: float
    closeTime: str
    commission: float
    storage: float
    profit: float
    taxes: float
    comment: str
    state: MT4TradeRecordState
    reason: MT4TradeRecordReason
    activationType: MT4ActivationType
    magic: int
    marginRate: float
    digits: int
    expiration: str | None
    timeStamp: str
    commissionAgent: float
    gatewayVolume: int
    gatewayVolumeLots: float
    gatewayOrder: int
    gatewayOpenPrice: int
    gatewayClosePrice: int
    #: Currency conversion rates recorded with the order.
    convRates: list[float]
    #: Base64 string of the reserved conversion bytes recorded with the order.
    convReserv: str
    #: API data blocks recorded with the order.
    apiData: list[int]


class MT4UserUpdatePayload(TypedDict):
    """``StreamUserUpdates``: full account record, credentials included."""

    kind: MT4UpdateKind
    login: int
    group: str
    name: str
    country: str
    leverage: int
    balance: float
    credit: float
    enabled: bool
    readOnly: bool
    regDate: str
    lastDate: str
    email: str
    phone: str
    comment: str
    enableFlags: int
    #: Raw enable flag as the trade server reports it (negative and other
    #: non-zero values are possible), not a boolean.
    enableChangePassword: NotRequired[int]
    #: Raw enable flag as the trade server reports it, not a boolean.
    enableOtp: NotRequired[int]
    #: Reserved enable-flag words of the account record.
    enableReserved: list[int]
    timeStamp: str
    city: str
    state: str
    zipCode: str
    address: str
    leadSource: str
    id: str
    status: str
    agentAccount: int
    #: Last known IPv4 address in integer form.
    lastIp: int
    prevMonthBalance: float
    prevBalance: float
    interestRate: float
    taxes: float
    prevMonthEquity: float
    prevEquity: float
    #: Base64 string of the 16 raw reserved bytes of the account record: the
    #: block is returned as bytes, never through a float, so signaling NaN
    #: payloads survive unchanged.
    reserved2: NotRequired[str]
    #: Raw send-reports flag as the trade server reports it, not a boolean.
    sendReports: NotRequired[int]
    userColor: int
    #: Base64 string of the reserved bytes of the account record.
    unused: str
    #: Base64 string of the account password (fixed 16-byte value).
    password: str
    #: Base64 string of the investor (read-only) password (fixed 16 bytes).
    passwordInvestor: str
    passwordPhone: str
    #: Base64 string of the one-time-password secret (fixed 32-byte key).
    otpSecret: str
    #: Base64 string of the API data bytes of the account record.
    apiData: str
    secureReserved: str
    mqid: int


class MT4SymbolSessionPayload(TypedDict):
    """One open/close window of a symbol's quoting or trading session."""

    openHour: int
    openMinute: int
    closeHour: int
    closeMinute: int
    #: Alignment block the platform carries with the window, returned exactly
    #: as stored; always 7 elements.
    align: list[int]


class MT4SymbolDaySessionsPayload(TypedDict):
    """Quote and trade sessions of a symbol for one weekday."""

    #: Weekday: 0 = Sunday, 1 = Monday, …, 6 = Saturday.
    dayOfWeek: int
    quoteOvernight: int
    tradeOvernight: int
    #: Reserved words of the weekday record.
    reserved: list[int]
    #: Quote sessions in the server's positional order; unused slots are zeroed windows.
    quote: list[MT4SymbolSessionPayload]
    #: Trade sessions in the server's positional order; unused slots are zeroed windows.
    trade: list[MT4SymbolSessionPayload]


class MT4SymbolUpdatePayload(TypedDict):
    """``OnSymbolUpdate``/``StreamSymbolUpdates``: full symbol-configuration record."""

    kind: MT4UpdateKind
    symbol: str
    description: str
    currency: str
    digits: int
    tradeMode: MT4TradeMode
    spread: int
    stopsLevel: int
    freezeLevel: int
    contractSize: float
    tickValue: float
    tickSize: float
    marginInitial: float
    marginMaintenance: float
    source: NotRequired[str]
    type: NotRequired[int]
    backgroundColor: NotRequired[int]
    count: NotRequired[int]
    countOriginal: NotRequired[int]
    realtime: NotRequired[int]
    starting: NotRequired[str]
    expiration: NotRequired[str]
    profitCalculationMode: NotRequired[MT4ProfitCalculationMode]
    profitReserved: NotRequired[int]
    filter: NotRequired[int]
    filterCounter: NotRequired[int]
    filterLimit: NotRequired[float]
    filterSmoothing: NotRequired[int]
    filterReserved: NotRequired[float]
    logging: NotRequired[int]
    spreadBalance: NotRequired[int]
    symbolExecMode: NotRequired[MT4SymbolExecMode]
    swapEnable: NotRequired[int]
    swapType: NotRequired[MT4SwapType]
    swapLong: NotRequired[float]
    swapShort: NotRequired[float]
    swapRollover3Days: NotRequired[int]
    gtcMode: NotRequired[MT4GtcMode]
    marginCalculationMode: NotRequired[MT4MarginCalculationMode]
    marginHedged: NotRequired[float]
    marginDivider: NotRequired[float]
    percentage: NotRequired[float]
    point: NotRequired[float]
    multiply: NotRequired[float]
    bidTickValue: NotRequired[float]
    askTickValue: NotRequired[float]
    longOnly: NotRequired[int]
    instantMaxVolume: NotRequired[int]
    marginCurrency: NotRequired[str]
    marginHedgedStrong: NotRequired[int]
    valueDate: NotRequired[str]
    quotesDelay: NotRequired[int]
    swapOpenPrice: NotRequired[int]
    swapVariationMargin: NotRequired[int]
    #: One entry per weekday, Sunday first.
    sessions: NotRequired[list[MT4SymbolDaySessionsPayload]]
    #: Reserved words of the symbol record.
    unused: NotRequired[list[int]]
    #: Reserved words of the symbol record used by external systems.
    externalUnused: NotRequired[list[int]]


__all__ = [
    "MT4ActivationType",
    "MT4BidAskPayload",
    "MT4ConnectionStatusPayload",
    "MT4DebugPayload",
    "MT4GtcMode",
    "MT4MarginCalculationMode",
    "MT4MarginCallPayload",
    "MT4MarginControllingType",
    "MT4MarginLevelType",
    "MT4MarginUpdatesPayload",
    "MT4OhlcPayload",
    "MT4OnlineUpdatePayload",
    "MT4ProfitCalculationMode",
    "MT4SwapType",
    "MT4SymbolDaySessionsPayload",
    "MT4SymbolExecMode",
    "MT4SymbolSessionPayload",
    "MT4SymbolUpdatePayload",
    "MT4TickPayload",
    "MT4TicksBatchPayload",
    "MT4TicksOhlcPayload",
    "MT4TicksPayload",
    "MT4TradeCommand",
    "MT4TradeMode",
    "MT4TradeRecordReason",
    "MT4TradeRecordState",
    "MT4TradeUpdatePayload",
    "MT4TransactionType",
    "MT4UpdateKind",
    "MT4UserUpdatePayload",
    "MT5ApiDataPayload",
    "MT5CleanPayload",
    "MT5ConnectionStatusPayload",
    "MT5DealUpdatePayload",
    "MT5ExternalAccountPayload",
    "MT5MarginCallPayload",
    "MT5OrderUpdatePayload",
    "MT5PositionUpdatePayload",
    "MT5SymbolSessionPayload",
    "MT5SymbolUpdatePayload",
    "MT5SyncPayload",
    "MT5TickPayload",
    "MT5TicksBatchPayload",
    "MT5UpdateKind",
    "MT5UserUpdatePayload",
]
