# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import (
    Expression,
    HttpAuth,
    SecretKey,
    SecretKeyOptional,
)


class AlertSeverity(StrEnum):
    INFO = "info"
    """Information."""
    WARNING = "warning"
    """Warning."""
    ERROR = "error"
    """Error."""
    CRITICAL = "critical"
    """Critical."""


class AlertWebhookFormat(StrEnum):
    SLACK = "slack"
    """Slack, Mattermost or Rocket.Chat."""
    DISCORD = "discord"
    """Discord."""
    TEAMS = "teams"
    """Microsoft Teams (Workflows)."""
    GOOGLE_CHAT = "googleChat"
    """Google Chat."""
    JSON = "json"
    """Generic JSON."""


class PagerDutyRegion(StrEnum):
    US = "us"
    """United States."""
    EU = "eu"
    """European Union."""


type AlertChannel = Annotated[
    Annotated[AlertChannelDisabled, Tag("Disabled")]
    | Annotated[AlertEmailProperties, Tag("Email")]
    | Annotated[AlertSmsProperties, Tag("Sms")]
    | Annotated[AlertTelegramProperties, Tag("Telegram")]
    | Annotated[AlertMatrixProperties, Tag("Matrix")]
    | Annotated[AlertWebhookProperties, Tag("Webhook")]
    | Annotated[AlertNtfyProperties, Tag("Ntfy")]
    | Annotated[AlertGotifyProperties, Tag("Gotify")]
    | Annotated[AlertPagerDutyProperties, Tag("PagerDuty")]
    | Annotated[AlertWhatsAppProperties, Tag("WhatsApp")]
    | Annotated[AlertSlackProperties, Tag("Slack")],
    BY_TYPE,
]


type AlertEvent = Annotated[
    Annotated[AlertEventDisabled, Tag("Disabled")]
    | Annotated[AlertEventProperties, Tag("Enabled")],
    BY_TYPE,
]


class AlertChannelDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class AlertEmailProperties(DataType):
    """Email."""

    data_type: Reference[Self, Literal["Email"]] = Reference(
        Literal["Email"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    from_address: Reference[Self, str] = Reference(str)
    """The email address of the sender."""
    subject: Reference[Self, str] = Reference(str)
    """The subject of the email."""
    body: Reference[Self, str] = Reference(str)
    """The body of the email."""
    from_name: NullReference[Self, str] = NullReference(str, default=None)
    """The name of the sender."""
    to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """The email address of the recipient(s)."""


class AlertSmsProperties(DataType):
    """Text message."""

    data_type: Reference[Self, Literal["Sms"]] = Reference(
        Literal["Sms"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    gateway_id: Reference[Self, ID] = Reference(ID)
    """
    Gateway that sends the message; a Twilio gateway with an SMS sender, or an HTTP SMS
    gateway.
    """
    message: Reference[Self, str] = Reference(str)
    """Text of the message."""
    to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Phone numbers in E.164 format."""


class AlertTelegramProperties(DataType):
    """Telegram."""

    data_type: Reference[Self, Literal["Telegram"]] = Reference(
        Literal["Telegram"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    gateway_id: Reference[Self, ID] = Reference(ID)
    """Telegram bot gateway that sends the message."""
    message: Reference[Self, str] = Reference(str)
    """Text of the message."""
    chat_ids: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Chat IDs, or @username of public channels, the bot posts to."""


class AlertMatrixProperties(DataType):
    """Matrix."""

    data_type: Reference[Self, Literal["Matrix"]] = Reference(
        Literal["Matrix"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    gateway_id: Reference[Self, ID] = Reference(ID)
    """Matrix gateway that sends the message."""
    message: Reference[Self, str] = Reference(str)
    """Text of the message."""
    room_ids: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Room IDs or aliases the account has joined."""


class AlertWebhookProperties(DataType):
    """Webhook (Slack, Discord, Teams and others)."""

    data_type: Reference[Self, Literal["Webhook"]] = Reference(
        Literal["Webhook"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Incoming webhook address."""
    message: Reference[Self, str] = Reference(str)
    """Text of the notification."""
    format: Reference[Self, AlertWebhookFormat | str] = Reference(
        AlertWebhookFormat | str, default=AlertWebhookFormat.SLACK
    )
    """Payload format expected by the receiving service."""
    signature_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """
    Key that signs the request body with HMAC-SHA256 in the X-Signature header. When
    empty, requests are not signed.
    """
    title: NullReference[Self, str] = NullReference(str, default=None)
    """Title of the notification."""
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


class AlertNtfyProperties(DataType):
    """ntfy."""

    data_type: Reference[Self, Literal["Ntfy"]] = Reference(
        Literal["Ntfy"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    topic: Reference[Self, str] = Reference(str)
    """Topic the notification is published to."""
    message: Reference[Self, str] = Reference(str)
    """Text of the notification."""
    url: Reference[Self, str] = Reference(str, default="https://ntfy.sh")
    """Address of the ntfy server."""
    severity: Reference[Self, AlertSeverity | str] = Reference(
        AlertSeverity | str, default=AlertSeverity.WARNING
    )
    """Severity, mapped to the ntfy priority."""
    title: NullReference[Self, str] = NullReference(str, default=None)
    """Title of the notification."""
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


class AlertGotifyProperties(DataType):
    """Gotify."""

    data_type: Reference[Self, Literal["Gotify"]] = Reference(
        Literal["Gotify"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Address of the Gotify server."""
    message: Reference[Self, str] = Reference(str)
    """Text of the notification."""
    app_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Token of the Gotify application that posts the message."""
    severity: Reference[Self, AlertSeverity | str] = Reference(
        AlertSeverity | str, default=AlertSeverity.WARNING
    )
    """Severity, mapped to the Gotify priority."""
    title: NullReference[Self, str] = NullReference(str, default=None)
    """Title of the notification."""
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


class AlertPagerDutyProperties(DataType):
    """PagerDuty."""

    data_type: Reference[Self, Literal["PagerDuty"]] = Reference(
        Literal["PagerDuty"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    message: Reference[Self, str] = Reference(str)
    """Summary of the incident."""
    routing_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Integration key of an Events API v2 integration."""
    region: Reference[Self, PagerDutyRegion | str] = Reference(
        PagerDutyRegion | str, default=PagerDutyRegion.US
    )
    """Region of the PagerDuty account."""
    severity: Reference[Self, AlertSeverity | str] = Reference(
        AlertSeverity | str, default=AlertSeverity.WARNING
    )
    """Severity of the incident."""


class AlertWhatsAppProperties(DataType):
    """WhatsApp."""

    data_type: Reference[Self, Literal["WhatsApp"]] = Reference(
        Literal["WhatsApp"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    gateway_id: Reference[Self, ID] = Reference(ID)
    """
    Gateway that sends the message: a Twilio gateway with WhatsApp enabled, or a
    WhatsApp Cloud API gateway.
    """
    message: Reference[Self, str] = Reference(str)
    """
    Text put into the template parameter. Line breaks, tabs and runs of spaces are
    replaced by a single space, as WhatsApp rejects them in template parameters.
    """
    to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Phone numbers in E.164 format of recipients who opted in."""


class AlertSlackProperties(DataType):
    """Slack app."""

    data_type: Reference[Self, Literal["Slack"]] = Reference(
        Literal["Slack"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    gateway_id: Reference[Self, ID] = Reference(ID)
    """Slack app gateway that posts the message."""
    message: Reference[Self, str] = Reference(str)
    """Text of the message."""
    channel_ids: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """IDs of the channels the bot was invited to, such as C0123456789."""


class AlertEventDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class AlertEventProperties(DataType):
    """Enabled."""

    data_type: Reference[Self, Literal["Enabled"]] = Reference(
        Literal["Enabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    event_message: NullReference[Self, str] = NullReference(str, default=None)
    """The message of the event to trigger."""


class Alert(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines an alert rule triggered by metric conditions.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:Alert"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the alert."""
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """The condition that triggers the alert."""
    channel: Reference[Self, AlertChannel] = Reference(AlertChannel, default=...)
    """
    Where the alert notification is sent. Create several alerts with the same condition
    to notify more than one channel.
    """
    event_alert: Reference[Self, AlertEvent] = Reference(AlertEvent, default=...)
    """Event notification settings."""
