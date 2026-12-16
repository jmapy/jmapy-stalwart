# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData
from jmapy.orm.filtering import FilterCondition

from jmapy.capability.stalwart.enums import EventType, TracingLevel


class Log(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Represents a server log entry."""

    __data_type_name__: ClassVar[str] = "x:Log"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    details: Reference[Self, str] = Reference(str)
    """Log message."""
    timestamp: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Timestamp of the log entry."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, default=...
    )
    """Severity level of the log entry."""
    event: Reference[Self, EventType | str] = Reference(EventType | str, default=...)
    """Event type of the log entry."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
