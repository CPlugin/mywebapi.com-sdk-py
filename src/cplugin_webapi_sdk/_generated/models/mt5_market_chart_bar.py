from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT5MarketChartBar")



@_attrs_define
class MT5MarketChartBar:
    """ One minute bar of a symbol, as sent for a history change.

        Attributes:
            close (float | Unset): Close price of the minute.
            high (float | Unset): Highest price of the minute.
            low (float | Unset): Lowest price of the minute.
            open_ (float | Unset): Open price. Must be greater than zero and within the low-high range; a zero or missing
                value is refused.
            spread (int | Unset): Lowest spread, in points, recorded while the minute was forming.
            tick_volume (int | Unset): Tick volume — the number of incoming ticks that moved the quote during the minute. A
                whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            time (datetime.datetime | None | Unset): Bar opening time as a trading time of the trade server. Mandatory.
            volume (int | Unset): Real traded volume executed during the minute. A whole number up to 18446744073709551615.
                A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
     """

    close: float | Unset = UNSET
    high: float | Unset = UNSET
    low: float | Unset = UNSET
    open_: float | Unset = UNSET
    spread: int | Unset = UNSET
    tick_volume: int | Unset = UNSET
    time: datetime.datetime | None | Unset = UNSET
    volume: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        close = self.close

        high = self.high

        low = self.low

        open_ = self.open_

        spread = self.spread

        tick_volume = self.tick_volume

        time: None | str | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        elif isinstance(self.time, datetime.datetime):
            time = self.time.isoformat()
        else:
            time = self.time

        volume = self.volume


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if close is not UNSET:
            field_dict["close"] = close
        if high is not UNSET:
            field_dict["high"] = high
        if low is not UNSET:
            field_dict["low"] = low
        if open_ is not UNSET:
            field_dict["open"] = open_
        if spread is not UNSET:
            field_dict["spread"] = spread
        if tick_volume is not UNSET:
            field_dict["tickVolume"] = tick_volume
        if time is not UNSET:
            field_dict["time"] = time
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        close = d.pop("close", UNSET)

        high = d.pop("high", UNSET)

        low = d.pop("low", UNSET)

        open_ = d.pop("open", UNSET)

        spread = d.pop("spread", UNSET)

        tick_volume = d.pop("tickVolume", UNSET)

        def _parse_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_type_0 = datetime.datetime.fromisoformat(data)



                return time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))


        volume = d.pop("volume", UNSET)

        mt5_market_chart_bar = cls(
            close=close,
            high=high,
            low=low,
            open_=open_,
            spread=spread,
            tick_volume=tick_volume,
            time=time,
            volume=volume,
        )

        return mt5_market_chart_bar

