from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4ServerFeed")



@_attrs_define
class MT4ServerFeed:
    """ v2 record for a single MT4 server datafeed description, projected from the
    SDK's `ServerFeed` (`char file[256]` plus the embedded
    `FeedDescription`), including the datafeed user password and the
    reserved block. This is a different source than MT4Feeder,
    which is a `ConFeeder` configuration projection and does not carry the
    DLL description block.

        Attributes:
            copyright_ (None | str | Unset): Feed copyright notice
            description (None | str | Unset): Feed description text
            email (None | str | Unset): Feed support email
            file (None | str | Unset): Datafeed DLL filename
            modes (int | Unset): Raw feed modes value (0..3). Kept as the platform int on purpose:
                `DataFeedMode` has no member for 3 = quotes-or-news.
            module (None | str | Unset): Datafeed module name (the name used in the license)
            name (None | str | Unset): Feed name
            reserved (list[int] | None | Unset): Platform reserved block (54 ints)
            server (None | str | Unset): Feed server address
            username (None | str | Unset): Default feeder user name (not a credential)
            userpass (None | str | Unset): Datafeed user password reported by the DLL
            version (int | Unset): Feed protocol version
            web (None | str | Unset): Feed website URL
     """

    copyright_: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    file: None | str | Unset = UNSET
    modes: int | Unset = UNSET
    module: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    server: None | str | Unset = UNSET
    username: None | str | Unset = UNSET
    userpass: None | str | Unset = UNSET
    version: int | Unset = UNSET
    web: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        copyright_: None | str | Unset
        if isinstance(self.copyright_, Unset):
            copyright_ = UNSET
        else:
            copyright_ = self.copyright_

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        modes = self.modes

        module: None | str | Unset
        if isinstance(self.module, Unset):
            module = UNSET
        else:
            module = self.module

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        server: None | str | Unset
        if isinstance(self.server, Unset):
            server = UNSET
        else:
            server = self.server

        username: None | str | Unset
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        userpass: None | str | Unset
        if isinstance(self.userpass, Unset):
            userpass = UNSET
        else:
            userpass = self.userpass

        version = self.version

        web: None | str | Unset
        if isinstance(self.web, Unset):
            web = UNSET
        else:
            web = self.web


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if copyright_ is not UNSET:
            field_dict["copyright"] = copyright_
        if description is not UNSET:
            field_dict["description"] = description
        if email is not UNSET:
            field_dict["email"] = email
        if file is not UNSET:
            field_dict["file"] = file
        if modes is not UNSET:
            field_dict["modes"] = modes
        if module is not UNSET:
            field_dict["module"] = module
        if name is not UNSET:
            field_dict["name"] = name
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if server is not UNSET:
            field_dict["server"] = server
        if username is not UNSET:
            field_dict["username"] = username
        if userpass is not UNSET:
            field_dict["userpass"] = userpass
        if version is not UNSET:
            field_dict["version"] = version
        if web is not UNSET:
            field_dict["web"] = web

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_copyright_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        copyright_ = _parse_copyright_(d.pop("copyright", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_file(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file = _parse_file(d.pop("file", UNSET))


        modes = d.pop("modes", UNSET)

        def _parse_module(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        module = _parse_module(d.pop("module", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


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


        def _parse_server(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        server = _parse_server(d.pop("server", UNSET))


        def _parse_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        username = _parse_username(d.pop("username", UNSET))


        def _parse_userpass(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        userpass = _parse_userpass(d.pop("userpass", UNSET))


        version = d.pop("version", UNSET)

        def _parse_web(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        web = _parse_web(d.pop("web", UNSET))


        mt4_server_feed = cls(
            copyright_=copyright_,
            description=description,
            email=email,
            file=file,
            modes=modes,
            module=module,
            name=name,
            reserved=reserved,
            server=server,
            username=username,
            userpass=userpass,
            version=version,
            web=web,
        )

        return mt4_server_feed

