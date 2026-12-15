from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.mt4_manager_sec import MT4ManagerSec





T = TypeVar("T", bound="MT4ManagerRights")



@_attrs_define
class MT4ManagerRights:
    """ v2 record for an MT4 manager-account configuration entry: the full platform
    `ConManager` struct — identity, mailbox, the 19 boolean permission
    rights, the 32-entry per-security-group permission table, the account
    expiry time, IP-filter fields, InfoDepth and the reserved blocks.
    IPFrom/IPTo are widened from uint to long so the JSON-serialized value
    fits inside JS Number safely (no precision loss).

        Attributes:
            admin (bool | Unset):
            broker (bool | Unset):
            email (bool | Unset):
            exp_time (int | Unset): Manager account expiry time (Unix seconds; 0 = no expiry)
            groups (None | str | Unset): Comma-separated list of managed group names (wildcard '*' allowed)
            info_depth (int | Unset): Maximum reportable history depth, in days
            ip_filter (int | Unset): IP filtering mode (0 = disabled; non-zero = enabled — raw MT4 platform value, semantics
                preserved)
            ip_from (int | Unset): IP range start (uint widened to long for safe JSON numeric serialization)
            ip_to (int | Unset): IP range end (uint widened to long for safe JSON numeric serialization)
            login (int | Unset): Manager account login (read-only)
            logs (bool | Unset):
            mail_box (None | str | Unset): Internal mailbox name used for manager mail
            manager (bool | Unset):
            market (bool | Unset):
            market_watch (bool | Unset):
            money (bool | Unset):
            name (None | str | Unset): Display name of the manager (read-only on the platform side)
            news (bool | Unset):
            notifications (bool | Unset):
            online (bool | Unset):
            plugins (bool | Unset):
            reports (bool | Unset):
            reserved (list[int] | None | Unset): Platform reserved block (22 ints)
            risk_man (bool | Unset):
            sec_groups (list[MT4ManagerSec] | None | Unset): 32 per-security-group permission entries
            see_trades (bool | Unset):
            server_reports (bool | Unset):
            tech_support (bool | Unset):
            trades (bool | Unset):
            unused (list[int] | None | Unset): Platform unused block (9 ints)
            user_details (bool | Unset):
     """

    admin: bool | Unset = UNSET
    broker: bool | Unset = UNSET
    email: bool | Unset = UNSET
    exp_time: int | Unset = UNSET
    groups: None | str | Unset = UNSET
    info_depth: int | Unset = UNSET
    ip_filter: int | Unset = UNSET
    ip_from: int | Unset = UNSET
    ip_to: int | Unset = UNSET
    login: int | Unset = UNSET
    logs: bool | Unset = UNSET
    mail_box: None | str | Unset = UNSET
    manager: bool | Unset = UNSET
    market: bool | Unset = UNSET
    market_watch: bool | Unset = UNSET
    money: bool | Unset = UNSET
    name: None | str | Unset = UNSET
    news: bool | Unset = UNSET
    notifications: bool | Unset = UNSET
    online: bool | Unset = UNSET
    plugins: bool | Unset = UNSET
    reports: bool | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    risk_man: bool | Unset = UNSET
    sec_groups: list[MT4ManagerSec] | None | Unset = UNSET
    see_trades: bool | Unset = UNSET
    server_reports: bool | Unset = UNSET
    tech_support: bool | Unset = UNSET
    trades: bool | Unset = UNSET
    unused: list[int] | None | Unset = UNSET
    user_details: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt4_manager_sec import MT4ManagerSec
        admin = self.admin

        broker = self.broker

        email = self.email

        exp_time = self.exp_time

        groups: None | str | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        else:
            groups = self.groups

        info_depth = self.info_depth

        ip_filter = self.ip_filter

        ip_from = self.ip_from

        ip_to = self.ip_to

        login = self.login

        logs = self.logs

        mail_box: None | str | Unset
        if isinstance(self.mail_box, Unset):
            mail_box = UNSET
        else:
            mail_box = self.mail_box

        manager = self.manager

        market = self.market

        market_watch = self.market_watch

        money = self.money

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        news = self.news

        notifications = self.notifications

        online = self.online

        plugins = self.plugins

        reports = self.reports

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        risk_man = self.risk_man

        sec_groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.sec_groups, Unset):
            sec_groups = UNSET
        elif isinstance(self.sec_groups, list):
            sec_groups = []
            for sec_groups_type_0_item_data in self.sec_groups:
                sec_groups_type_0_item = sec_groups_type_0_item_data.to_dict()
                sec_groups.append(sec_groups_type_0_item)


        else:
            sec_groups = self.sec_groups

        see_trades = self.see_trades

        server_reports = self.server_reports

        tech_support = self.tech_support

        trades = self.trades

        unused: list[int] | None | Unset
        if isinstance(self.unused, Unset):
            unused = UNSET
        elif isinstance(self.unused, list):
            unused = self.unused


        else:
            unused = self.unused

        user_details = self.user_details


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if admin is not UNSET:
            field_dict["admin"] = admin
        if broker is not UNSET:
            field_dict["broker"] = broker
        if email is not UNSET:
            field_dict["email"] = email
        if exp_time is not UNSET:
            field_dict["expTime"] = exp_time
        if groups is not UNSET:
            field_dict["groups"] = groups
        if info_depth is not UNSET:
            field_dict["infoDepth"] = info_depth
        if ip_filter is not UNSET:
            field_dict["ipFilter"] = ip_filter
        if ip_from is not UNSET:
            field_dict["ipFrom"] = ip_from
        if ip_to is not UNSET:
            field_dict["ipTo"] = ip_to
        if login is not UNSET:
            field_dict["login"] = login
        if logs is not UNSET:
            field_dict["logs"] = logs
        if mail_box is not UNSET:
            field_dict["mailBox"] = mail_box
        if manager is not UNSET:
            field_dict["manager"] = manager
        if market is not UNSET:
            field_dict["market"] = market
        if market_watch is not UNSET:
            field_dict["marketWatch"] = market_watch
        if money is not UNSET:
            field_dict["money"] = money
        if name is not UNSET:
            field_dict["name"] = name
        if news is not UNSET:
            field_dict["news"] = news
        if notifications is not UNSET:
            field_dict["notifications"] = notifications
        if online is not UNSET:
            field_dict["online"] = online
        if plugins is not UNSET:
            field_dict["plugins"] = plugins
        if reports is not UNSET:
            field_dict["reports"] = reports
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if risk_man is not UNSET:
            field_dict["riskMan"] = risk_man
        if sec_groups is not UNSET:
            field_dict["secGroups"] = sec_groups
        if see_trades is not UNSET:
            field_dict["seeTrades"] = see_trades
        if server_reports is not UNSET:
            field_dict["serverReports"] = server_reports
        if tech_support is not UNSET:
            field_dict["techSupport"] = tech_support
        if trades is not UNSET:
            field_dict["trades"] = trades
        if unused is not UNSET:
            field_dict["unused"] = unused
        if user_details is not UNSET:
            field_dict["userDetails"] = user_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt4_manager_sec import MT4ManagerSec
        d = dict(src_dict)
        admin = d.pop("admin", UNSET)

        broker = d.pop("broker", UNSET)

        email = d.pop("email", UNSET)

        exp_time = d.pop("expTime", UNSET)

        def _parse_groups(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        groups = _parse_groups(d.pop("groups", UNSET))


        info_depth = d.pop("infoDepth", UNSET)

        ip_filter = d.pop("ipFilter", UNSET)

        ip_from = d.pop("ipFrom", UNSET)

        ip_to = d.pop("ipTo", UNSET)

        login = d.pop("login", UNSET)

        logs = d.pop("logs", UNSET)

        def _parse_mail_box(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mail_box = _parse_mail_box(d.pop("mailBox", UNSET))


        manager = d.pop("manager", UNSET)

        market = d.pop("market", UNSET)

        market_watch = d.pop("marketWatch", UNSET)

        money = d.pop("money", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        news = d.pop("news", UNSET)

        notifications = d.pop("notifications", UNSET)

        online = d.pop("online", UNSET)

        plugins = d.pop("plugins", UNSET)

        reports = d.pop("reports", UNSET)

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


        risk_man = d.pop("riskMan", UNSET)

        def _parse_sec_groups(data: object) -> list[MT4ManagerSec] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sec_groups_type_0 = []
                _sec_groups_type_0 = data
                for sec_groups_type_0_item_data in (_sec_groups_type_0):
                    sec_groups_type_0_item = MT4ManagerSec.from_dict(sec_groups_type_0_item_data)



                    sec_groups_type_0.append(sec_groups_type_0_item)

                return sec_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT4ManagerSec] | None | Unset, data)

        sec_groups = _parse_sec_groups(d.pop("secGroups", UNSET))


        see_trades = d.pop("seeTrades", UNSET)

        server_reports = d.pop("serverReports", UNSET)

        tech_support = d.pop("techSupport", UNSET)

        trades = d.pop("trades", UNSET)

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


        user_details = d.pop("userDetails", UNSET)

        mt4_manager_rights = cls(
            admin=admin,
            broker=broker,
            email=email,
            exp_time=exp_time,
            groups=groups,
            info_depth=info_depth,
            ip_filter=ip_filter,
            ip_from=ip_from,
            ip_to=ip_to,
            login=login,
            logs=logs,
            mail_box=mail_box,
            manager=manager,
            market=market,
            market_watch=market_watch,
            money=money,
            name=name,
            news=news,
            notifications=notifications,
            online=online,
            plugins=plugins,
            reports=reports,
            reserved=reserved,
            risk_man=risk_man,
            sec_groups=sec_groups,
            see_trades=see_trades,
            server_reports=server_reports,
            tech_support=tech_support,
            trades=trades,
            unused=unused,
            user_details=user_details,
        )

        return mt4_manager_rights

