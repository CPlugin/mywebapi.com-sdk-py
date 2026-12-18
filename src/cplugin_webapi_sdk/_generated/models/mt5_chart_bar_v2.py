from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT5ChartBarV2")



@_attrs_define
class MT5ChartBarV2:
    """ One OHLC bar of a symbol's chart history, v2 read record. The trade server keeps
    history as minutes; bars of a coarser period are aggregated from those minutes
    on the boundaries of the server's trading time.

        Attributes:
            close (float | Unset): Close price — the price at the end of the bar's minute.
            date_time (datetime.datetime | Unset): The same bar opening time as a date-time without offset, for direct
                display.
            high (float | Unset): Highest price reached inside the bar.
            low (float | Unset): Lowest price reached inside the bar.
            open_ (float | Unset): Open price — the price at the beginning of the bar's minute.
            spread (int | Unset): Lowest spread, in points, recorded while the bar was forming.
            tick_volume (int | Unset): Tick volume: the number of incoming ticks that moved the quote during the bar.
                Consecutive ticks with the same price count once. A whole number up to 18446744073709551615. A JavaScript
                client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
                (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            time (int | Unset): Bar opening time — seconds since 01.01.1970, in the trade server's trading time.
            volume (int | Unset): Real traded volume executed during the bar. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
     """

    close: float | Unset = UNSET
    date_time: datetime.datetime | Unset = UNSET
    high: float | Unset = UNSET
    low: float | Unset = UNSET
    open_: float | Unset = UNSET
    spread: int | Unset = UNSET
    tick_volume: int | Unset = UNSET
    time: int | Unset = UNSET
    volume: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        close = self.close

        date_time: str | Unset = UNSET
        if not isinstance(self.date_time, Unset):
            date_time = self.date_time.isoformat()

        high = self.high

        low = self.low

        open_ = self.open_

        spread = self.spread

        tick_volume = self.tick_volume

        time = self.time

        volume = self.volume


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if close is not UNSET:
            field_dict["close"] = close
        if date_time is not UNSET:
            field_dict["dateTime"] = date_time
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

        _date_time = d.pop("dateTime", UNSET)
        date_time: datetime.datetime | Unset
        if isinstance(_date_time,  Unset):
            date_time = UNSET
        else:
            date_time = datetime.datetime.fromisoformat(_date_time)




        high = d.pop("high", UNSET)

        low = d.pop("low", UNSET)

        open_ = d.pop("open", UNSET)

        spread = d.pop("spread", UNSET)

        tick_volume = d.pop("tickVolume", UNSET)

        time = d.pop("time", UNSET)

        volume = d.pop("volume", UNSET)

        mt5_chart_bar_v2 = cls(
            close=close,
            date_time=date_time,
            high=high,
            low=low,
            open_=open_,
            spread=spread,
            tick_volume=tick_volume,
            time=time,
            volume=volume,
        )

        return mt5_chart_bar_v2

