# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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

type MtaDeliveryScheduleIntervalsOrDefault = Annotated[
    Annotated[MtaDeliveryScheduleIntervalsOrDefaultDefault, Tag("Default")]
    | Annotated[MtaDeliveryScheduleIntervals, Tag("Custom")],
    BY_TYPE,
]


type MtaDeliveryExpiration = Annotated[
    Annotated[MtaDeliveryExpirationTtl, Tag("Ttl")]
    | Annotated[MtaDeliveryExpirationAttempts, Tag("Attempts")],
    BY_TYPE,
]


class MtaDeliveryScheduleIntervalsOrDefaultDefault(DataType):
    """Use default intervals."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MtaDeliveryExpirationTtl(DataType):
    """Time To Live."""

    data_type: Reference[Self, Literal["Ttl"]] = Reference(
        Literal["Ttl"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    expire: Reference[Self, int] = Reference(int, default=259200000)
    """
    Time after which the message will be expired if it is not delivered.

    In milliseconds.
    """


class MtaDeliveryExpirationAttempts(DataType):
    """Delivery Attempts."""

    data_type: Reference[Self, Literal["Attempts"]] = Reference(
        Literal["Attempts"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    max_attempts: Reference[Self, int] = Reference(int, default=5)
    """Maximum number of delivery attempts before the message is considered failed."""


class MtaDeliveryScheduleInterval(DataType):
    duration: Reference[Self, int] = Reference(int, default=3600000)
    """
    Time interval for retries or notifications.

    In milliseconds.
    """


class MtaDeliveryScheduleIntervals(DataType):
    """Specify custom intervals."""

    data_type: Reference[Self, Literal["Custom"]] = Reference(
        Literal["Custom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    intervals: DictReference[Self, str, MtaDeliveryScheduleInterval] = DictReference(
        str, MtaDeliveryScheduleInterval, default=...
    )
    """List of intervals."""


class MtaDeliverySchedule(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines retry and notification intervals for message delivery."""

    __data_type_name__: ClassVar[str] = "x:MtaDeliverySchedule"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """
    Short identifier for the schedule.

    It can't be changed once the object is created.
    """
    queue_id: Reference[Self, ID] = Reference(ID)
    """The name of the virtual queue to use for this schedule."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """
    A short description of the schedule, which can be used to identify it in the list of
    schedules.
    """
    retry: Reference[Self, MtaDeliveryScheduleIntervalsOrDefault] = Reference(
        MtaDeliveryScheduleIntervalsOrDefault, default=...
    )
    """List of retry intervals for message delivery."""
    notify: Reference[Self, MtaDeliveryScheduleIntervalsOrDefault] = Reference(
        MtaDeliveryScheduleIntervalsOrDefault, default=...
    )
    """List of delayed delivery DSN notification intervals."""
    expiry: Reference[Self, MtaDeliveryExpiration] = Reference(
        MtaDeliveryExpiration, default=...
    )
    """
    Whether to expire messages after a number of delivery attempts or after certain time
    (TTL).
    """
