from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5AttachmentInfo")



@_attrs_define
class MT5AttachmentInfo:
    """ Reference to a file attached to a document or a comment: identifier, name and size, without the content.

        Attributes:
            file_name (None | str | Unset): File name.
            file_size (int | Unset): Size of the file in bytes.
            record_id (int | Unset): Attachment identifier. A whole number up to 18446744073709551615. A JavaScript client,
                or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991 (2^53 -
                1): read larger values with a parser that keeps 64-bit integers.
     """

    file_name: None | str | Unset = UNSET
    file_size: int | Unset = UNSET
    record_id: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        file_name: None | str | Unset
        if isinstance(self.file_name, Unset):
            file_name = UNSET
        else:
            file_name = self.file_name

        file_size = self.file_size

        record_id = self.record_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if file_size is not UNSET:
            field_dict["fileSize"] = file_size
        if record_id is not UNSET:
            field_dict["recordID"] = record_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_file_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_name = _parse_file_name(d.pop("fileName", UNSET))


        file_size = d.pop("fileSize", UNSET)

        record_id = d.pop("recordID", UNSET)

        mt5_attachment_info = cls(
            file_name=file_name,
            file_size=file_size,
            record_id=record_id,
        )

        return mt5_attachment_info

