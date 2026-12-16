# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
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

from jmapy.capability.stalwart.common import Expression, Rate


class MtaInboundThrottleKey(StrEnum):
    LISTENER = "listener"
    """Listener."""
    REMOTE_IP = "remoteIp"
    """Remote IP."""
    LOCAL_IP = "localIp"
    """Local IP."""
    AUTHENTICATED_AS = "authenticatedAs"
    """Authenticated As."""
    HELO_DOMAIN = "heloDomain"
    """EHLO Domain."""
    SENDER = "sender"
    """Sender."""
    SENDER_DOMAIN = "senderDomain"
    """Sender Domain."""
    RCPT = "rcpt"
    """Recipient."""
    RCPT_DOMAIN = "rcptDomain"
    """Recipient Domain."""


class MtaInboundThrottle(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an inbound rate limit rule for SMTP connections."""

    __data_type_name__: ClassVar[str] = "x:MtaInboundThrottle"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    description: Reference[Self, str] = Reference(str)
    """
    Short description for the throttle.

    It can't be changed once the object is created.
    """
    key: DictReference[Self, MtaInboundThrottleKey | str, bool] = DictReference(
        MtaInboundThrottleKey | str, bool, default=...
    )
    """
    Optional list of context variables that determine where this throttle should be
    applied.
    """
    rate: Reference[Self, Rate] = Reference(Rate, default=...)
    """
    Number of incoming requests over a period of time that the rate limiter will allow.
    """
    match_: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Enable the imposition of concurrency and rate limits only when a specific condition
    is met.
    """
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this throttle."""
