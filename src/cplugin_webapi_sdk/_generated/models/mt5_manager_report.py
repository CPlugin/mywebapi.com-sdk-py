from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5ManagerReport")



@_attrs_define
class MT5ManagerReport:
    """ Report a manager is allowed to see, as the platform keeps it.

        Attributes:
            limit_days (int | Unset): Period of the report the manager may see, in days; zero means the whole period.
            permissions (int | Unset): Permissions the manager holds on the report, as the platform's bit mask. A whole
                number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            report (None | str | Unset): Name of the report.
     """

    limit_days: int | Unset = UNSET
    permissions: int | Unset = UNSET
    report: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        limit_days = self.limit_days

        permissions = self.permissions

        report: None | str | Unset
        if isinstance(self.report, Unset):
            report = UNSET
        else:
            report = self.report


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if limit_days is not UNSET:
            field_dict["limitDays"] = limit_days
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if report is not UNSET:
            field_dict["report"] = report

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit_days = d.pop("limitDays", UNSET)

        permissions = d.pop("permissions", UNSET)

        def _parse_report(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        report = _parse_report(d.pop("report", UNSET))


        mt5_manager_report = cls(
            limit_days=limit_days,
            permissions=permissions,
            report=report,
        )

        return mt5_manager_report

