# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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


class AllowedIp(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an allowed IP address or network range."""

    __data_type_name__: ClassVar[str] = "x:AllowedIp"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    address: Reference[Self, str] = Reference(str)
    """
    The IP address or mask to allow.

    It can't be changed once the object is created.
    """
    reason: NullReference[Self, str] = NullReference(str, default=None)
    """The reason for allowing this IP address."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """The date and time when this IP address allowance will expire."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    The date and time when this IP address was allowed.

    It can't be changed once the object is created.
    """
