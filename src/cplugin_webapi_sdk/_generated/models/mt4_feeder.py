from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_feed_mode import DataFeedMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4Feeder")



@_attrs_define
class MT4Feeder:
    """ v2 record for a single MT4 quote/news feeder configuration: every member of
    the platform's `ConFeeder`, including the datafeed password and the
    reserved blob.

        Attributes:
            attemps_sleep (int | Unset): Reconnect count before switching to sleep timeout
            data_feed_mode (DataFeedMode | Unset):
            enable (int | Unset): Enable flag (0 = disabled, 1 = enabled — raw platform int)
            file (None | str | Unset): Datafeed loader filename (DLL or script path)
            keywords (None | str | Unset): Keywords for news filtering
            login (None | str | Unset): Datafeed login (upstream credential identifier)
            name (None | str | Unset): Feeder name (used as cursor key — assumed unique)
            news_lang_id (int | Unset): News language id
            password (None | str | Unset): Datafeed password (upstream credential)
            server (None | str | Unset): Upstream feeder server address
            timeout (int | Unset): Maximum freeze time in seconds before considered stalled (default ~120)
            timeout_reconnect (int | Unset): Reconnect delay before "sleep" attempts threshold (default ~5s)
            timeout_sleep (int | Unset): Reconnect delay after "sleep" attempts threshold (default ~60s)
            unused (None | str | Unset): Platform reserved blob (132 characters)
     """

    attemps_sleep: int | Unset = UNSET
    data_feed_mode: DataFeedMode | Unset = UNSET
    enable: int | Unset = UNSET
    file: None | str | Unset = UNSET
    keywords: None | str | Unset = UNSET
    login: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    news_lang_id: int | Unset = UNSET
    password: None | str | Unset = UNSET
    server: None | str | Unset = UNSET
    timeout: int | Unset = UNSET
    timeout_reconnect: int | Unset = UNSET
    timeout_sleep: int | Unset = UNSET
    unused: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        attemps_sleep = self.attemps_sleep

        data_feed_mode: str | Unset = UNSET
        if not isinstance(self.data_feed_mode, Unset):
            data_feed_mode = self.data_feed_mode.value


        enable = self.enable

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        keywords: None | str | Unset
        if isinstance(self.keywords, Unset):
            keywords = UNSET
        else:
            keywords = self.keywords

        login: None | str | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        news_lang_id = self.news_lang_id

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        server: None | str | Unset
        if isinstance(self.server, Unset):
            server = UNSET
        else:
            server = self.server

        timeout = self.timeout

        timeout_reconnect = self.timeout_reconnect

        timeout_sleep = self.timeout_sleep

        unused: None | str | Unset
        if isinstance(self.unused, Unset):
            unused = UNSET
        else:
            unused = self.unused


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if attemps_sleep is not UNSET:
            field_dict["attempsSleep"] = attemps_sleep
        if data_feed_mode is not UNSET:
            field_dict["dataFeedMode"] = data_feed_mode
        if enable is not UNSET:
            field_dict["enable"] = enable
        if file is not UNSET:
            field_dict["file"] = file
        if keywords is not UNSET:
            field_dict["keywords"] = keywords
        if login is not UNSET:
            field_dict["login"] = login
        if name is not UNSET:
            field_dict["name"] = name
        if news_lang_id is not UNSET:
            field_dict["newsLangId"] = news_lang_id
        if password is not UNSET:
            field_dict["password"] = password
        if server is not UNSET:
            field_dict["server"] = server
        if timeout is not UNSET:
            field_dict["timeout"] = timeout
        if timeout_reconnect is not UNSET:
            field_dict["timeoutReconnect"] = timeout_reconnect
        if timeout_sleep is not UNSET:
            field_dict["timeoutSleep"] = timeout_sleep
        if unused is not UNSET:
            field_dict["unused"] = unused

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attemps_sleep = d.pop("attempsSleep", UNSET)

        _data_feed_mode = d.pop("dataFeedMode", UNSET)
        data_feed_mode: DataFeedMode | Unset
        if isinstance(_data_feed_mode,  Unset):
            data_feed_mode = UNSET
        else:
            data_feed_mode = DataFeedMode(_data_feed_mode)




        enable = d.pop("enable", UNSET)

        def _parse_file(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file = _parse_file(d.pop("file", UNSET))


        def _parse_keywords(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        keywords = _parse_keywords(d.pop("keywords", UNSET))


        def _parse_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        login = _parse_login(d.pop("login", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        news_lang_id = d.pop("newsLangId", UNSET)

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("password", UNSET))


        def _parse_server(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        server = _parse_server(d.pop("server", UNSET))


        timeout = d.pop("timeout", UNSET)

        timeout_reconnect = d.pop("timeoutReconnect", UNSET)

        timeout_sleep = d.pop("timeoutSleep", UNSET)

        def _parse_unused(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unused = _parse_unused(d.pop("unused", UNSET))


        mt4_feeder = cls(
            attemps_sleep=attemps_sleep,
            data_feed_mode=data_feed_mode,
            enable=enable,
            file=file,
            keywords=keywords,
            login=login,
            name=name,
            news_lang_id=news_lang_id,
            password=password,
            server=server,
            timeout=timeout,
            timeout_reconnect=timeout_reconnect,
            timeout_sleep=timeout_sleep,
            unused=unused,
        )

        return mt4_feeder

