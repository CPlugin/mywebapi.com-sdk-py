from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.mt4_live_info_file import MT4LiveInfoFile





T = TypeVar("T", bound="MT4LiveUpdate")



@_attrs_define
class MT4LiveUpdate:
    """ v2 record for a single MT4 LiveUpdate configuration entry: the metadata
    (Company, Path, Version/Build, connection limits and counters, Type, Enable,
    TotalFiles), the full 128-slot MT4LiveUpdate.Files descriptor table and the
    reserved block.

        Attributes:
            build (int | Unset): Service build number
            company (None | str | Unset): Company name advertised by the LiveUpdate service (used as cursor key)
            connections (int | Unset): Currently active client connections (read-only counter)
            enable (int | Unset): Enable flag (0 = disabled, 1 = enabled — raw platform int)
            files (list[MT4LiveInfoFile] | None | Unset): 128 positional file descriptors (unused slots are all-zero rows)
            max_connect (int | Unset): Maximum simultaneous client connections allowed
            path (None | str | Unset): Filesystem path to the LiveUpdate files
            reserved (list[int] | None | Unset): Platform reserved block (16 ints)
            total_files (int | Unset): Total files served
            type_ (int | Unset): LiveUpdate kind/type (raw platform int — LIVE_UPDATE_* constants)
            version (int | Unset): Service version number
     """

    build: int | Unset = UNSET
    company: None | str | Unset = UNSET
    connections: int | Unset = UNSET
    enable: int | Unset = UNSET
    files: list[MT4LiveInfoFile] | None | Unset = UNSET
    max_connect: int | Unset = UNSET
    path: None | str | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    total_files: int | Unset = UNSET
    type_: int | Unset = UNSET
    version: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt4_live_info_file import MT4LiveInfoFile
        build = self.build

        company: None | str | Unset
        if isinstance(self.company, Unset):
            company = UNSET
        else:
            company = self.company

        connections = self.connections

        enable = self.enable

        files: list[dict[str, Any]] | None | Unset
        if isinstance(self.files, Unset):
            files = UNSET
        elif isinstance(self.files, list):
            files = []
            for files_type_0_item_data in self.files:
                files_type_0_item = files_type_0_item_data.to_dict()
                files.append(files_type_0_item)


        else:
            files = self.files

        max_connect = self.max_connect

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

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
        if files is not UNSET:
            field_dict["files"] = files
        if max_connect is not UNSET:
            field_dict["maxConnect"] = max_connect
        if path is not UNSET:
            field_dict["path"] = path
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if total_files is not UNSET:
            field_dict["totalFiles"] = total_files
        if type_ is not UNSET:
            field_dict["type"] = type_
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt4_live_info_file import MT4LiveInfoFile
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

        def _parse_files(data: object) -> list[MT4LiveInfoFile] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                files_type_0 = []
                _files_type_0 = data
                for files_type_0_item_data in (_files_type_0):
                    files_type_0_item = MT4LiveInfoFile.from_dict(files_type_0_item_data)



                    files_type_0.append(files_type_0_item)

                return files_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT4LiveInfoFile] | None | Unset, data)

        files = _parse_files(d.pop("files", UNSET))


        max_connect = d.pop("maxConnect", UNSET)

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))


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


        total_files = d.pop("totalFiles", UNSET)

        type_ = d.pop("type", UNSET)

        version = d.pop("version", UNSET)

        mt4_live_update = cls(
            build=build,
            company=company,
            connections=connections,
            enable=enable,
            files=files,
            max_connect=max_connect,
            path=path,
            reserved=reserved,
            total_files=total_files,
            type_=type_,
            version=version,
        )

        return mt4_live_update

