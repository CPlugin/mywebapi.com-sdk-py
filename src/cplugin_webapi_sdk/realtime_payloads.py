"""Typed payloads and enums of the MT4 and MT5 v2 hub events.

Every payload is a plain ``dict`` as received from the hub; the ``TypedDict``
classes below only describe it for type checkers and editors. Keys are the wire
names (camelCase), exactly as the hub serialises them. A nullable field is always
present and is ``None`` when the trade server did not report it. Dates are
ISO 8601 strings.

Enum fields (MT5 ``kind``; MT4 ``kind``, ``cmd``, ``tradeMode``,
``controllingType``, ``levelType``) are delivered as ``str`` enums, for example an
:class:`MT5UpdateKind`, so
``payload["kind"] == "Added"`` and ``payload["kind"] is MT5UpdateKind.ADDED`` are
both true. On the wire the hub sends the number of the member today
(``0`` Added, ``1`` Updated, ``2`` Deleted, ``3`` Archived, ``4`` Restored); the
SDK accepts the number or the name, so a server release that switches to names
changes nothing for callers. The other enums behave the same way. A value this
SDK does not know is passed through unchanged (the raw number or string).
"""

from __future__ import annotations

import enum
from typing import Any, TypedDict


class _WireEnum(str, enum.Enum):
    """Base of the hub enums: a ``str`` enum that reads the wire number or name.

    Members are declared in the order of the server enum, so the position is
    the number the hub sends today.
    """

    @classmethod
    def from_wire(cls, value: Any) -> Any:
        """Convert the wire value (number or name, any case) to a member.

        Returns ``value`` unchanged when it is neither a known number nor a
        known name, so a newer server never breaks an older SDK.
        """
        if isinstance(value, cls) or isinstance(value, bool):
            return value
        if isinstance(value, int):
            members = list(cls)
            return members[value] if 0 <= value < len(members) else value
        if isinstance(value, str):
            for member in cls:
                if member.value.lower() == value.lower():
                    return member
        return value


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


class MT4TradeMode(_WireEnum):
    """``tradeMode`` of an MT4 symbol update."""

    NO = "No"
    CLOSE = "Close"
    FULL = "Full"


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
    "StreamTrades": {"kind": MT4UpdateKind, "cmd": MT4TradeCommand},
    "StreamUserUpdates": {"kind": MT4UpdateKind},
    "StreamSymbolUpdates": {"kind": MT4UpdateKind, "tradeMode": MT4TradeMode},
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
    connected: bool


class MT5MarginCallPayload(TypedDict):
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
    flags: str


class MT5TicksBatchPayload(TypedDict):
    symbol: str
    ticks: list[MT5TickPayload]


class MT5CleanPayload(TypedDict):
    login: int


class MT5SyncPayload(TypedDict):
    """Empty marker: the trade server finished pushing the full snapshot."""


class MT5UserUpdatePayload(TypedDict):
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


class MT5DealUpdatePayload(TypedDict):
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


class MT5OrderUpdatePayload(TypedDict):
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


class MT5PositionUpdatePayload(TypedDict):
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
    modificationFlags: str | None


class MT5SymbolUpdatePayload(TypedDict):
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
    swapMode: str | None
    swapLong: float | None
    swapShort: float | None
    swap3Day: str | None
    timeStart: str | None
    timeExpiration: str | None


class MT4TickPayload(TypedDict):
    symbol: str
    bid: float
    ask: float
    lastTime: str | None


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


class MT4SymbolUpdatePayload(TypedDict):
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


__all__ = [
    "MT4BidAskPayload",
    "MT4MarginCallPayload",
    "MT4MarginControllingType",
    "MT4MarginLevelType",
    "MT4MarginUpdatesPayload",
    "MT4OhlcPayload",
    "MT4OnlineUpdatePayload",
    "MT4SymbolUpdatePayload",
    "MT4TickPayload",
    "MT4TicksOhlcPayload",
    "MT4TicksPayload",
    "MT4TradeCommand",
    "MT4TransactionType",
    "MT4TradeMode",
    "MT4UpdateKind",
    "MT5CleanPayload",
    "MT5ConnectionStatusPayload",
    "MT5DealUpdatePayload",
    "MT5MarginCallPayload",
    "MT5OrderUpdatePayload",
    "MT5PositionUpdatePayload",
    "MT5SymbolUpdatePayload",
    "MT5SyncPayload",
    "MT5TickPayload",
    "MT5TicksBatchPayload",
    "MT5UpdateKind",
    "MT5UserUpdatePayload",
]
