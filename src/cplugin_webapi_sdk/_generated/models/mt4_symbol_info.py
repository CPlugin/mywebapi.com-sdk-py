from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.commission_type import CommissionType
from ..models.symbol_price_direction import SymbolPriceDirection
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4SymbolInfo")



@_attrs_define
class MT4SymbolInfo:
    """ v2 record describing a single symbol as held in the platform's cached
    copy: the full platform `SymbolInfo`. Besides the live quote fields
    (Bid/Ask, session High/Low, tick precision, spread, last-tick direction and
    timestamp) it carries the record's cache counters, the client visibility
    flag and the broker's commission configuration.

        Attributes:
            ask (float | Unset): Current ask price
            bid (float | Unset): Current bid price
            comm_type (CommissionType | Unset):
            commission (float | Unset): Broker commission charged for the symbol
            count (int | Unset): Tick counter of the cached record (platform bookkeeping)
            digits (int | Unset): Number of digits after decimal point for prices on this symbol
            direction (SymbolPriceDirection | Unset):
            high (float | Unset): Session high price
            last_time (datetime.datetime | None | Unset): Timestamp of the last tick; null when the live connection has not
                yet
                            observed a tick for this symbol since connect.
            low (float | Unset): Session low price
            point (float | Unset): Point size (e.g. 0.00001 for 5-digit FX); price increment per point
            spread (int | Unset): Current spread, in points
            spread_balance (int | Unset): Spread balance correction of the cached record
            symbol (None | str | Unset): Symbol name (e.g. "EURUSD")
            type_ (int | Unset): Security group index this symbol belongs to (refers to ConGroupSec)
            update_flag (int | Unset): Update flag of the cached record (platform bookkeeping)
            visible (bool | Unset): Whether the symbol is visible to client terminals
     """

    ask: float | Unset = UNSET
    bid: float | Unset = UNSET
    comm_type: CommissionType | Unset = UNSET
    commission: float | Unset = UNSET
    count: int | Unset = UNSET
    digits: int | Unset = UNSET
    direction: SymbolPriceDirection | Unset = UNSET
    high: float | Unset = UNSET
    last_time: datetime.datetime | None | Unset = UNSET
    low: float | Unset = UNSET
    point: float | Unset = UNSET
    spread: int | Unset = UNSET
    spread_balance: int | Unset = UNSET
    symbol: None | str | Unset = UNSET
    type_: int | Unset = UNSET
    update_flag: int | Unset = UNSET
    visible: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        ask = self.ask

        bid = self.bid

        comm_type: str | Unset = UNSET
        if not isinstance(self.comm_type, Unset):
            comm_type = self.comm_type.value


        commission = self.commission

        count = self.count

        digits = self.digits

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction.value


        high = self.high

        last_time: None | str | Unset
        if isinstance(self.last_time, Unset):
            last_time = UNSET
        elif isinstance(self.last_time, datetime.datetime):
            last_time = self.last_time.isoformat()
        else:
            last_time = self.last_time

        low = self.low

        point = self.point

        spread = self.spread

        spread_balance = self.spread_balance

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        type_ = self.type_

        update_flag = self.update_flag

        visible = self.visible


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ask is not UNSET:
            field_dict["ask"] = ask
        if bid is not UNSET:
            field_dict["bid"] = bid
        if comm_type is not UNSET:
            field_dict["commType"] = comm_type
        if commission is not UNSET:
            field_dict["commission"] = commission
        if count is not UNSET:
            field_dict["count"] = count
        if digits is not UNSET:
            field_dict["digits"] = digits
        if direction is not UNSET:
            field_dict["direction"] = direction
        if high is not UNSET:
            field_dict["high"] = high
        if last_time is not UNSET:
            field_dict["lastTime"] = last_time
        if low is not UNSET:
            field_dict["low"] = low
        if point is not UNSET:
            field_dict["point"] = point
        if spread is not UNSET:
            field_dict["spread"] = spread
        if spread_balance is not UNSET:
            field_dict["spreadBalance"] = spread_balance
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if type_ is not UNSET:
            field_dict["type"] = type_
        if update_flag is not UNSET:
            field_dict["updateFlag"] = update_flag
        if visible is not UNSET:
            field_dict["visible"] = visible

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ask = d.pop("ask", UNSET)

        bid = d.pop("bid", UNSET)

        _comm_type = d.pop("commType", UNSET)
        comm_type: CommissionType | Unset
        if isinstance(_comm_type,  Unset):
            comm_type = UNSET
        else:
            comm_type = CommissionType(_comm_type)




        commission = d.pop("commission", UNSET)

        count = d.pop("count", UNSET)

        digits = d.pop("digits", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: SymbolPriceDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = SymbolPriceDirection(_direction)




        high = d.pop("high", UNSET)

        def _parse_last_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_time_type_0 = datetime.datetime.fromisoformat(data)



                return last_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_time = _parse_last_time(d.pop("lastTime", UNSET))


        low = d.pop("low", UNSET)

        point = d.pop("point", UNSET)

        spread = d.pop("spread", UNSET)

        spread_balance = d.pop("spreadBalance", UNSET)

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        type_ = d.pop("type", UNSET)

        update_flag = d.pop("updateFlag", UNSET)

        visible = d.pop("visible", UNSET)

        mt4_symbol_info = cls(
            ask=ask,
            bid=bid,
            comm_type=comm_type,
            commission=commission,
            count=count,
            digits=digits,
            direction=direction,
            high=high,
            last_time=last_time,
            low=low,
            point=point,
            spread=spread,
            spread_balance=spread_balance,
            symbol=symbol,
            type_=type_,
            update_flag=update_flag,
            visible=visible,
        )

        return mt4_symbol_info

