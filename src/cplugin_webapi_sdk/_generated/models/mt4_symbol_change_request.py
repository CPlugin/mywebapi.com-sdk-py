from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.symbol_exec_mode import SymbolExecMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4SymbolChangeRequest")



@_attrs_define
class MT4SymbolChangeRequest:
    """ POST body for the `SymbolChange` endpoint, which asks the trade server directly. Maps 1:1 to the
    the platform's `SymbolProperties` struct (the public properties, not the
    underscore-prefixed backing fields). The struct's 8-int `Reserved`
    padding is dropped from the v2 contract.

    <br>
    Every attribute except `Symbol` is optional: an attribute left out of the body keeps the
    value the trade server currently holds for the symbol. Only the attributes that are present
    are applied.
    <br>Use cases: dealers and exchange operators adjusting per-symbol spread,
    stops level, smoothing, or quote-color metadata without touching the broader
    symbol configuration. Heavier write operations (currency, calc mode,
    margin, swap) live on the separate `CfgUpdateSymbol`

        Attributes:
            color (int | None | Unset): Quote display color (raw int; broker UI convention)
            exe_mode (None | SymbolExecMode | Unset): Order execution mode (Request/Instant/Market/Exchange)
            smoothing (int | None | Unset): Quote-smoothing parameter (raw int; broker-defined)
            spread (int | None | Unset): Spread (in points; 0 = market spread)
            spread_balance (int | None | Unset): Spread imbalance offset (in points)
            stops_level (int | None | Unset): Minimum allowed stops distance from market (in points)
            symbol (None | str | Unset): Symbol name (max 12 chars — the platform's fixed slot)
     """

    color: int | None | Unset = UNSET
    exe_mode: None | SymbolExecMode | Unset = UNSET
    smoothing: int | None | Unset = UNSET
    spread: int | None | Unset = UNSET
    spread_balance: int | None | Unset = UNSET
    stops_level: int | None | Unset = UNSET
    symbol: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        color: int | None | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        exe_mode: None | str | Unset
        if isinstance(self.exe_mode, Unset):
            exe_mode = UNSET
        elif isinstance(self.exe_mode, SymbolExecMode):
            exe_mode = self.exe_mode.value
        else:
            exe_mode = self.exe_mode

        smoothing: int | None | Unset
        if isinstance(self.smoothing, Unset):
            smoothing = UNSET
        else:
            smoothing = self.smoothing

        spread: int | None | Unset
        if isinstance(self.spread, Unset):
            spread = UNSET
        else:
            spread = self.spread

        spread_balance: int | None | Unset
        if isinstance(self.spread_balance, Unset):
            spread_balance = UNSET
        else:
            spread_balance = self.spread_balance

        stops_level: int | None | Unset
        if isinstance(self.stops_level, Unset):
            stops_level = UNSET
        else:
            stops_level = self.stops_level

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if color is not UNSET:
            field_dict["color"] = color
        if exe_mode is not UNSET:
            field_dict["exeMode"] = exe_mode
        if smoothing is not UNSET:
            field_dict["smoothing"] = smoothing
        if spread is not UNSET:
            field_dict["spread"] = spread
        if spread_balance is not UNSET:
            field_dict["spreadBalance"] = spread_balance
        if stops_level is not UNSET:
            field_dict["stopsLevel"] = stops_level
        if symbol is not UNSET:
            field_dict["symbol"] = symbol

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_color(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        def _parse_exe_mode(data: object) -> None | SymbolExecMode | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                exe_mode_type_1 = SymbolExecMode(data)



                return exe_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SymbolExecMode | Unset, data)

        exe_mode = _parse_exe_mode(d.pop("exeMode", UNSET))


        def _parse_smoothing(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        smoothing = _parse_smoothing(d.pop("smoothing", UNSET))


        def _parse_spread(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spread = _parse_spread(d.pop("spread", UNSET))


        def _parse_spread_balance(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spread_balance = _parse_spread_balance(d.pop("spreadBalance", UNSET))


        def _parse_stops_level(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stops_level = _parse_stops_level(d.pop("stopsLevel", UNSET))


        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        mt4_symbol_change_request = cls(
            color=color,
            exe_mode=exe_mode,
            smoothing=smoothing,
            spread=spread,
            spread_balance=spread_balance,
            stops_level=stops_level,
            symbol=symbol,
        )

        return mt4_symbol_change_request

