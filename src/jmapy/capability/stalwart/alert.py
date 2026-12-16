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
from jmapy.capability.stalwart.common import Expression

type AlertEmail = Annotated[
    Annotated[AlertEmailDisabled, Tag("Disabled")]
    | Annotated[AlertEmailProperties, Tag("Enabled")],
    BY_TYPE,
]


type AlertEvent = Annotated[
    Annotated[AlertEventDisabled, Tag("Disabled")]
    | Annotated[AlertEventProperties, Tag("Enabled")],
    BY_TYPE,
]


class AlertEmailDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class AlertEmailProperties(DataType):
    """Enabled."""

    data_type: Reference[Self, Literal["Enabled"]] = Reference(
        Literal["Enabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    from_address: Reference[Self, str] = Reference(str)
    """The email address of the sender."""
    subject: Reference[Self, str] = Reference(str)
    """The subject of the email."""
    body: Reference[Self, str] = Reference(str)
    """The body of the email."""
    from_name: NullReference[Self, str] = NullReference(str, default=None)
    """The name of the sender."""
    to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """The email address of the recipient(s)."""


class AlertEventDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class AlertEventProperties(DataType):
    """Enabled."""

    data_type: Reference[Self, Literal["Enabled"]] = Reference(
        Literal["Enabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    event_message: NullReference[Self, str] = NullReference(str, default=None)
    """The message of the event to trigger."""


class Alert(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines an alert rule triggered by metric conditions.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:Alert"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the alert."""
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """The condition that triggers the alert."""
    email_alert: Reference[Self, AlertEmail] = Reference(AlertEmail, default=...)
    """Email notification settings."""
    event_alert: Reference[Self, AlertEvent] = Reference(AlertEvent, default=...)
    """Event notification settings."""
