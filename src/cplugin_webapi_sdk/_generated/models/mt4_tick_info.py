from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4TickInfo")



@_attrs_define
class MT4TickInfo:
    """ v2 record describing the last known tick for a trading symbol. Cached
    snapshot of bid/ask quote — for sub-second updates, prefer the SignalR
    tick stream over polling this endpoint. The platform's `TickInfo`
    has no additional fields; the curated record is 1:1 on field semantics
    with the platform, only the timestamp source field is renamed for
    readability (`Ctm` → `Time`).

        Attributes:
            ask (float | Unset): Ask price (best price at which the broker is selling)
            bid (float | Unset): Bid price (best price at which the broker is buying)
            symbol (None | str | Unset): Symbol the tick applies to (e.g. "EURUSD")
            time (datetime.datetime | Unset): Server-side tick timestamp (UTC)
     """

    ask: float | Unset = UNSET
    bid: float | Unset = UNSET
    symbol: None | str | Unset = UNSET
    time: datetime.datetime | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        ask = self.ask

        bid = self.bid

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ask is not UNSET:
            field_dict["ask"] = ask
        if bid is not UNSET:
            field_dict["bid"] = bid
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if time is not UNSET:
            field_dict["time"] = time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ask = d.pop("ask", UNSET)

        bid = d.pop("bid", UNSET)

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time,  Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)




        mt4_tick_info = cls(
            ask=ask,
            bid=bid,
            symbol=symbol,
            time=time,
        )

        return mt4_tick_info

