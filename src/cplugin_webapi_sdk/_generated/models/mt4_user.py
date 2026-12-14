from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4User")



@_attrs_define
class MT4User:
    """ Trading account: identity, contact, financial and flag fields. Credentials and secrets are
    never returned. Account flags come as one bitfield in MT4User.EnableFlags, with the bits
    documented on that property.

        Attributes:
            address (None | str | Unset): Street address
            agent_account (int | Unset): IB / agent account number that referred this client
            balance (float | Unset): Current balance
            city (None | str | Unset): City
            comment (None | str | Unset): Free-form back-office comment
            country (None | str | Unset): Country (free text per broker's enrolment workflow)
            credit (float | Unset): Credit on the account
            email (None | str | Unset): Contact email
            enable_flags (int | Unset): Account flag bitfield (the platform's `EnableFlags`). Documented bits:
                  * 0x01 = account enabled (login allowed)
                  * 0x02 = client may change password
                  * 0x04 = account is read-only (no trading)
                  * 0x08 = OTP enrolment required at login
                Bit positions reflect MT4 build 1455. Verify against the current MT4
                Manager docs if pinning behaviour to a specific bit.
            external_id (None | str | Unset): External customer identifier (e.g. CRM/KYC link). The platform's `Id` field.
            group (None | str | Unset): Group name the account belongs to
            interest_rate (float | Unset): Interest rate (broker-defined, often used for swaps)
            last_date (datetime.datetime | Unset): UTC timestamp of the last MT4 server interaction
            last_ip (int | Unset): Last connection IP as raw int (use platform helpers to format)
            lead_source (None | str | Unset): Lead source / referral channel tag
            leverage (int | Unset): Account leverage (e.g. 100 means 1:100)
            login (int | Unset): Trading account number (login)
            mqid (int | Unset): MetaQuotes ID for mobile push notifications (0 if not linked).
                Typed as `long` in v2 even though current builds store it in
                32 bits — the platform exposes a wider underlying type and a checked
                narrowing cast would crash for accounts whose mqid sits above
                Int32.MaxValue. Future-proofs the contract against MQ widening.
            name (None | str | Unset): Display name of the account holder
            phone (None | str | Unset): Contact phone
            prev_balance (float | Unset): Balance at the previous reporting close
            prev_equity (float | Unset): Equity at the previous reporting close
            prev_month_balance (float | Unset): Balance at the start of the previous calendar month
            prev_month_equity (float | Unset): Equity at the start of the previous calendar month
            registration_date (datetime.datetime | Unset): UTC timestamp when the account was created
            send_reports (int | Unset): 0 = no reports, non-zero = nightly email reports enabled
            state (None | str | Unset): State / region
            status (None | str | Unset): MT4-internal status string (e.g. live/demo state)
            taxes (float | Unset): Tax rate applied to the account
            user_color (int | Unset): UI tint color in terminal client lists
            zip_code (None | str | Unset): Postal / ZIP code
     """

    address: None | str | Unset = UNSET
    agent_account: int | Unset = UNSET
    balance: float | Unset = UNSET
    city: None | str | Unset = UNSET
    comment: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    credit: float | Unset = UNSET
    email: None | str | Unset = UNSET
    enable_flags: int | Unset = UNSET
    external_id: None | str | Unset = UNSET
    group: None | str | Unset = UNSET
    interest_rate: float | Unset = UNSET
    last_date: datetime.datetime | Unset = UNSET
    last_ip: int | Unset = UNSET
    lead_source: None | str | Unset = UNSET
    leverage: int | Unset = UNSET
    login: int | Unset = UNSET
    mqid: int | Unset = UNSET
    name: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    prev_balance: float | Unset = UNSET
    prev_equity: float | Unset = UNSET
    prev_month_balance: float | Unset = UNSET
    prev_month_equity: float | Unset = UNSET
    registration_date: datetime.datetime | Unset = UNSET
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

        balance = self.balance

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

        credit = self.credit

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

        last_date: str | Unset = UNSET
        if not isinstance(self.last_date, Unset):
            last_date = self.last_date.isoformat()

        last_ip = self.last_ip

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

        prev_balance = self.prev_balance

        prev_equity = self.prev_equity

        prev_month_balance = self.prev_month_balance

        prev_month_equity = self.prev_month_equity

        registration_date: str | Unset = UNSET
        if not isinstance(self.registration_date, Unset):
            registration_date = self.registration_date.isoformat()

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
        if balance is not UNSET:
            field_dict["balance"] = balance
        if city is not UNSET:
            field_dict["city"] = city
        if comment is not UNSET:
            field_dict["comment"] = comment
        if country is not UNSET:
            field_dict["country"] = country
        if credit is not UNSET:
            field_dict["credit"] = credit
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
        if last_date is not UNSET:
            field_dict["lastDate"] = last_date
        if last_ip is not UNSET:
            field_dict["lastIP"] = last_ip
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
        if prev_balance is not UNSET:
            field_dict["prevBalance"] = prev_balance
        if prev_equity is not UNSET:
            field_dict["prevEquity"] = prev_equity
        if prev_month_balance is not UNSET:
            field_dict["prevMonthBalance"] = prev_month_balance
        if prev_month_equity is not UNSET:
            field_dict["prevMonthEquity"] = prev_month_equity
        if registration_date is not UNSET:
            field_dict["registrationDate"] = registration_date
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

        balance = d.pop("balance", UNSET)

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


        credit = d.pop("credit", UNSET)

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

        _last_date = d.pop("lastDate", UNSET)
        last_date: datetime.datetime | Unset
        if isinstance(_last_date,  Unset):
            last_date = UNSET
        else:
            last_date = datetime.datetime.fromisoformat(_last_date)




        last_ip = d.pop("lastIP", UNSET)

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


        prev_balance = d.pop("prevBalance", UNSET)

        prev_equity = d.pop("prevEquity", UNSET)

        prev_month_balance = d.pop("prevMonthBalance", UNSET)

        prev_month_equity = d.pop("prevMonthEquity", UNSET)

        _registration_date = d.pop("registrationDate", UNSET)
        registration_date: datetime.datetime | Unset
        if isinstance(_registration_date,  Unset):
            registration_date = UNSET
        else:
            registration_date = datetime.datetime.fromisoformat(_registration_date)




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


        mt4_user = cls(
            address=address,
            agent_account=agent_account,
            balance=balance,
            city=city,
            comment=comment,
            country=country,
            credit=credit,
            email=email,
            enable_flags=enable_flags,
            external_id=external_id,
            group=group,
            interest_rate=interest_rate,
            last_date=last_date,
            last_ip=last_ip,
            lead_source=lead_source,
            leverage=leverage,
            login=login,
            mqid=mqid,
            name=name,
            phone=phone,
            prev_balance=prev_balance,
            prev_equity=prev_equity,
            prev_month_balance=prev_month_balance,
            prev_month_equity=prev_month_equity,
            registration_date=registration_date,
            send_reports=send_reports,
            state=state,
            status=status,
            taxes=taxes,
            user_color=user_color,
            zip_code=zip_code,
        )

        return mt4_user

