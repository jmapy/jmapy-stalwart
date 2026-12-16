# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    NullReference,
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import HttpAuth, Rate, SecretKey


class HttpSmsEncoding(StrEnum):
    FORM = "form"
    """Form (application/x-www-form-urlencoded)."""
    JSON = "json"
    """JSON (application/json)."""


type MessagingGatewayVariant = Annotated[
    Annotated[MessagingGatewayTwilio, Tag("Twilio")]
    | Annotated[MessagingGatewayHttp, Tag("Http")]
    | Annotated[MessagingGatewayTelegram, Tag("Telegram")]
    | Annotated[MessagingGatewayMatrix, Tag("Matrix")]
    | Annotated[MessagingGatewayWhatsApp, Tag("WhatsApp")]
    | Annotated[MessagingGatewaySlack, Tag("Slack")],
    BY_TYPE,
]
"""MessagingGateway of any variant, by its `@type`."""


type TwilioWhatsApp = Annotated[
    Annotated[TwilioWhatsAppDisabled, Tag("Disabled")]
    | Annotated[TwilioWhatsAppProperties, Tag("Enabled")],
    BY_TYPE,
]


class MessagingGatewayHttp(DataType):
    """SMS over HTTP API."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Http"]] = Reference(
        Literal["Http"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the gateway."""
    url: Reference[Self, str] = Reference(str)
    """Endpoint that sends a message."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the gateway sends messages."""
    encoding: Reference[Self, HttpSmsEncoding | str] = Reference(
        HttpSmsEncoding | str, default=HttpSmsEncoding.FORM
    )
    """
    Encoding of the request body, which sets the Content-Type header and how the values
    are escaped.
    """
    body_template: Reference[Self, str] = Reference(
        str, default="to={to}&from={sender}&text={message}"
    )
    """Request body sent for each message."""
    sender: NullReference[Self, str] = NullReference(str, default=None)
    """Sender name or number passed as {sender}."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Timeout for HTTP requests.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum messages sent through the gateway within the rate period."""


class MessagingGatewayTelegram(DataType):
    """Telegram bot."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Telegram"]] = Reference(
        Literal["Telegram"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the gateway."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the gateway sends messages."""
    bot_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Bot token issued by @BotFather."""
    api_url: Reference[Self, str] = Reference(str, default="https://api.telegram.org")
    """Address of the Bot API server."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum messages sent through the gateway within the rate period."""


class MessagingGatewayMatrix(DataType):
    """Matrix account."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Matrix"]] = Reference(
        Literal["Matrix"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the gateway."""
    homeserver_url: Reference[Self, str] = Reference(str)
    """Address of the account's homeserver."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the gateway sends messages."""
    access_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """
    Access token of the account. It must not expire: use a personal or compatibility
    token, as homeservers with an OAuth (MAS) login issue short-lived tokens.
    """
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum messages sent through the gateway within the rate period."""


class MessagingGatewayWhatsApp(DataType):
    """WhatsApp Cloud API."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["WhatsApp"]] = Reference(
        Literal["WhatsApp"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the gateway."""
    phone_number_id: Reference[Self, str] = Reference(str)
    """Phone number ID from the WhatsApp Manager."""
    template_name: Reference[Self, str] = Reference(str)
    """
    Name of an approved template, such as stalwart_alert, whose body has one positional
    parameter, such as "Stalwart alert: {{1}}". Use the utility category: Meta may
    recategorize or pause templates that read as promotional.
    """
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the gateway sends messages."""
    access_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """
    Permanent access token of a system user with the whatsapp_business_messaging
    permission.
    """
    api_url: Reference[Self, str] = Reference(str, default="https://graph.facebook.com")
    """
    Address of the Graph API, without a version; the server adds the Graph API version
    it was built for.
    """
    template_language: Reference[Self, str] = Reference(str, default="en_US")
    """Language code the template is approved in, such as en_US or pt_PT."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum messages sent through the gateway within the rate period."""


class MessagingGatewaySlack(DataType):
    """Slack app."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Slack"]] = Reference(
        Literal["Slack"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the gateway."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the gateway sends messages."""
    bot_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Bot user OAuth token (xoxb-) of the app."""
    api_url: Reference[Self, str] = Reference(str, default="https://slack.com/api")
    """Address of the Slack Web API."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum messages sent through the gateway within the rate period."""


class TwilioWhatsAppDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class TwilioWhatsAppProperties(DataType):
    """Enabled."""

    data_type: Reference[Self, Literal["Enabled"]] = Reference(
        Literal["Enabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    sender: Reference[Self, str] = Reference(str)
    """WhatsApp sender: a WhatsApp-enabled phone number in E.164 format."""
    content_sid: Reference[Self, str] = Reference(str)
    """
    Content SID (HX followed by 32 characters) of an approved WhatsApp template with one
    variable, such as "Stalwart alert: {{1}}". Use the utility category: Meta may
    recategorize or pause templates that read as promotional.
    """


class MessagingGatewayTwilio(DataType):
    """Twilio (SMS and WhatsApp)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Twilio"]] = Reference(
        Literal["Twilio"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the gateway."""
    account_sid: Reference[Self, str] = Reference(str)
    """Account SID."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the gateway sends messages."""
    auth_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Auth token."""
    sender: NullReference[Self, str] = NullReference(str, default=None)
    """
    SMS sender: a phone number in E.164 format or a messaging service SID. When empty,
    the gateway does not send SMS.
    """
    whats_app: Reference[Self, TwilioWhatsApp] = Reference(TwilioWhatsApp, default=...)
    """WhatsApp sending through Twilio."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum messages sent through the gateway within the rate period."""


class MessagingGateway(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines an account that sends text and chat messages, used by alert channels.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:MessagingGateway"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["Twilio", "Http", "Telegram", "Matrix", "WhatsApp", "Slack"]
    ] = Reference(
        Literal["Twilio", "Http", "Telegram", "Matrix", "WhatsApp", "Slack"],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str, init=False)
    """Short description of the gateway."""
    enable: Reference[Self, bool] = Reference(bool, init=False)
    """Whether the gateway sends messages."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, init=False)
    """Maximum messages sent through the gateway within the rate period."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[MessagingGatewayVariant]]:
        """
        Fetch MessagingGateway objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[MessagingGatewayVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, MessagingGatewayVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy MessagingGateway objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
