from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5ApiDataEntry")



@_attrs_define
class MT5ApiDataEntry:
    """ One parameter of the platform's per-application ApiData store.

        Attributes:
            app_id (int | Unset): Identifier of the application that owns the parameter (1–4095).
            bits (None | str | Unset): The stored 64 bits as exactly 16 lowercase hexadecimal digits, for example
                `"40934a456d5cfaad"`. The value is a character string rather than a number because
                JSON numbers cannot carry every 64-bit pattern through JavaScript clients unchanged.
            id (int | Unset): Identifier of the parameter inside the application (1–15).
     """

    app_id: int | Unset = UNSET
    bits: None | str | Unset = UNSET
    id: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        bits: None | str | Unset
        if isinstance(self.bits, Unset):
            bits = UNSET
        else:
            bits = self.bits

        id = self.id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if app_id is not UNSET:
            field_dict["appId"] = app_id
        if bits is not UNSET:
            field_dict["bits"] = bits
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("appId", UNSET)

        def _parse_bits(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bits = _parse_bits(d.pop("bits", UNSET))


        id = d.pop("id", UNSET)

        mt5_api_data_entry = cls(
            app_id=app_id,
            bits=bits,
            id=id,
        )

        return mt5_api_data_entry

