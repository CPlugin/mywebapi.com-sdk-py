from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5BookItem")



@_attrs_define
class MT5BookItem:
    """ One entry of the Depth of Market, v2 read record.

        Attributes:
            price (float | Unset): Price of the entry.
            reserved (list[int] | None | Unset): Reserved words of the book entry, returned exactly as the trade server
                holds them.
                Always 6 elements; empty when the record was not read from the platform.
            type_ (None | str | Unset): Kind of the request: `Sell`, `Buy`, `SellMarket` or `BuyMarket`.
            volume (int | Unset): Volume in the units the data provider supplies, as the trade server shows it.
            volume_ext (int | Unset): Volume with extended precision — eight decimal places.
     """

    price: float | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    type_: None | str | Unset = UNSET
    volume: int | Unset = UNSET
    volume_ext: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        price = self.price

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        volume = self.volume

        volume_ext = self.volume_ext


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if price is not UNSET:
            field_dict["price"] = price
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if type_ is not UNSET:
            field_dict["type"] = type_
        if volume is not UNSET:
            field_dict["volume"] = volume
        if volume_ext is not UNSET:
            field_dict["volumeExt"] = volume_ext

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        price = d.pop("price", UNSET)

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


        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        volume = d.pop("volume", UNSET)

        volume_ext = d.pop("volumeExt", UNSET)

        mt5_book_item = cls(
            price=price,
            reserved=reserved,
            type_=type_,
            volume=volume,
            volume_ext=volume_ext,
        )

        return mt5_book_item

