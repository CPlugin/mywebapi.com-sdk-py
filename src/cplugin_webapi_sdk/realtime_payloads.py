"""Typed payloads of the MT5 v2 hub events.

Every payload is a plain ``dict`` as received from the hub; the ``TypedDict``
classes below only describe it for type checkers and editors. Keys are the wire
names (camelCase), exactly as the hub serialises them. A nullable field is always
present and is ``None`` when the trade server did not report it. Dates are
ISO 8601 strings.

``kind`` of the record updates (users, deals, orders, positions, symbols) is
delivered to callbacks as an :class:`MT5UpdateKind`, a ``str`` enum, so
``payload["kind"] == "Added"`` and ``payload["kind"] is MT5UpdateKind.ADDED`` are
both true. On the wire the hub sends the number of the member today
(``0`` Added, ``1`` Updated, ``2`` Deleted, ``3`` Archived, ``4`` Restored); the
SDK accepts the number or the name, so a server release that switches to names
changes nothing for callers. A value this SDK does not know is passed through
unchanged.
"""

from __future__ import annotations

import enum
from typing import Any, TypedDict


class MT5UpdateKind(str, enum.Enum):
    """What happened to a record, the ``kind`` of the record update payloads."""

    ADDED = "Added"
    UPDATED = "Updated"
    DELETED = "Deleted"
    #: Users only.
    ARCHIVED = "Archived"
    #: Users only.
    RESTORED = "Restored"

    @classmethod
    def from_wire(cls, value: Any) -> Any:
        """Convert the wire value (number or name) to a member.

        Returns ``value`` unchanged when it is neither a known number nor a
        known name, so a newer server never breaks an older SDK.
        """
        if isinstance(value, cls):
            return value
        if isinstance(value, bool):
            return value
        if isinstance(value, int):
            members = list(cls)
            return members[value] if 0 <= value < len(members) else value
        if isinstance(value, str):
            for member in cls:
                if member.value.lower() == value.lower():
                    return member
        return value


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


__all__ = [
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
