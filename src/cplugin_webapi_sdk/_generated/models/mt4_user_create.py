from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4UserCreate")



@_attrs_define
class MT4UserCreate:
    """ input — full create shape for `UserRecordNew`.
    Same writable fields as MT4UserUpdate minus the explicit
    `Balance`/`Credit` (those should come through dedicated balance
    operations after the account exists). The platform allocates the next free
    login id when `Login = 0`; clients may also request a specific id by
    setting `Login > 0` (the server rejects collisions).

    Password / OTP / API-data fields are NOT on this record. After successful
    creation, set the initial password via a separate
    `POST UserPasswordSet/{login}` call. The platform accepts the new
    account with empty password bytes; the password endpoint lifts it to
    usable credentials.

        Attributes:
            address (None | str | Unset):
            agent_account (int | Unset):
            city (None | str | Unset):
            comment (None | str | Unset):
            country (None | str | Unset):
            email (None | str | Unset):
            enable_flags (int | Unset):
            external_id (None | str | Unset):
            group (None | str | Unset):
            interest_rate (float | Unset):
            lead_source (None | str | Unset):
            leverage (int | Unset):
            login (int | Unset): Optional preferred login. `0` = let server assign the next free
                id. `> 0` = request this exact id (server rejects collisions
                via platform error code).
            mqid (int | Unset):
            name (None | str | Unset):
            phone (None | str | Unset):
            send_reports (int | Unset):
            state (None | str | Unset):
            status (None | str | Unset):
            taxes (float | Unset):
            user_color (int | Unset):
            zip_code (None | str | Unset):
     """

    address: None | str | Unset = UNSET
    agent_account: int | Unset = UNSET
    city: None | str | Unset = UNSET
    comment: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    enable_flags: int | Unset = UNSET
    external_id: None | str | Unset = UNSET
    group: None | str | Unset = UNSET
    interest_rate: float | Unset = UNSET
    lead_source: None | str | Unset = UNSET
    leverage: int | Unset = UNSET
    login: int | Unset = UNSET
    mqid: int | Unset = UNSET
    name: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    send_reports: int | Unset = UNSET
    state: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    taxes: float | Unset = UNSET
    user_color: int | Unset = UNSET
    zip_code: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        agent_account = self.agent_account

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        enable_flags = self.enable_flags

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        interest_rate = self.interest_rate

        lead_source: None | str | Unset
        if isinstance(self.lead_source, Unset):
            lead_source = UNSET
        else:
            lead_source = self.lead_source

        leverage = self.leverage

        login = self.login

        mqid = self.mqid

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        send_reports = self.send_reports

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        taxes = self.taxes

        user_color = self.user_color

        zip_code: None | str | Unset
        if isinstance(self.zip_code, Unset):
            zip_code = UNSET
        else:
            zip_code = self.zip_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if address is not UNSET:
            field_dict["address"] = address
        if agent_account is not UNSET:
            field_dict["agentAccount"] = agent_account
        if city is not UNSET:
            field_dict["city"] = city
        if comment is not UNSET:
            field_dict["comment"] = comment
        if country is not UNSET:
            field_dict["country"] = country
        if email is not UNSET:
            field_dict["email"] = email
        if enable_flags is not UNSET:
            field_dict["enableFlags"] = enable_flags
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if group is not UNSET:
            field_dict["group"] = group
        if interest_rate is not UNSET:
            field_dict["interestRate"] = interest_rate
        if lead_source is not UNSET:
            field_dict["leadSource"] = lead_source
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if login is not UNSET:
            field_dict["login"] = login
        if mqid is not UNSET:
            field_dict["mqid"] = mqid
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if send_reports is not UNSET:
            field_dict["sendReports"] = send_reports
        if state is not UNSET:
            field_dict["state"] = state
        if status is not UNSET:
            field_dict["status"] = status
        if taxes is not UNSET:
            field_dict["taxes"] = taxes
        if user_color is not UNSET:
            field_dict["userColor"] = user_color
        if zip_code is not UNSET:
            field_dict["zipCode"] = zip_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        agent_account = d.pop("agentAccount", UNSET)

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        enable_flags = d.pop("enableFlags", UNSET)

        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("externalId", UNSET))


        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        interest_rate = d.pop("interestRate", UNSET)

        def _parse_lead_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lead_source = _parse_lead_source(d.pop("leadSource", UNSET))


        leverage = d.pop("leverage", UNSET)

        login = d.pop("login", UNSET)

        mqid = d.pop("mqid", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        send_reports = d.pop("sendReports", UNSET)

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        taxes = d.pop("taxes", UNSET)

        user_color = d.pop("userColor", UNSET)

        def _parse_zip_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zip_code = _parse_zip_code(d.pop("zipCode", UNSET))


        mt4_user_create = cls(
            address=address,
            agent_account=agent_account,
            city=city,
            comment=comment,
            country=country,
            email=email,
            enable_flags=enable_flags,
            external_id=external_id,
            group=group,
            interest_rate=interest_rate,
            lead_source=lead_source,
            leverage=leverage,
            login=login,
            mqid=mqid,
            name=name,
            phone=phone,
            send_reports=send_reports,
            state=state,
            status=status,
            taxes=taxes,
            user_color=user_color,
            zip_code=zip_code,
        )

        return mt4_user_create

