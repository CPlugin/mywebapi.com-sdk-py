from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.synchronization_mode import SynchronizationMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4Sync")



@_attrs_define
class MT4Sync:
    """ v2 record for a single MT4 chart-history synchronization rule: every member
    of the platform's `ConSync` except the native next-record pointer,
    including the replication password, the unused port slot and the reserved
    block.

        Attributes:
            enable (int | Unset): Enable flag (0 = disabled, 1 = enabled — raw platform int)
            from_ (int | Unset): Sync range start (negative = whole chart)
            login (None | str | Unset): Replication login (upstream credential identifier)
            mode (SynchronizationMode | Unset):
            password (None | str | Unset): Replication password (upstream credential)
            reserved (list[int] | None | Unset): Platform reserved block (13 ints)
            securities (None | str | Unset): Comma-separated list of symbols to synchronize
            server (None | str | Unset): Upstream sync server address (used as cursor key)
            time_correction (int | Unset): Time correction in minutes applied to incoming bars
            to (int | Unset): Sync range end (negative = whole chart)
            unused_port (int | Unset): Platform unused port slot
     """

    enable: int | Unset = UNSET
    from_: int | Unset = UNSET
    login: None | str | Unset = UNSET
    mode: SynchronizationMode | Unset = UNSET
    password: None | str | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    securities: None | str | Unset = UNSET
    server: None | str | Unset = UNSET
    time_correction: int | Unset = UNSET
    to: int | Unset = UNSET
    unused_port: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        enable = self.enable

        from_ = self.from_

        login: None | str | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value


        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        securities: None | str | Unset
        if isinstance(self.securities, Unset):
            securities = UNSET
        else:
            securities = self.securities

        server: None | str | Unset
        if isinstance(self.server, Unset):
            server = UNSET
        else:
            server = self.server

        time_correction = self.time_correction

        to = self.to

        unused_port = self.unused_port


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if enable is not UNSET:
            field_dict["enable"] = enable
        if from_ is not UNSET:
            field_dict["from"] = from_
        if login is not UNSET:
            field_dict["login"] = login
        if mode is not UNSET:
            field_dict["mode"] = mode
        if password is not UNSET:
            field_dict["password"] = password
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if securities is not UNSET:
            field_dict["securities"] = securities
        if server is not UNSET:
            field_dict["server"] = server
        if time_correction is not UNSET:
            field_dict["timeCorrection"] = time_correction
        if to is not UNSET:
            field_dict["to"] = to
        if unused_port is not UNSET:
            field_dict["unusedPort"] = unused_port

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enable = d.pop("enable", UNSET)

        from_ = d.pop("from", UNSET)

        def _parse_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        login = _parse_login(d.pop("login", UNSET))


        _mode = d.pop("mode", UNSET)
        mode: SynchronizationMode | Unset
        if isinstance(_mode,  Unset):
            mode = UNSET
        else:
            mode = SynchronizationMode(_mode)




        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("password", UNSET))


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


        def _parse_securities(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        securities = _parse_securities(d.pop("securities", UNSET))


        def _parse_server(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        server = _parse_server(d.pop("server", UNSET))


        time_correction = d.pop("timeCorrection", UNSET)

        to = d.pop("to", UNSET)

        unused_port = d.pop("unusedPort", UNSET)

        mt4_sync = cls(
            enable=enable,
            from_=from_,
            login=login,
            mode=mode,
            password=password,
            reserved=reserved,
            securities=securities,
            server=server,
            time_correction=time_correction,
            to=to,
            unused_port=unused_port,
        )

        return mt4_sync

