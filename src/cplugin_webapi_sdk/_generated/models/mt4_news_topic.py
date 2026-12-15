from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.mt_4_body_state import Mt4BodyState
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4NewsTopic")



@_attrs_define
class MT4NewsTopic:
    r""" v2 record describing a single news topic header as held in the platform's
    cached copy: Key (for follow-up NewsBodyGet / NewsBodyRequest), Time, Topic,
    Category, Keywords, Priority, LangId, the read flag, the reserved word, and
    the record's own body text with what the trade server proved about it.

        Attributes:
            body (None | str | Unset): Body text as carried by the record itself. Empty when the record reported
                no body, when a body exists but is not part of the record, or when no text
                was published; read MT4NewsTopic.BodyState to tell those cases apart from
                a genuinely empty body. A record that does not carry the text is fetched
                with `NewsBodyGet(key)`.
            body_state (Mt4BodyState | Unset):
            category (None | str | Unset): News category. Slash-separated path on the platform side (e.g.
                "Markets\Asian Markets News") used by the MT4 client terminal to
                build a tree view. Max 64 chars at the platform layer.
            key (int | Unset): News key — the identifier used by `NewsBodyGet` and
                `NewsBodyRequest` to fetch the body for this topic.
            keywords (None | str | Unset): Comma-separated keyword list (max 256 chars). Used by quote-feed
                brokers as a symbol filter — for example `"!EURUSD, EUR*"`
                selects all EUR pairs except EURUSD.
            lang_id (int | Unset): Windows LCID language id. 0 means unspecified; otherwise the low
                16 bits of a Windows LCID (the language portion).
            priority (int | Unset): News priority: 0 = general, 1 = high.
            readed (bool | Unset): Whether the topic has been read
            reported_body_byte_length (int | None | Unset): Raw body length (`bodylen`) the record declared, as a diagnostic
                value.
                It is kept even when MT4NewsTopic.BodyState is
                Mt4BodyState.Malformed, where MT4NewsTopic.Body holds no text,
                and it is `0` for Mt4BodyState.NotReported. Do not use it
                to infer MT4NewsTopic.BodyState.
            reserved (list[int] | None | Unset): Platform reserved word carried with the topic
            time (datetime.datetime | Unset): Published time of the news topic (UTC).
            topic (None | str | Unset): News headline / subject (max 256 chars at the platform layer).
     """

    body: None | str | Unset = UNSET
    body_state: Mt4BodyState | Unset = UNSET
    category: None | str | Unset = UNSET
    key: int | Unset = UNSET
    keywords: None | str | Unset = UNSET
    lang_id: int | Unset = UNSET
    priority: int | Unset = UNSET
    readed: bool | Unset = UNSET
    reported_body_byte_length: int | None | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    time: datetime.datetime | Unset = UNSET
    topic: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body

        body_state: str | Unset = UNSET
        if not isinstance(self.body_state, Unset):
            body_state = self.body_state.value


        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        key = self.key

        keywords: None | str | Unset
        if isinstance(self.keywords, Unset):
            keywords = UNSET
        else:
            keywords = self.keywords

        lang_id = self.lang_id

        priority = self.priority

        readed = self.readed

        reported_body_byte_length: int | None | Unset
        if isinstance(self.reported_body_byte_length, Unset):
            reported_body_byte_length = UNSET
        else:
            reported_body_byte_length = self.reported_body_byte_length

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()

        topic: None | str | Unset
        if isinstance(self.topic, Unset):
            topic = UNSET
        else:
            topic = self.topic


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if body is not UNSET:
            field_dict["body"] = body
        if body_state is not UNSET:
            field_dict["bodyState"] = body_state
        if category is not UNSET:
            field_dict["category"] = category
        if key is not UNSET:
            field_dict["key"] = key
        if keywords is not UNSET:
            field_dict["keywords"] = keywords
        if lang_id is not UNSET:
            field_dict["langId"] = lang_id
        if priority is not UNSET:
            field_dict["priority"] = priority
        if readed is not UNSET:
            field_dict["readed"] = readed
        if reported_body_byte_length is not UNSET:
            field_dict["reportedBodyByteLength"] = reported_body_byte_length
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if time is not UNSET:
            field_dict["time"] = time
        if topic is not UNSET:
            field_dict["topic"] = topic

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body = _parse_body(d.pop("body", UNSET))


        _body_state = d.pop("bodyState", UNSET)
        body_state: Mt4BodyState | Unset
        if isinstance(_body_state,  Unset):
            body_state = UNSET
        else:
            body_state = Mt4BodyState(_body_state)




        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        key = d.pop("key", UNSET)

        def _parse_keywords(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        keywords = _parse_keywords(d.pop("keywords", UNSET))


        lang_id = d.pop("langId", UNSET)

        priority = d.pop("priority", UNSET)

        readed = d.pop("readed", UNSET)

        def _parse_reported_body_byte_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reported_body_byte_length = _parse_reported_body_byte_length(d.pop("reportedBodyByteLength", UNSET))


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


        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time,  Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)




        def _parse_topic(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        topic = _parse_topic(d.pop("topic", UNSET))


        mt4_news_topic = cls(
            body=body,
            body_state=body_state,
            category=category,
            key=key,
            keywords=keywords,
            lang_id=lang_id,
            priority=priority,
            readed=readed,
            reported_body_byte_length=reported_body_byte_length,
            reserved=reserved,
            time=time,
            topic=topic,
        )

        return mt4_news_topic

