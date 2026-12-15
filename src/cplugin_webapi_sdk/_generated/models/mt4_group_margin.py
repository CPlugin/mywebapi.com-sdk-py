from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4GroupMargin")



@_attrs_define
class MT4GroupMargin:
    """ v2 record for one of a group's "special securities" margin overrides. Curated
    from `ConGroupMargin` — the platform's per-symbol swap/margin overrides
    stored as a 128-element array on `ConGroup.SecMargins`. The
    `Reserved` int[7] block is included.

        Attributes:
            margin_divider (float | Unset): Margin divider override (1.0 = use default)
            reserved (list[int] | None | Unset): Platform reserved block (7 ints)
            swap_long (float | Unset): Swap charge for long positions
            swap_short (float | Unset): Swap charge for short positions
            symbol (None | str | Unset): Symbol the override applies to (max 12 chars)
     """

    margin_divider: float | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    swap_long: float | Unset = UNSET
    swap_short: float | Unset = UNSET
    symbol: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        margin_divider = self.margin_divider

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        swap_long = self.swap_long

        swap_short = self.swap_short

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if margin_divider is not UNSET:
            field_dict["marginDivider"] = margin_divider
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if swap_long is not UNSET:
            field_dict["swapLong"] = swap_long
        if swap_short is not UNSET:
            field_dict["swapShort"] = swap_short
        if symbol is not UNSET:
            field_dict["symbol"] = symbol

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        margin_divider = d.pop("marginDivider", UNSET)

        def _parse_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reserved_type_0 = cast(list[int], data)

                return reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        reserved = _parse_reserved(d.pop("reserved", UNSET))


        swap_long = d.pop("swapLong", UNSET)

        swap_short = d.pop("swapShort", UNSET)

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        mt4_group_margin = cls(
            margin_divider=margin_divider,
            reserved=reserved,
            swap_long=swap_long,
            swap_short=swap_short,
            symbol=symbol,
        )

        return mt4_group_margin

