# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    QueryableData,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import HttpAuth, SecretKeyOptional
from jmapy.capability.stalwart.enums import EventPolicy, EventType, TracingLevel


class WebHook(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a webhook endpoint for event notifications."""

    __data_type_name__: ClassVar[str] = "x:WebHook"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    url: Reference[Self, str] = Reference(str)
    """URL of the webhook endpoint."""
    signature_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """The HMAC key used to sign the webhook request body to prevent tampering."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the webhook."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, default=TracingLevel.INFO
    )
    """The minimum level of the events sent to the webhook."""
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    throttle: Reference[Self, int] = Reference(int, default=1000)
    """
    The minimum amount of time that must pass between each request to the webhook
    endpoint.

    In milliseconds.
    """
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Timeout for HTTP requests.

    In milliseconds.
    """
    discard_after: Reference[Self, int] = Reference(int, default=300000)
    """
    The duration after which the webhook will be discarded if it cannot be delivered.

    In milliseconds.
    """
    lossy: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to drop events if there is backlog."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""
    events_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, default=EventPolicy.EXCLUDE
    )
    """How to interpret the events list."""
    events: DictReference[Self, EventType | str, bool] = DictReference(
        EventType | str, bool, default=...
    )
    """List of events to include or exclude based on filter mode."""
