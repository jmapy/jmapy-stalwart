# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import WorkingHoursSlot
from jmapy.capability.stalwart.enums import Locale, TimeZone


class BookingTimeOff(DataType):
    start: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Start of the period."""
    end: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """End of the period."""
    note: NullReference[Self, str] = NullReference(str, default=None)
    """Private note for the host."""


class BookingTimeInterval(DataType):
    start: Reference[Self, str] = Reference(str)
    """Start of the interval."""
    end: Reference[Self, str] = Reference(str)
    """End of the interval; 24:00 is the end of the day."""


class BookingDateOverride(DataType):
    date: Reference[Self, str] = Reference(str)
    """Date the override applies to."""
    intervals: DictReference[Self, str, BookingTimeInterval] = DictReference(
        str, BookingTimeInterval, default=...
    )
    """Open intervals on that date. Leave empty to close the whole day."""


class BookingSchedule(DataType):
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """
    Time zone of the hours below. When empty, the account time zone is used, or UTC when
    the account has none.
    """
    weekly_hours: DictReference[Self, str, WorkingHoursSlot] = DictReference(
        str, WorkingHoursSlot, default=...
    )
    """
    Recurring weekly open hours; split days are two entries. When a profile has no
    schedule, the account working hours are used.
    """
    date_overrides: DictReference[Self, str, BookingDateOverride] = DictReference(
        str, BookingDateOverride, default=...
    )
    """
    Dates whose hours differ from the weekly hours. A date without intervals is closed.
    """
    time_off: DictReference[Self, str, BookingTimeOff] = DictReference(
        str, BookingTimeOff, default=...
    )
    """Periods without any availability, such as holidays."""


class BookingProfile(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:BookingProfile` object.

    Public booking profile of a user or group account: the landing page that lists its
    booking pages, plus the availability schedules its pages use. Every user and group
    account has exactly one profile; resource accounts have none. Until it is first
    saved, it reads as unpublished with no link name; creating the account's first
    booking page publishes it with a link name taken from the account address.
    """

    __data_type_name__: ClassVar[str] = "x:BookingProfile"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    slug: NullReference[Self, str] = NullReference(str, default=None)
    """
    Name used in public links, unique within the domain (for example elena in
    /book/example.com/elena, or /book/elena on the domain's public hostname). Empty
    until the profile is first saved; when it is saved without one, the local part of
    the account address is used, followed by a short number if that name is taken. Once
    set it cannot be cleared, and it stays reserved while the profile is unpublished.
    """
    display_name: NullReference[Self, str] = NullReference(str, default=None)
    """Name shown to visitors. When empty, the account's full name is used."""
    avatar: NullReference[Self, str] = NullReference(str, default=None)
    """URL or base64-encoded image of the person or team shown to visitors."""
    languages: DictReference[Self, Locale | str, bool] = DictReference(
        Locale | str, bool, default=...
    )
    """Languages the host speaks, shown on the booking pages."""
    enable: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether the profile page and its booking pages are reachable by visitors. Off until
    it is turned on, except that creating the account's first booking page publishes a
    profile that was never saved. Turning it off unpublishes the profile and keeps its
    link name reserved.
    """
    contact_email: NullReference[Self, str] = NullReference(str, default=None)
    """
    Address visitors can write to from the profile and error pages. When empty, no
    contact link is shown.
    """
    contact_phone: NullReference[Self, str] = NullReference(str, default=None)
    """Phone number shown when online changes are no longer possible."""
    notify_addresses: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    Extra addresses that receive host notifications about new, changed and cancelled
    bookings. Each host is always notified at their own address.
    """
    schedules: DictReference[Self, str, BookingSchedule] = DictReference(
        str, BookingSchedule, default=...
    )
    """Named availability schedules that booking pages of this profile can use."""
    default_schedule: NullReference[Self, str] = NullReference(str, default=None)
    """
    Schedule used by booking pages that do not name one. When empty, the account working
    hours are used.
    """
    paused: Reference[Self, bool] = Reference(bool, default=...)
    """
    Stop accepting new bookings on every page of this profile. Existing bookings are not
    affected.
    """
    paused_until: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """When a pause ends automatically."""
    pause_message: NullReference[Self, str] = NullReference(str, default=None)
    """Message shown to visitors while bookings are paused."""
    max_bookings_per_day: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of bookings per day across all pages of this profile."""
    max_bookings_per_week: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of bookings per week across all pages of this profile."""
    max_bookings_per_month: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of bookings per month across all pages of this profile."""
    calendar_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Calendar of this account where booked events are stored. When empty, the default
    calendar is used. A booking page can name its own calendar instead.
    """
    calendar_delegation: Reference[Self, bool] = Reference(bool, default=True)
    """
    Let accounts that can add, change and remove events in the booking calendar manage
    this account's booking pages and bookings. They never see this profile.
    """
    url: NullReference[Self, str] = NullReference(str, init=False)
    """Public link of the profile."""
    domain_id: Reference[Self, ID] = Reference(ID, init=False)
    """
    Domain of the account's primary address when the profile was created; it scopes the
    link name and stays fixed so links do not move.
    """
    previous_slugs: DictReference[Self, str, bool] = DictReference(
        str, bool, init=False
    )
    """
    Earlier slugs that still redirect to this profile until the grace period after the
    last change ends.
    """
    slug_changed_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """
    When the slug last changed; previous slugs stop redirecting after the grace period.
    """
    schedule_names: DictReference[Self, str, bool] = DictReference(
        str, bool, init=False
    )
    """
    Names of the profile's schedules. Returned only when requested. A calendar delegate
    of the account reads only this property, to pick a schedule for a new booking page.
    """
    slug_redirects_until: NullReference[Self, UTCDate] = NullReference(
        UTCDate, init=False
    )
    """
    Until when the previous link names keep redirecting to this profile. Empty when none
    do.
    """
