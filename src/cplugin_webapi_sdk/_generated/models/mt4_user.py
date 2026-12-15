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
    """ Trading account: the complete record the trade platform holds for the login — identity,
    contact, financial, credential, access and bookkeeping fields. Every field of the platform's
    account record is returned as the platform stores it; none is withheld or derived.

        Attributes:
            address (None | str | Unset): Street address
            agent_account (int | Unset): IB / agent account number that referred this client
            api_data (None | str | Unset): The platform's API data block for this account: a fixed 16 bytes, returned as
                stored.
                Sent as a Base64 string.
            balance (float | Unset): Current balance
            city (None | str | Unset): City
            comment (None | str | Unset): Free-form back-office comment
            country (None | str | Unset): Country (free text per broker's enrolment workflow)
            credit (float | Unset): Credit on the account
            email (None | str | Unset): Contact email
            enable (int | Unset): Raw "account enabled" switch: zero = disabled, non-zero = enabled. An independent
                trade-platform value — never derivable from MT4User.EnableFlags.
            enable_change_password (int | Unset): Raw "client may change the password" switch: zero = not allowed, non-zero
                = allowed.
                An independent trade-platform value — never derivable from MT4User.EnableFlags.
            enable_flags (int | Unset): The platform's additional access-flags bitfield, returned as the trade platform
                stores it.
                Its bit positions are a trade-platform build detail and are not interpreted here; the
                account's per-purpose access switches are the separate MT4User.Enable,
                MT4User.EnableReadOnly, MT4User.EnableChangePassword and
                MT4User.EnableOTP fields, which are independent values — not bits of this one.
            enable_otp (int | Unset): Raw "one-time password allowed" switch: zero = not allowed, non-zero = allowed.
                An independent trade-platform value — never derivable from MT4User.EnableFlags.
            enable_read_only (int | Unset): Raw read-only switch: zero = normal trading account, non-zero = read-only.
                An independent trade-platform value — never derivable from MT4User.EnableFlags.
            enable_reserved (list[int] | None | Unset): Reserved by the trade platform for future use — one integer,
                returned as stored
                (not an access switch, despite the name).
            external_id (None | str | Unset): External customer identifier (e.g. CRM/KYC link). The platform's `Id` field.
            group (None | str | Unset): Group name the account belongs to
            interest_rate (float | Unset): Interest rate (broker-defined, often used for swaps)
            last_date (datetime.datetime | Unset): Timestamp of the last trade-server interaction, in the same server clock
                and with the
                same no-time-zone caveat as MT4User.RegistrationDate.
            last_ip (int | Unset): Last connection address as the raw packed 32-bit value; the caller formats it
            lead_source (None | str | Unset): Lead source / referral channel tag
            leverage (int | Unset): Account leverage (e.g. 100 means 1:100)
            login (int | Unset): Trading account number (login)
            mqid (int | Unset): MetaQuotes ID for mobile push notifications (0 if not linked).
                The trade platform stores it as an unsigned 32-bit value, so v2 publishes it as
                `long`: the full 0..4294967295 range is representable without a narrowing cast.
            name (None | str | Unset): Display name of the account holder
            otp_secret (None | str | Unset): One-time-password secret: the platform's fixed 32-byte OTP key.
                Sent as a Base64 string.
            password (None | str | Unset): Trading password, exactly the bytes the trade platform stores for the login (the
                platform
                keeps a fixed 16-byte value; a password that was never set is 16 zero bytes, not an absent
                property). Sent as a Base64 string.
            password_investor (None | str | Unset): Investor (read-only) password: the same fixed 16 bytes as
                MT4User.Password.
                Sent as a Base64 string.
            password_phone (None | str | Unset): The account's telephone password, as text in the code page of the trade
                platform's
                connection. Returned as stored.
            phone (None | str | Unset): Contact phone
            prev_balance (float | Unset): Balance at the previous reporting close
            prev_equity (float | Unset): Equity at the previous reporting close
            prev_month_balance (float | Unset): Balance at the start of the previous calendar month
            prev_month_equity (float | Unset): Equity at the start of the previous calendar month
            registration_date (datetime.datetime | Unset): Creation timestamp in the trade platform's server clock. It
                carries no time zone and the
                value's `DateTimeKind` is not meaningful.
            reserved2 (None | str | Unset): Reserved by the trade platform for future use — its two 64-bit values as sixteen
                raw bytes
                (Base64 on the wire), returned exactly as the platform stores them.
                The bits are not numbers: the block may hold a signaling NaN payload, a negative zero or any
                other pattern, and a floating-point load is allowed to quiet a signaling NaN. It therefore
                travels as bytes and is never converted to or from a System.Double.
            secure_reserved (None | str | Unset): Reserved by the trade platform for future use — fixed-width text in the
                code page of the
                connection, returned as stored.
            send_reports (int | Unset): 0 = no reports, non-zero = nightly email reports enabled
            state (None | str | Unset): State / region
            status (None | str | Unset): MT4-internal status string (e.g. live/demo state)
            taxes (float | Unset): Tax rate applied to the account
            time_stamp (datetime.datetime | Unset): Record timestamp in the trade platform's server clock. It carries no
                time zone and the
                value's `DateTimeKind` is not meaningful; fractions of a second are rounded to the
                nearest second. Distinct from MT4User.RegistrationDate and MT4User.LastDate.
            unused (None | str | Unset): Reserved by the trade platform for future use — a fixed 40 bytes, returned as
                stored.
                Sent as a Base64 string.
            user_color (int | Unset): UI tint color in terminal client lists
            zip_code (None | str | Unset): Postal / ZIP code
     """

    address: None | str | Unset = UNSET
    agent_account: int | Unset = UNSET
    api_data: None | str | Unset = UNSET
    balance: float | Unset = UNSET
    city: None | str | Unset = UNSET
    comment: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    credit: float | Unset = UNSET
    email: None | str | Unset = UNSET
    enable: int | Unset = UNSET
    enable_change_password: int | Unset = UNSET
    enable_flags: int | Unset = UNSET
    enable_otp: int | Unset = UNSET
    enable_read_only: int | Unset = UNSET
    enable_reserved: list[int] | None | Unset = UNSET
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
    otp_secret: None | str | Unset = UNSET
    password: None | str | Unset = UNSET
    password_investor: None | str | Unset = UNSET
    password_phone: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    prev_balance: float | Unset = UNSET
    prev_equity: float | Unset = UNSET
    prev_month_balance: float | Unset = UNSET
    prev_month_equity: float | Unset = UNSET
    registration_date: datetime.datetime | Unset = UNSET
    reserved2: None | str | Unset = UNSET
    secure_reserved: None | str | Unset = UNSET
    send_reports: int | Unset = UNSET
    state: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    taxes: float | Unset = UNSET
    time_stamp: datetime.datetime | Unset = UNSET
    unused: None | str | Unset = UNSET
    user_color: int | Unset = UNSET
    zip_code: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        agent_account = self.agent_account

        api_data: None | str | Unset
        if isinstance(self.api_data, Unset):
            api_data = UNSET
        else:
            api_data = self.api_data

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

        enable = self.enable

        enable_change_password = self.enable_change_password

        enable_flags = self.enable_flags

        enable_otp = self.enable_otp

        enable_read_only = self.enable_read_only

        enable_reserved: list[int] | None | Unset
        if isinstance(self.enable_reserved, Unset):
            enable_reserved = UNSET
        elif isinstance(self.enable_reserved, list):
            enable_reserved = self.enable_reserved


        else:
            enable_reserved = self.enable_reserved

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

        otp_secret: None | str | Unset
        if isinstance(self.otp_secret, Unset):
            otp_secret = UNSET
        else:
            otp_secret = self.otp_secret

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        password_investor: None | str | Unset
        if isinstance(self.password_investor, Unset):
            password_investor = UNSET
        else:
            password_investor = self.password_investor

        password_phone: None | str | Unset
        if isinstance(self.password_phone, Unset):
            password_phone = UNSET
        else:
            password_phone = self.password_phone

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

        reserved2: None | str | Unset
        if isinstance(self.reserved2, Unset):
            reserved2 = UNSET
        else:
            reserved2 = self.reserved2

        secure_reserved: None | str | Unset
        if isinstance(self.secure_reserved, Unset):
            secure_reserved = UNSET
        else:
            secure_reserved = self.secure_reserved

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

        time_stamp: str | Unset = UNSET
        if not isinstance(self.time_stamp, Unset):
            time_stamp = self.time_stamp.isoformat()

        unused: None | str | Unset
        if isinstance(self.unused, Unset):
            unused = UNSET
        else:
            unused = self.unused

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
        if api_data is not UNSET:
            field_dict["apiData"] = api_data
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
        if enable is not UNSET:
            field_dict["enable"] = enable
        if enable_change_password is not UNSET:
            field_dict["enableChangePassword"] = enable_change_password
        if enable_flags is not UNSET:
            field_dict["enableFlags"] = enable_flags
        if enable_otp is not UNSET:
            field_dict["enableOTP"] = enable_otp
        if enable_read_only is not UNSET:
            field_dict["enableReadOnly"] = enable_read_only
        if enable_reserved is not UNSET:
            field_dict["enableReserved"] = enable_reserved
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
        if otp_secret is not UNSET:
            field_dict["otpSecret"] = otp_secret
        if password is not UNSET:
            field_dict["password"] = password
        if password_investor is not UNSET:
            field_dict["passwordInvestor"] = password_investor
        if password_phone is not UNSET:
            field_dict["passwordPhone"] = password_phone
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
        if reserved2 is not UNSET:
            field_dict["reserved2"] = reserved2
        if secure_reserved is not UNSET:
            field_dict["secureReserved"] = secure_reserved
        if send_reports is not UNSET:
            field_dict["sendReports"] = send_reports
        if state is not UNSET:
            field_dict["state"] = state
        if status is not UNSET:
            field_dict["status"] = status
        if taxes is not UNSET:
            field_dict["taxes"] = taxes
        if time_stamp is not UNSET:
            field_dict["timeStamp"] = time_stamp
        if unused is not UNSET:
            field_dict["unused"] = unused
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

        def _parse_api_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_data = _parse_api_data(d.pop("apiData", UNSET))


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


        enable = d.pop("enable", UNSET)

        enable_change_password = d.pop("enableChangePassword", UNSET)

        enable_flags = d.pop("enableFlags", UNSET)

        enable_otp = d.pop("enableOTP", UNSET)

        enable_read_only = d.pop("enableReadOnly", UNSET)

        def _parse_enable_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                enable_reserved_type_0 = cast(list[int], data)

                return enable_reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        enable_reserved = _parse_enable_reserved(d.pop("enableReserved", UNSET))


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


        def _parse_otp_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        otp_secret = _parse_otp_secret(d.pop("otpSecret", UNSET))


        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("password", UNSET))


        def _parse_password_investor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password_investor = _parse_password_investor(d.pop("passwordInvestor", UNSET))


        def _parse_password_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password_phone = _parse_password_phone(d.pop("passwordPhone", UNSET))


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




        def _parse_reserved2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reserved2 = _parse_reserved2(d.pop("reserved2", UNSET))


        def _parse_secure_reserved(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secure_reserved = _parse_secure_reserved(d.pop("secureReserved", UNSET))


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

        _time_stamp = d.pop("timeStamp", UNSET)
        time_stamp: datetime.datetime | Unset
        if isinstance(_time_stamp,  Unset):
            time_stamp = UNSET
        else:
            time_stamp = datetime.datetime.fromisoformat(_time_stamp)




        def _parse_unused(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unused = _parse_unused(d.pop("unused", UNSET))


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
            api_data=api_data,
            balance=balance,
            city=city,
            comment=comment,
            country=country,
            credit=credit,
            email=email,
            enable=enable,
            enable_change_password=enable_change_password,
            enable_flags=enable_flags,
            enable_otp=enable_otp,
            enable_read_only=enable_read_only,
            enable_reserved=enable_reserved,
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
            otp_secret=otp_secret,
            password=password,
            password_investor=password_investor,
            password_phone=password_phone,
            phone=phone,
            prev_balance=prev_balance,
            prev_equity=prev_equity,
            prev_month_balance=prev_month_balance,
            prev_month_equity=prev_month_equity,
            registration_date=registration_date,
            reserved2=reserved2,
            secure_reserved=secure_reserved,
            send_reports=send_reports,
            state=state,
            status=status,
            taxes=taxes,
            time_stamp=time_stamp,
            unused=unused,
            user_color=user_color,
            zip_code=zip_code,
        )

        return mt4_user

