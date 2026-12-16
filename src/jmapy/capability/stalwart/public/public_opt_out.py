# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData
from jmapy.orm.filtering import FilterCondition


class PublicOptOut(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:PublicOptOut` object.

    An email address that stopped poll or booking email from this server, outside
    invitations and changes to meetings it is part of.
    """

    __data_type_name__: ClassVar[str] = "x:PublicOptOut"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    email: Reference[Self, str] = Reference(str)
    """Address that opted out."""
    polls: Reference[Self, bool] = Reference(bool, default=True)
    """No poll invitations, reminders or updates."""
    bookings: Reference[Self, bool] = Reference(bool, default=...)
    """
    No booking reminders. A record with both turned off has no effect; to opt back in to
    both, delete the record.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """When the address opted out."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
