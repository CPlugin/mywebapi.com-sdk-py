from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4LiveUpdate")



@_attrs_define
class MT4LiveUpdate:
    """ v2 record for a single MT4 LiveUpdate configuration entry. Curated
    subset of the platform's ConLiveUpdate — exposes the metadata
    (Company, Path, Version/Build, connection limits and counters,
    Type, Enable, TotalFiles). The platform's `Files` array
    (128-element LiveInfoFile descriptor table) is intentionally
    deferred to a future endpoint to keep this payload tractable; v2
    callers needing per-file detail will get a separate
    `CfgRequestLiveUpdateFiles` in a later slice.

        Attributes:
            build (int | Unset): Service build number
            company (None | str | Unset): Company name advertised by the LiveUpdate service (used as cursor key)
            connections (int | Unset): Currently active client connections (read-only counter)
            enable (int | Unset): Enable flag (0 = disabled, 1 = enabled — raw platform int)
            max_connect (int | Unset): Maximum simultaneous client connections allowed
            path (None | str | Unset): Filesystem path to the LiveUpdate files
            total_files (int | Unset): Total files served
            type_ (int | Unset): LiveUpdate kind/type (raw platform int — LIVE_UPDATE_* constants)
            version (int | Unset): Service version number
     """

    build: int | Unset = UNSET
    company: None | str | Unset = UNSET
    connections: int | Unset = UNSET
    enable: int | Unset = UNSET
    max_connect: int | Unset = UNSET
    path: None | str | Unset = UNSET
    total_files: int | Unset = UNSET
    type_: int | Unset = UNSET
    version: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        build = self.build

        company: None | str | Unset
        if isinstance(self.company, Unset):
            company = UNSET
        else:
            company = self.company

        connections = self.connections

        enable = self.enable

        max_connect = self.max_connect

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        total_files = self.total_files

        type_ = self.type_

        version = self.version


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if build is not UNSET:
            field_dict["build"] = build
        if company is not UNSET:
            field_dict["company"] = company
        if connections is not UNSET:
            field_dict["connections"] = connections
        if enable is not UNSET:
            field_dict["enable"] = enable
        if max_connect is not UNSET:
            field_dict["maxConnect"] = max_connect
        if path is not UNSET:
            field_dict["path"] = path
        if total_files is not UNSET:
            field_dict["totalFiles"] = total_files
        if type_ is not UNSET:
            field_dict["type"] = type_
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build = d.pop("build", UNSET)

        def _parse_company(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company = _parse_company(d.pop("company", UNSET))


        connections = d.pop("connections", UNSET)

        enable = d.pop("enable", UNSET)

        max_connect = d.pop("maxConnect", UNSET)

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))


        total_files = d.pop("totalFiles", UNSET)

        type_ = d.pop("type", UNSET)

        version = d.pop("version", UNSET)

        mt4_live_update = cls(
            build=build,
            company=company,
            connections=connections,
            enable=enable,
            max_connect=max_connect,
            path=path,
            total_files=total_files,
            type_=type_,
            version=version,
        )

        return mt4_live_update

