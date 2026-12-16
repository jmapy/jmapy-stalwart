# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import Rate


class Security(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Security` object.

    Configures automatic IP banning rules for abuse, authentication failures, and port
    scanning.
    """

    __data_type_name__: ClassVar[str] = "x:Security"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    auth_ban_rate: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """The maximum number of failed login attempts before the IP is banned."""
    auth_ban_period: NullReference[Self, int] = NullReference(int, default=None)
    """
    The duration of the ban for failed login attempts.

    In milliseconds.
    """
    abuse_ban_rate: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    The maximum number of abuse attempts (relaying or failed RCPT TO attempts) before
    the IP is banned.
    """
    abuse_ban_period: NullReference[Self, int] = NullReference(int, default=None)
    """
    The duration of the ban for abuse attempts.

    In milliseconds.
    """
    loiter_ban_rate: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """The maximum number of loitering disconnections before the IP is banned."""
    loiter_ban_period: NullReference[Self, int] = NullReference(int, default=None)
    """
    The duration of the ban for loitering connections.

    In milliseconds.
    """
    scan_ban_rate: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """The maximum number of port scanning attempts before the IP is banned."""
    scan_ban_paths: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    The paths that will trigger an immediate ban if accessed. Each path should be a glob
    expression.
    """
    scan_ban_period: NullReference[Self, int] = NullReference(int, default=None)
    """
    The duration of the ban for port scanning attempts.

    In milliseconds.
    """
