from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.en_manager_limit import EnManagerLimit
from ..models.en_manager_rights import EnManagerRights
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.mt5_manager_access import MT5ManagerAccess
  from ..models.mt5_manager_report import MT5ManagerReport





T = TypeVar("T", bound="MT5ConManager")



@_attrs_define
class MT5ConManager:
    """ The account the service uses to connect to the trade server, v2 read record: the manager's
    own fields together with the lists the platform keeps beside them.

        Attributes:
            access (list[MT5ManagerAccess] | None | Unset): Ranges of IP addresses the manager is allowed to connect from.
            groups (list[str] | None | Unset): Groups of accounts the manager is allowed to process, as the platform keeps
                them
                (full group paths). Empty when the manager processes none.
            limit_logs (EnManagerLimit | None | Unset): Period of the system logs available to the manager.
            limit_reports (EnManagerLimit | None | Unset): Period of the reports available to the manager.
            login (int | None | Unset): Login of the manager. A whole number up to 18446744073709551615. A JavaScript
                client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
                (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            mailbox (None | str | Unset): Name of the manager's mailbox in the internal mail system.
            reports (list[MT5ManagerReport] | None | Unset): Reports the manager is allowed to see, with the permissions and
                the period of each.
            right (list[EnManagerRights] | None | Unset): Rights granted to the manager; a right that is not listed is not
                permitted.
            server (int | None | Unset): Identifier of the trade server the manager belongs to. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
     """

    access: list[MT5ManagerAccess] | None | Unset = UNSET
    groups: list[str] | None | Unset = UNSET
    limit_logs: EnManagerLimit | None | Unset = UNSET
    limit_reports: EnManagerLimit | None | Unset = UNSET
    login: int | None | Unset = UNSET
    mailbox: None | str | Unset = UNSET
    reports: list[MT5ManagerReport] | None | Unset = UNSET
    right: list[EnManagerRights] | None | Unset = UNSET
    server: int | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt5_manager_access import MT5ManagerAccess
        from ..models.mt5_manager_report import MT5ManagerReport
        access: list[dict[str, Any]] | None | Unset
        if isinstance(self.access, Unset):
            access = UNSET
        elif isinstance(self.access, list):
            access = []
            for access_type_0_item_data in self.access:
                access_type_0_item = access_type_0_item_data.to_dict()
                access.append(access_type_0_item)


        else:
            access = self.access

        groups: list[str] | None | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        elif isinstance(self.groups, list):
            groups = self.groups


        else:
            groups = self.groups

        limit_logs: None | str | Unset
        if isinstance(self.limit_logs, Unset):
            limit_logs = UNSET
        elif isinstance(self.limit_logs, EnManagerLimit):
            limit_logs = self.limit_logs.value
        else:
            limit_logs = self.limit_logs

        limit_reports: None | str | Unset
        if isinstance(self.limit_reports, Unset):
            limit_reports = UNSET
        elif isinstance(self.limit_reports, EnManagerLimit):
            limit_reports = self.limit_reports.value
        else:
            limit_reports = self.limit_reports

        login: int | None | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        mailbox: None | str | Unset
        if isinstance(self.mailbox, Unset):
            mailbox = UNSET
        else:
            mailbox = self.mailbox

        reports: list[dict[str, Any]] | None | Unset
        if isinstance(self.reports, Unset):
            reports = UNSET
        elif isinstance(self.reports, list):
            reports = []
            for reports_type_0_item_data in self.reports:
                reports_type_0_item = reports_type_0_item_data.to_dict()
                reports.append(reports_type_0_item)


        else:
            reports = self.reports

        right: list[str] | None | Unset
        if isinstance(self.right, Unset):
            right = UNSET
        elif isinstance(self.right, list):
            right = []
            for right_type_0_item_data in self.right:
                right_type_0_item = right_type_0_item_data.value
                right.append(right_type_0_item)


        else:
            right = self.right

        server: int | None | Unset
        if isinstance(self.server, Unset):
            server = UNSET
        else:
            server = self.server


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if access is not UNSET:
            field_dict["access"] = access
        if groups is not UNSET:
            field_dict["groups"] = groups
        if limit_logs is not UNSET:
            field_dict["limitLogs"] = limit_logs
        if limit_reports is not UNSET:
            field_dict["limitReports"] = limit_reports
        if login is not UNSET:
            field_dict["login"] = login
        if mailbox is not UNSET:
            field_dict["mailbox"] = mailbox
        if reports is not UNSET:
            field_dict["reports"] = reports
        if right is not UNSET:
            field_dict["right"] = right
        if server is not UNSET:
            field_dict["server"] = server

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt5_manager_access import MT5ManagerAccess
        from ..models.mt5_manager_report import MT5ManagerReport
        d = dict(src_dict)
        def _parse_access(data: object) -> list[MT5ManagerAccess] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                access_type_0 = []
                _access_type_0 = data
                for access_type_0_item_data in (_access_type_0):
                    access_type_0_item = MT5ManagerAccess.from_dict(access_type_0_item_data)



                    access_type_0.append(access_type_0_item)

                return access_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT5ManagerAccess] | None | Unset, data)

        access = _parse_access(d.pop("access", UNSET))


        def _parse_groups(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = cast(list[str], data)

                return groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        groups = _parse_groups(d.pop("groups", UNSET))


        def _parse_limit_logs(data: object) -> EnManagerLimit | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_logs_type_1 = EnManagerLimit(data)



                return limit_logs_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnManagerLimit | None | Unset, data)

        limit_logs = _parse_limit_logs(d.pop("limitLogs", UNSET))


        def _parse_limit_reports(data: object) -> EnManagerLimit | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reports_type_1 = EnManagerLimit(data)



                return limit_reports_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnManagerLimit | None | Unset, data)

        limit_reports = _parse_limit_reports(d.pop("limitReports", UNSET))


        def _parse_login(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        login = _parse_login(d.pop("login", UNSET))


        def _parse_mailbox(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mailbox = _parse_mailbox(d.pop("mailbox", UNSET))


        def _parse_reports(data: object) -> list[MT5ManagerReport] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reports_type_0 = []
                _reports_type_0 = data
                for reports_type_0_item_data in (_reports_type_0):
                    reports_type_0_item = MT5ManagerReport.from_dict(reports_type_0_item_data)



                    reports_type_0.append(reports_type_0_item)

                return reports_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT5ManagerReport] | None | Unset, data)

        reports = _parse_reports(d.pop("reports", UNSET))


        def _parse_right(data: object) -> list[EnManagerRights] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                right_type_0 = []
                _right_type_0 = data
                for right_type_0_item_data in (_right_type_0):
                    right_type_0_item = EnManagerRights(right_type_0_item_data)



                    right_type_0.append(right_type_0_item)

                return right_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EnManagerRights] | None | Unset, data)

        right = _parse_right(d.pop("right", UNSET))


        def _parse_server(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        server = _parse_server(d.pop("server", UNSET))


        mt5_con_manager = cls(
            access=access,
            groups=groups,
            limit_logs=limit_logs,
            limit_reports=limit_reports,
            login=login,
            mailbox=mailbox,
            reports=reports,
            right=right,
            server=server,
        )

        return mt5_con_manager

