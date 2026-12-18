from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.mt5_api_data_entry import MT5ApiDataEntry
  from ..models.mt5_external_account import MT5ExternalAccount





T = TypeVar("T", bound="MT5User")



@_attrs_define
class MT5User:
    """ MT5 user, v2 read record — the full field set. Includes all editable
                fields mirrored from MT5UserUpdate plus read-only financial/metadata fields.
                `Rights` is a flags string: the names of the set bits, `"Enabled, Password"`.

        Attributes:
            account (None | str | Unset): Account ID string (external account identifier).
            address (None | str | Unset): Client postal/physical address.
            agent (int | Unset): Introducing agent login. A whole number up to 18446744073709551615. A JavaScript client, or
                any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991 (2^53 - 1):
                read larger values with a parser that keeps 64-bit integers.
            api_data (list[MT5ApiDataEntry] | None | Unset): Parameters the applications stored on the account, in table
                order; `null` when the
                store is empty. The platform provides at most sixteen slots for a user.
            balance (float | Unset): Current account balance.
            balance_prev_day (float | Unset): Balance at end of previous trading day.
            balance_prev_month (float | Unset): Balance at end of previous calendar month.
            cert_serial_number (int | Unset): SSL certificate serial number (read-only). A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            city (None | str | Unset): Client city.
            client_id (int | Unset): External CRM client ID. A whole number up to 18446744073709551615. A JavaScript client,
                or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991 (2^53 -
                1): read larger values with a parser that keeps 64-bit integers.
            color (int | Unset): Colour tag assigned to the account in MT5 Manager (ARGB uint).
            comment (None | str | Unset): Internal comment on the account.
            commission_agent_daily (float | Unset): Agent commission accrued today.
            commission_agent_monthly (float | Unset): Agent commission accrued this month.
            commission_daily (float | Unset): Accumulated commission for the current day.
            commission_monthly (float | Unset): Accumulated commission for the current month.
            company (None | str | Unset): Company or organisation name.
            country (None | str | Unset): Client country.
            credit (float | Unset): Current credit facility amount.
            e_mail (None | str | Unset): Client email address.
            equity_prev_day (float | Unset): Equity at end of previous trading day.
            equity_prev_month (float | Unset): Equity at end of previous calendar month.
            external_accounts (list[MT5ExternalAccount] | None | Unset): Accounts the user holds in external trading
                systems, each with the identifier of the gateway
                that links it to the platform; `null` when the record has none. The gateway identifier
                is a 64-bit unsigned integer carried as a decimal string, so every value survives a
                JavaScript client unchanged; the account number is returned exactly as the trade server
                stores it.
            first_name (None | str | Unset): Given name (first name).
            group (None | str | Unset): User group name.
            id (None | str | Unset): Client document ID (passport, national ID, etc.).
            interest_rate (float | Unset): Annual interest rate on credit.
            language (int | Unset): Client language code (MT5 locale uint).
            last_access (datetime.datetime | None | Unset): Last login timestamp (UTC). Null when not set.
            last_ip (None | str | Unset): Last known client IP address.
            last_name (None | str | Unset): Family name (last name).
            last_pass_change (datetime.datetime | None | Unset): Last password change timestamp (UTC). Null when not set.
            lead_campaign (None | str | Unset): Marketing lead campaign name.
            lead_source (None | str | Unset): Marketing lead source name.
            leverage (int | Unset): Account leverage (e.g. 100 = 1:100).
            limit_orders (int | Unset): Maximum number of open orders for the account; zero means no per-account limit.
            limit_positions_value (float | Unset): Maximum total value of open positions for the account; zero means no per-
                account limit.
            login (int | Unset): User login (identity, read-only). A whole number up to 18446744073709551615. A JavaScript
                client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
                (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            middle_name (None | str | Unset): Patronymic / middle name.
            mqid (None | str | Unset): MetaQuotes ID of the client's mobile terminal, used for push notifications. Usually
                empty —
                            the platform records it when the client signs in from a mobile application.
            name (None | str | Unset): Full display name of the account holder.
            otp_secret (None | str | Unset): Shared secret that links the account to a one-time-password (2FA) generator. A
                credential.
            phone (None | str | Unset): Client phone number.
            phone_password (None | str | Unset): Password a client uses for telephone trading. A credential: handle it like
                any other account password.
            registration (datetime.datetime | None | Unset): Account registration timestamp (UTC). Null when not set (unix
                0).
            rights (str | Unset): MT5 user permission flags. The bit positions match the platform's user rights.<br/>Flags:
                names of the set bits joined by ", " ("Enabled, Password"), "None" when none is set; a set bit without a name is
                "Bit<n>" (bit number). Bits: Enabled = 0x1, Password = 0x2, TradeDisabled = 0x4, Investor = 0x8, Confirmed =
                0x10, Trailing = 0x20, Expert = 0x40, Obsolete = 0x80, Reports = 0x100, Readonly = 0x200, ResetPass = 0x400,
                OTPEnabled = 0x800, SponsoredHosting = 0x2000, APIEnabled = 0x4000, PushNotification = 0x8000, Technical =
                0x10000, ExcludeReports = 0x20000. Example: Enabled, Password.
            state (None | str | Unset): Client state or province.
            status (None | str | Unset): Client KYC / account status label.
            visitor_id (None | str | Unset): Platform-assigned visitor identifier of the account, as a decimal string: the
                platform
                            value is an unsigned 64-bit integer, and a JSON number cannot carry every value through
                            JavaScript clients unchanged.
            zip_code (None | str | Unset): Client postal code.
     """

    account: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    agent: int | Unset = UNSET
    api_data: list[MT5ApiDataEntry] | None | Unset = UNSET
    balance: float | Unset = UNSET
    balance_prev_day: float | Unset = UNSET
    balance_prev_month: float | Unset = UNSET
    cert_serial_number: int | Unset = UNSET
    city: None | str | Unset = UNSET
    client_id: int | Unset = UNSET
    color: int | Unset = UNSET
    comment: None | str | Unset = UNSET
    commission_agent_daily: float | Unset = UNSET
    commission_agent_monthly: float | Unset = UNSET
    commission_daily: float | Unset = UNSET
    commission_monthly: float | Unset = UNSET
    company: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    credit: float | Unset = UNSET
    e_mail: None | str | Unset = UNSET
    equity_prev_day: float | Unset = UNSET
    equity_prev_month: float | Unset = UNSET
    external_accounts: list[MT5ExternalAccount] | None | Unset = UNSET
    first_name: None | str | Unset = UNSET
    group: None | str | Unset = UNSET
    id: None | str | Unset = UNSET
    interest_rate: float | Unset = UNSET
    language: int | Unset = UNSET
    last_access: datetime.datetime | None | Unset = UNSET
    last_ip: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    last_pass_change: datetime.datetime | None | Unset = UNSET
    lead_campaign: None | str | Unset = UNSET
    lead_source: None | str | Unset = UNSET
    leverage: int | Unset = UNSET
    limit_orders: int | Unset = UNSET
    limit_positions_value: float | Unset = UNSET
    login: int | Unset = UNSET
    middle_name: None | str | Unset = UNSET
    mqid: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    otp_secret: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    phone_password: None | str | Unset = UNSET
    registration: datetime.datetime | None | Unset = UNSET
    rights: str | Unset = UNSET
    state: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    visitor_id: None | str | Unset = UNSET
    zip_code: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt5_api_data_entry import MT5ApiDataEntry
        from ..models.mt5_external_account import MT5ExternalAccount
        account: None | str | Unset
        if isinstance(self.account, Unset):
            account = UNSET
        else:
            account = self.account

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        agent = self.agent

        api_data: list[dict[str, Any]] | None | Unset
        if isinstance(self.api_data, Unset):
            api_data = UNSET
        elif isinstance(self.api_data, list):
            api_data = []
            for api_data_type_0_item_data in self.api_data:
                api_data_type_0_item = api_data_type_0_item_data.to_dict()
                api_data.append(api_data_type_0_item)


        else:
            api_data = self.api_data

        balance = self.balance

        balance_prev_day = self.balance_prev_day

        balance_prev_month = self.balance_prev_month

        cert_serial_number = self.cert_serial_number

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        client_id = self.client_id

        color = self.color

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        commission_agent_daily = self.commission_agent_daily

        commission_agent_monthly = self.commission_agent_monthly

        commission_daily = self.commission_daily

        commission_monthly = self.commission_monthly

        company: None | str | Unset
        if isinstance(self.company, Unset):
            company = UNSET
        else:
            company = self.company

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        credit = self.credit

        e_mail: None | str | Unset
        if isinstance(self.e_mail, Unset):
            e_mail = UNSET
        else:
            e_mail = self.e_mail

        equity_prev_day = self.equity_prev_day

        equity_prev_month = self.equity_prev_month

        external_accounts: list[dict[str, Any]] | None | Unset
        if isinstance(self.external_accounts, Unset):
            external_accounts = UNSET
        elif isinstance(self.external_accounts, list):
            external_accounts = []
            for external_accounts_type_0_item_data in self.external_accounts:
                external_accounts_type_0_item = external_accounts_type_0_item_data.to_dict()
                external_accounts.append(external_accounts_type_0_item)


        else:
            external_accounts = self.external_accounts

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        interest_rate = self.interest_rate

        language = self.language

        last_access: None | str | Unset
        if isinstance(self.last_access, Unset):
            last_access = UNSET
        elif isinstance(self.last_access, datetime.datetime):
            last_access = self.last_access.isoformat()
        else:
            last_access = self.last_access

        last_ip: None | str | Unset
        if isinstance(self.last_ip, Unset):
            last_ip = UNSET
        else:
            last_ip = self.last_ip

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        last_pass_change: None | str | Unset
        if isinstance(self.last_pass_change, Unset):
            last_pass_change = UNSET
        elif isinstance(self.last_pass_change, datetime.datetime):
            last_pass_change = self.last_pass_change.isoformat()
        else:
            last_pass_change = self.last_pass_change

        lead_campaign: None | str | Unset
        if isinstance(self.lead_campaign, Unset):
            lead_campaign = UNSET
        else:
            lead_campaign = self.lead_campaign

        lead_source: None | str | Unset
        if isinstance(self.lead_source, Unset):
            lead_source = UNSET
        else:
            lead_source = self.lead_source

        leverage = self.leverage

        limit_orders = self.limit_orders

        limit_positions_value = self.limit_positions_value

        login = self.login

        middle_name: None | str | Unset
        if isinstance(self.middle_name, Unset):
            middle_name = UNSET
        else:
            middle_name = self.middle_name

        mqid: None | str | Unset
        if isinstance(self.mqid, Unset):
            mqid = UNSET
        else:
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

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        phone_password: None | str | Unset
        if isinstance(self.phone_password, Unset):
            phone_password = UNSET
        else:
            phone_password = self.phone_password

        registration: None | str | Unset
        if isinstance(self.registration, Unset):
            registration = UNSET
        elif isinstance(self.registration, datetime.datetime):
            registration = self.registration.isoformat()
        else:
            registration = self.registration

        rights = self.rights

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

        visitor_id: None | str | Unset
        if isinstance(self.visitor_id, Unset):
            visitor_id = UNSET
        else:
            visitor_id = self.visitor_id

        zip_code: None | str | Unset
        if isinstance(self.zip_code, Unset):
            zip_code = UNSET
        else:
            zip_code = self.zip_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if account is not UNSET:
            field_dict["account"] = account
        if address is not UNSET:
            field_dict["address"] = address
        if agent is not UNSET:
            field_dict["agent"] = agent
        if api_data is not UNSET:
            field_dict["apiData"] = api_data
        if balance is not UNSET:
            field_dict["balance"] = balance
        if balance_prev_day is not UNSET:
            field_dict["balancePrevDay"] = balance_prev_day
        if balance_prev_month is not UNSET:
            field_dict["balancePrevMonth"] = balance_prev_month
        if cert_serial_number is not UNSET:
            field_dict["certSerialNumber"] = cert_serial_number
        if city is not UNSET:
            field_dict["city"] = city
        if client_id is not UNSET:
            field_dict["clientID"] = client_id
        if color is not UNSET:
            field_dict["color"] = color
        if comment is not UNSET:
            field_dict["comment"] = comment
        if commission_agent_daily is not UNSET:
            field_dict["commissionAgentDaily"] = commission_agent_daily
        if commission_agent_monthly is not UNSET:
            field_dict["commissionAgentMonthly"] = commission_agent_monthly
        if commission_daily is not UNSET:
            field_dict["commissionDaily"] = commission_daily
        if commission_monthly is not UNSET:
            field_dict["commissionMonthly"] = commission_monthly
        if company is not UNSET:
            field_dict["company"] = company
        if country is not UNSET:
            field_dict["country"] = country
        if credit is not UNSET:
            field_dict["credit"] = credit
        if e_mail is not UNSET:
            field_dict["eMail"] = e_mail
        if equity_prev_day is not UNSET:
            field_dict["equityPrevDay"] = equity_prev_day
        if equity_prev_month is not UNSET:
            field_dict["equityPrevMonth"] = equity_prev_month
        if external_accounts is not UNSET:
            field_dict["externalAccounts"] = external_accounts
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if group is not UNSET:
            field_dict["group"] = group
        if id is not UNSET:
            field_dict["id"] = id
        if interest_rate is not UNSET:
            field_dict["interestRate"] = interest_rate
        if language is not UNSET:
            field_dict["language"] = language
        if last_access is not UNSET:
            field_dict["lastAccess"] = last_access
        if last_ip is not UNSET:
            field_dict["lastIP"] = last_ip
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if last_pass_change is not UNSET:
            field_dict["lastPassChange"] = last_pass_change
        if lead_campaign is not UNSET:
            field_dict["leadCampaign"] = lead_campaign
        if lead_source is not UNSET:
            field_dict["leadSource"] = lead_source
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if limit_orders is not UNSET:
            field_dict["limitOrders"] = limit_orders
        if limit_positions_value is not UNSET:
            field_dict["limitPositionsValue"] = limit_positions_value
        if login is not UNSET:
            field_dict["login"] = login
        if middle_name is not UNSET:
            field_dict["middleName"] = middle_name
        if mqid is not UNSET:
            field_dict["mqid"] = mqid
        if name is not UNSET:
            field_dict["name"] = name
        if otp_secret is not UNSET:
            field_dict["otpSecret"] = otp_secret
        if phone is not UNSET:
            field_dict["phone"] = phone
        if phone_password is not UNSET:
            field_dict["phonePassword"] = phone_password
        if registration is not UNSET:
            field_dict["registration"] = registration
        if rights is not UNSET:
            field_dict["rights"] = rights
        if state is not UNSET:
            field_dict["state"] = state
        if status is not UNSET:
            field_dict["status"] = status
        if visitor_id is not UNSET:
            field_dict["visitorID"] = visitor_id
        if zip_code is not UNSET:
            field_dict["zipCode"] = zip_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt5_api_data_entry import MT5ApiDataEntry
        from ..models.mt5_external_account import MT5ExternalAccount
        d = dict(src_dict)
        def _parse_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account = _parse_account(d.pop("account", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        agent = d.pop("agent", UNSET)

        def _parse_api_data(data: object) -> list[MT5ApiDataEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                api_data_type_0 = []
                _api_data_type_0 = data
                for api_data_type_0_item_data in (_api_data_type_0):
                    api_data_type_0_item = MT5ApiDataEntry.from_dict(api_data_type_0_item_data)



                    api_data_type_0.append(api_data_type_0_item)

                return api_data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT5ApiDataEntry] | None | Unset, data)

        api_data = _parse_api_data(d.pop("apiData", UNSET))


        balance = d.pop("balance", UNSET)

        balance_prev_day = d.pop("balancePrevDay", UNSET)

        balance_prev_month = d.pop("balancePrevMonth", UNSET)

        cert_serial_number = d.pop("certSerialNumber", UNSET)

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        client_id = d.pop("clientID", UNSET)

        color = d.pop("color", UNSET)

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        commission_agent_daily = d.pop("commissionAgentDaily", UNSET)

        commission_agent_monthly = d.pop("commissionAgentMonthly", UNSET)

        commission_daily = d.pop("commissionDaily", UNSET)

        commission_monthly = d.pop("commissionMonthly", UNSET)

        def _parse_company(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company = _parse_company(d.pop("company", UNSET))


        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        credit = d.pop("credit", UNSET)

        def _parse_e_mail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_mail = _parse_e_mail(d.pop("eMail", UNSET))


        equity_prev_day = d.pop("equityPrevDay", UNSET)

        equity_prev_month = d.pop("equityPrevMonth", UNSET)

        def _parse_external_accounts(data: object) -> list[MT5ExternalAccount] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                external_accounts_type_0 = []
                _external_accounts_type_0 = data
                for external_accounts_type_0_item_data in (_external_accounts_type_0):
                    external_accounts_type_0_item = MT5ExternalAccount.from_dict(external_accounts_type_0_item_data)



                    external_accounts_type_0.append(external_accounts_type_0_item)

                return external_accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT5ExternalAccount] | None | Unset, data)

        external_accounts = _parse_external_accounts(d.pop("externalAccounts", UNSET))


        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("firstName", UNSET))


        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        interest_rate = d.pop("interestRate", UNSET)

        language = d.pop("language", UNSET)

        def _parse_last_access(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_access_type_0 = datetime.datetime.fromisoformat(data)



                return last_access_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_access = _parse_last_access(d.pop("lastAccess", UNSET))


        def _parse_last_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_ip = _parse_last_ip(d.pop("lastIP", UNSET))


        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("lastName", UNSET))


        def _parse_last_pass_change(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_pass_change_type_0 = datetime.datetime.fromisoformat(data)



                return last_pass_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_pass_change = _parse_last_pass_change(d.pop("lastPassChange", UNSET))


        def _parse_lead_campaign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lead_campaign = _parse_lead_campaign(d.pop("leadCampaign", UNSET))


        def _parse_lead_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lead_source = _parse_lead_source(d.pop("leadSource", UNSET))


        leverage = d.pop("leverage", UNSET)

        limit_orders = d.pop("limitOrders", UNSET)

        limit_positions_value = d.pop("limitPositionsValue", UNSET)

        login = d.pop("login", UNSET)

        def _parse_middle_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        middle_name = _parse_middle_name(d.pop("middleName", UNSET))


        def _parse_mqid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mqid = _parse_mqid(d.pop("mqid", UNSET))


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


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_phone_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_password = _parse_phone_password(d.pop("phonePassword", UNSET))


        def _parse_registration(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                registration_type_0 = datetime.datetime.fromisoformat(data)



                return registration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        registration = _parse_registration(d.pop("registration", UNSET))


        rights = d.pop("rights", UNSET)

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


        def _parse_visitor_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        visitor_id = _parse_visitor_id(d.pop("visitorID", UNSET))


        def _parse_zip_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zip_code = _parse_zip_code(d.pop("zipCode", UNSET))


        mt5_user = cls(
            account=account,
            address=address,
            agent=agent,
            api_data=api_data,
            balance=balance,
            balance_prev_day=balance_prev_day,
            balance_prev_month=balance_prev_month,
            cert_serial_number=cert_serial_number,
            city=city,
            client_id=client_id,
            color=color,
            comment=comment,
            commission_agent_daily=commission_agent_daily,
            commission_agent_monthly=commission_agent_monthly,
            commission_daily=commission_daily,
            commission_monthly=commission_monthly,
            company=company,
            country=country,
            credit=credit,
            e_mail=e_mail,
            equity_prev_day=equity_prev_day,
            equity_prev_month=equity_prev_month,
            external_accounts=external_accounts,
            first_name=first_name,
            group=group,
            id=id,
            interest_rate=interest_rate,
            language=language,
            last_access=last_access,
            last_ip=last_ip,
            last_name=last_name,
            last_pass_change=last_pass_change,
            lead_campaign=lead_campaign,
            lead_source=lead_source,
            leverage=leverage,
            limit_orders=limit_orders,
            limit_positions_value=limit_positions_value,
            login=login,
            middle_name=middle_name,
            mqid=mqid,
            name=name,
            otp_secret=otp_secret,
            phone=phone,
            phone_password=phone_password,
            registration=registration,
            rights=rights,
            state=state,
            status=status,
            visitor_id=visitor_id,
            zip_code=zip_code,
        )

        return mt5_user

