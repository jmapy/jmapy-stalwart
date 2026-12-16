# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)


class BlockReason(StrEnum):
    RCPT_TO_FAILURE = "rcptToFailure"
    """Excessive failed RCPT TO commands."""
    AUTH_FAILURE = "authFailure"
    """Excessive failed authentication attempts."""
    LOITERING = "loitering"
    """Excessive loitering connections."""
    PORT_SCANNING = "portScanning"
    """Excessive port scanning attempts."""
    MANUAL = "manual"
    """Manually blocked IP address."""
    OTHER = "other"
    """Other reason."""


class BlockedIp(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a blocked IP address or network range."""

    __data_type_name__: ClassVar[str] = "x:BlockedIp"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    address: Reference[Self, str] = Reference(str)
    """
    The IP address or mask to block.

    It can't be changed once the object is created.
    """
    reason: Reference[Self, BlockReason | str] = Reference(
        BlockReason | str, default=BlockReason.MANUAL
    )
    """The reason for blocking this IP address."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """The date and time when this IP address block will expire."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """The date and time when this IP address was blocked."""
