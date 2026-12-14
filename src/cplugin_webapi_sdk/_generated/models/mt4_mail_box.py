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






T = TypeVar("T", bound="MT4MailBox")



@_attrs_define
class MT4MailBox:
    """ v2 record for a single mailbox entry returned by `GET MailsRequest`
    (sidecar-only). Curated subset of the platform's `MailBox` —
    keeps the consumer-facing fields, drops the internal
    `ReceiversCount` bookkeeping.

        Attributes:
            body (None | str | Unset): Body text. Empty when the record reported no body, when a body exists but
                is not part of the record, or when no text was published; read
                MT4MailBox.BodyState to tell those cases apart from a real empty body.
            body_state (Mt4BodyState | Unset):
            reported_body_byte_length (int | None | Unset): Raw body length (`bodylen`) the record declared, as a diagnostic
                value;
                `null` when no native record supplied one (a mailbox record built in
                managed code). It is kept even when MT4MailBox.BodyState is
                Mt4BodyState.Malformed, where MT4MailBox.Body holds no text,
                and it is `0` for Mt4BodyState.NotReported. Do not use it
                to infer MT4MailBox.BodyState.
            sender_login (int | Unset): Sender login (0 when sent by anonymous source)
            sender_name (None | str | Unset): Sender display name
            subject (None | str | Unset): Subject line
            time (datetime.datetime | Unset): Receive time (UTC)
     """

    body: None | str | Unset = UNSET
    body_state: Mt4BodyState | Unset = UNSET
    reported_body_byte_length: int | None | Unset = UNSET
    sender_login: int | Unset = UNSET
    sender_name: None | str | Unset = UNSET
    subject: None | str | Unset = UNSET
    time: datetime.datetime | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body

        body_state: str | Unset = UNSET
        if not isinstance(self.body_state, Unset):
            body_state = self.body_state.value


        reported_body_byte_length: int | None | Unset
        if isinstance(self.reported_body_byte_length, Unset):
            reported_body_byte_length = UNSET
        else:
            reported_body_byte_length = self.reported_body_byte_length

        sender_login = self.sender_login

        sender_name: None | str | Unset
        if isinstance(self.sender_name, Unset):
            sender_name = UNSET
        else:
            sender_name = self.sender_name

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if body is not UNSET:
            field_dict["body"] = body
        if body_state is not UNSET:
            field_dict["bodyState"] = body_state
        if reported_body_byte_length is not UNSET:
            field_dict["reportedBodyByteLength"] = reported_body_byte_length
        if sender_login is not UNSET:
            field_dict["senderLogin"] = sender_login
        if sender_name is not UNSET:
            field_dict["senderName"] = sender_name
        if subject is not UNSET:
            field_dict["subject"] = subject
        if time is not UNSET:
            field_dict["time"] = time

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




        def _parse_reported_body_byte_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reported_body_byte_length = _parse_reported_body_byte_length(d.pop("reportedBodyByteLength", UNSET))


        sender_login = d.pop("senderLogin", UNSET)

        def _parse_sender_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_name = _parse_sender_name(d.pop("senderName", UNSET))


        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))


        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time,  Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)




        mt4_mail_box = cls(
            body=body,
            body_state=body_state,
            reported_body_byte_length=reported_body_byte_length,
            sender_login=sender_login,
            sender_name=sender_name,
            subject=subject,
            time=time,
        )

        return mt4_mail_box

