# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.common import Rate


class Calendar(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures calendar settings including iCalendar limits and default names."""

    __data_type_name__: ClassVar[str] = "x:Calendar"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    max_i_calendar_size: Reference[Self, int] = Reference(int, default=524288)
    """
    Specifies the maximum size of an iCalendar file that can be uploaded to the server.

    In bytes.
    """
    max_recurrence_expansions: Reference[Self, int] = Reference(int, default=3000)
    """
    Specifies the maximum number of instances that can be generated from a recurring
    iCalendar event.
    """
    max_attendees: Reference[Self, int] = Reference(int, default=20)
    """
    Specifies the maximum number of attendees that can be included in a single iCalendar
    instance.
    """
    max_calendars_per_event: Reference[Self, int] = Reference(int, default=10)
    """Maximum number of calendars a single calendar event can belong to."""
    max_expanded_query_duration: Reference[Self, int] = Reference(
        int, default=31536000000
    )
    """
    Maximum time span between the after and before arguments of a calendar event query
    that expands recurrences.

    In milliseconds.
    """
    max_availability_duration: Reference[Self, int] = Reference(
        int, default=31536000000
    )
    """
    Maximum time span that can be requested when querying the availability (free/busy)
    of a principal.

    In milliseconds.
    """
    max_attachments_size: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum total size of the attachments embedded in a single calendar event.

    In bytes.
    """
    share_free_busy: Reference[Self, bool] = Reference(bool, default=True)
    """
    Lets every account see the free/busy time of the other accounts in its tenant, or of
    every account on the server when tenants are not used, without a share; event
    details still require a share.
    """
    default_href_name: NullReference[Self, str] = NullReference(str, default="default")
    """Specifies the default href name for a calendar when it is created."""
    default_display_name: NullReference[Self, str] = NullReference(
        str, default="Stalwart Calendar ({account})"
    )
    """
    Specifies the display name of the default calendar created for a new account;
    {account} is replaced with the account name.
    """
    max_calendars: NullReference[Self, int] = NullReference(int, default=250)
    """The default maximum number of calendars a user can create."""
    max_events: NullReference[Self, int] = NullReference(int, default=None)
    """The default maximum number of calendar events a user can create."""
    max_participant_identities: NullReference[Self, int] = NullReference(
        int, default=100
    )
    """The default maximum number of participant identities a user can create."""
    max_event_notifications: NullReference[Self, int] = NullReference(int, default=None)
    """
    The default maximum number of notifications a user can create for calendar events.
    """
    max_booking_pages: NullReference[Self, int] = NullReference(int, default=25)
    """The default maximum number of booking pages an account can create."""
    max_polls: NullReference[Self, int] = NullReference(int, default=100)
    """The default maximum number of polls an account can own."""
    availability_rate_limit: NullReference[Self, Rate] = NullReference(
        Rate, default=None
    )
    """Maximum rate at which an account can query principal availability."""
