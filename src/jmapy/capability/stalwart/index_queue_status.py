# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE


class IndexType(StrEnum):
    TELEMETRY = "telemetry"
    """Telemetry."""
    EMAIL = "email"
    """Email."""
    CALENDAR = "calendar"
    """Calendar."""
    CONTACTS = "contacts"
    """Contacts."""
    FILE = "file"
    """File."""


type IndexStatus = Annotated[
    Annotated[IndexStatusRunning, Tag("Running")]
    | Annotated[IndexStatusFailed, Tag("Failed")],
    BY_TYPE,
]


class IndexStatusRunning(DataType):
    """Queue is being processed normally."""

    data_type: Reference[Self, Literal["Running"]] = Reference(
        Literal["Running"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class IndexStatusFailed(DataType):
    """Last indexing attempt failed."""

    data_type: Reference[Self, Literal["Failed"]] = Reference(
        Literal["Failed"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    reason: Reference[Self, str] = Reference(str)
    """Error reported by the last indexing attempt."""
    next_retry: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Date and time when indexing will be retried."""


class IndexQueueStatus(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Represents the processing state of a search index queue."""

    __data_type_name__: ClassVar[str] = "x:IndexQueueStatus"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    status: Reference[Self, IndexStatus] = Reference(IndexStatus, default=...)
    """Current processing state of the queue."""
    index: Reference[Self, IndexType | str] = Reference(IndexType | str, init=False)
    """Search index the queue belongs to."""
    partition: Reference[Self, int] = Reference(int, init=False)
    """Account or telemetry bucket the queued documents belong to."""
    queued_updates: Reference[Self, int] = Reference(int, init=False)
    """Number of documents awaiting indexing."""
    queued_deletions: Reference[Self, int] = Reference(int, init=False)
    """Number of documents awaiting deletion from the index."""
