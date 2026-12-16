from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4LiveInfoFile")



@_attrs_define
class MT4LiveInfoFile:
    """ One entry of the LiveUpdate file descriptor table (the platform's
    `LiveInfoFile`): the served file name, its size, the published hash and
    the platform's reserved block. The 128 slots of the table are positional,
    exactly as the trade server keeps them; unused slots are all-zero rows.

        Attributes:
            file (None | str | Unset): File name served to terminals
            hash_ (None | str | Unset): Published file hash
            reserved (list[int] | None | Unset): Platform reserved block (10 ints)
            size (int | Unset): File size in bytes
     """

    file: None | str | Unset = UNSET
    hash_: None | str | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    size: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        hash_: None | str | Unset
        if isinstance(self.hash_, Unset):
            hash_ = UNSET
        else:
            hash_ = self.hash_

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        size = self.size


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if file is not UNSET:
            field_dict["file"] = file
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_file(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file = _parse_file(d.pop("file", UNSET))


        def _parse_hash_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_ = _parse_hash_(d.pop("hash", UNSET))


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


        size = d.pop("size", UNSET)

        mt4_live_info_file = cls(
            file=file,
            hash_=hash_,
            reserved=reserved,
            size=size,
        )

        return mt4_live_info_file

