# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData

from jmapy.capability.stalwart.enums import EventType


class TracingLevelOpt(StrEnum):
    DISABLE = "disable"
    """Disabled."""
    ERROR = "error"
    """Error - Only errors are logged."""
    WARN = "warn"
    """Warning - Errors and warnings are logged."""
    INFO = "info"
    """Info - Errors, warnings and info are logged."""
    DEBUG = "debug"
    """Debug - Errors, warnings, info and debug are logged."""
    TRACE = "trace"
    """Trace - Errors, warnings, info, debug and trace are logged."""


class EventTracingLevel(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a custom logging level override for a specific event type."""

    __data_type_name__: ClassVar[str] = "x:EventTracingLevel"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    event: Reference[Self, EventType | str] = Reference(EventType | str, default=...)
    """
    Unique identifier of the event.

    It can't be changed once the object is created.
    """
    level: Reference[Self, TracingLevelOpt | str] = Reference(
        TracingLevelOpt | str, default=TracingLevelOpt.INFO
    )
    """The logging level for this event."""
