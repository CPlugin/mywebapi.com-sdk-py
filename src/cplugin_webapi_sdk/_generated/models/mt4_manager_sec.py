from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4ManagerSec")



@_attrs_define
class MT4ManagerSec:
    """ One entry of a manager account's per-security-group permission table
    (the platform's `ConManagerSec`): the security group index, whether the
    manager may operate on it, the lot range it may trade and the platform's
    unused block.

        Attributes:
            enable (int | Unset): 0 = no access, non-zero = the manager may operate on the group
            internal (int | Unset): Security group index this entry applies to
            maximum_lots (int | Unset): Maximum lot size the manager may use in the group
            minimum_lots (int | Unset): Minimum lot size the manager may use in the group
            unused (list[int] | None | Unset): Platform unused block (16 ints)
     """

    enable: int | Unset = UNSET
    internal: int | Unset = UNSET
    maximum_lots: int | Unset = UNSET
    minimum_lots: int | Unset = UNSET
    unused: list[int] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        enable = self.enable

        internal = self.internal

        maximum_lots = self.maximum_lots

        minimum_lots = self.minimum_lots

        unused: list[int] | None | Unset
        if isinstance(self.unused, Unset):
            unused = UNSET
        elif isinstance(self.unused, list):
            unused = self.unused


        else:
            unused = self.unused


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if enable is not UNSET:
            field_dict["enable"] = enable
        if internal is not UNSET:
            field_dict["internal"] = internal
        if maximum_lots is not UNSET:
            field_dict["maximumLots"] = maximum_lots
        if minimum_lots is not UNSET:
            field_dict["minimumLots"] = minimum_lots
        if unused is not UNSET:
            field_dict["unused"] = unused

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enable = d.pop("enable", UNSET)

        internal = d.pop("internal", UNSET)

        maximum_lots = d.pop("maximumLots", UNSET)

        minimum_lots = d.pop("minimumLots", UNSET)

        def _parse_unused(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unused_type_0 = cast(list[int], data)

                return unused_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        unused = _parse_unused(d.pop("unused", UNSET))


        mt4_manager_sec = cls(
            enable=enable,
            internal=internal,
            maximum_lots=maximum_lots,
            minimum_lots=minimum_lots,
            unused=unused,
        )

        return mt4_manager_sec

