from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4DataServer")



@_attrs_define
class MT4DataServer:
    """ v2 record for a single MT4 access-server (DataServer) configuration entry:
    every stored member of the platform's `ConDataServer`, including both
    reserved blocks. Loading and IpInternal are widened from uint to long for
    JSON-safe numeric serialization.

        Attributes:
            description (None | str | Unset): Free-form server description
            ip (int | Unset): Server IP (raw platform int — sign-preserved; high-bit IPs may serialize as negative)
            ip_internal (int | Unset): Internal IP address (widened uint → long)
            is_proxy (int | Unset): Whether the server can act as a proxy (0/1; raw platform int preserved)
            is_witness (int | Unset): Failover-witness flag (0 / 1)
            loading (int | Unset): Reported server load (UINT_MAX = no information reported)
            priority (int | Unset): Connection priority: 0-7 base, 255 = idle
            reserved1 (None | str | Unset): Platform reserved block (3 bytes)
            reserved2 (int | Unset): Platform reserved value
            server (None | str | Unset): Server address as "host:port" or "host"
     """

    description: None | str | Unset = UNSET
    ip: int | Unset = UNSET
    ip_internal: int | Unset = UNSET
    is_proxy: int | Unset = UNSET
    is_witness: int | Unset = UNSET
    loading: int | Unset = UNSET
    priority: int | Unset = UNSET
    reserved1: None | str | Unset = UNSET
    reserved2: int | Unset = UNSET
    server: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        ip = self.ip

        ip_internal = self.ip_internal

        is_proxy = self.is_proxy

        is_witness = self.is_witness

        loading = self.loading

        priority = self.priority

        reserved1: None | str | Unset
        if isinstance(self.reserved1, Unset):
            reserved1 = UNSET
        else:
            reserved1 = self.reserved1

        reserved2 = self.reserved2

        server: None | str | Unset
        if isinstance(self.server, Unset):
            server = UNSET
        else:
            server = self.server


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if description is not UNSET:
            field_dict["description"] = description
        if ip is not UNSET:
            field_dict["ip"] = ip
        if ip_internal is not UNSET:
            field_dict["ipInternal"] = ip_internal
        if is_proxy is not UNSET:
            field_dict["isProxy"] = is_proxy
        if is_witness is not UNSET:
            field_dict["isWitness"] = is_witness
        if loading is not UNSET:
            field_dict["loading"] = loading
        if priority is not UNSET:
            field_dict["priority"] = priority
        if reserved1 is not UNSET:
            field_dict["reserved1"] = reserved1
        if reserved2 is not UNSET:
            field_dict["reserved2"] = reserved2
        if server is not UNSET:
            field_dict["server"] = server

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        ip = d.pop("ip", UNSET)

        ip_internal = d.pop("ipInternal", UNSET)

        is_proxy = d.pop("isProxy", UNSET)

        is_witness = d.pop("isWitness", UNSET)

        loading = d.pop("loading", UNSET)

        priority = d.pop("priority", UNSET)

        def _parse_reserved1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reserved1 = _parse_reserved1(d.pop("reserved1", UNSET))


        reserved2 = d.pop("reserved2", UNSET)

        def _parse_server(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        server = _parse_server(d.pop("server", UNSET))


        mt4_data_server = cls(
            description=description,
            ip=ip,
            ip_internal=ip_internal,
            is_proxy=is_proxy,
            is_witness=is_witness,
            loading=loading,
            priority=priority,
            reserved1=reserved1,
            reserved2=reserved2,
            server=server,
        )

        return mt4_data_server

