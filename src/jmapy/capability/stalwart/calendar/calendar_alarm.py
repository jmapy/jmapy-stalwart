# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class CalendarAlarm(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures calendar alarm email notifications."""

    __data_type_name__: ClassVar[str] = "x:CalendarAlarm"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    min_trigger_interval: Reference[Self, int] = Reference(int, default=3600000)
    """
    Specifies the minimum interval for calendar alarms, ensuring that alarms are not
    triggered too frequently.

    In milliseconds.
    """
    allow_external_rcpts: Reference[Self, bool] = Reference(bool, default=...)
    """
    Allows calendar alarms to be sent to external recipients, enabling notifications to
    users outside the server.
    """
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enables the calendar alarms feature, allowing users to set alarms for events and
    receive notifications via e-mail.
    """
    from_name: Reference[Self, str] = Reference(str, default="Stalwart Calendar")
    """
    Specifies the name that will appear in the 'From' field of calendar alarm e-mails,
    providing a recognizable sender name for users.
    """
    from_address: NullReference[Self, str] = NullReference(str, default=None)
    """
    Specifies the e-mail address that will appear in the 'From' field of calendar alarm
    e-mails, ensuring that users can reply to or contact the sender.
    """
    template: NullReference[Self, str] = NullReference(str, default=None)
    """
    Specifies the HTML template used for rendering calendar alarm e-mails, allowing
    customization of the alarm notification format.

    Enterprise feature.
    """
