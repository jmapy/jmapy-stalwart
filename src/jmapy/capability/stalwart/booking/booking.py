# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from jmapy.orm.filtering import FilterCondition

from jmapy.capability.stalwart.common import (
    BookingTime,
    ConferenceRoom,
    FormAnswer,
    SchedulingRights,
)
from jmapy.capability.stalwart.enums import Locale, TimeZone


class BookingActor(StrEnum):
    BOOKER = "booker"
    """Booker."""
    HOST = "host"
    """Host."""
    ADMIN = "admin"
    """Administrator."""
    SYSTEM = "system"
    """Server."""


class BookingCancelReason(StrEnum):
    SCHEDULE_CONFLICT = "scheduleConflict"
    """Schedule conflict."""
    NOT_NEEDED = "notNeeded"
    """No longer needed."""
    WENT_ELSEWHERE = "wentElsewhere"
    """Went elsewhere."""
    OTHER = "other"
    """Other."""


class BookingHistoryAction(StrEnum):
    CREATED = "created"
    """Created."""
    VERIFIED = "verified"
    """Email verified."""
    APPROVED = "approved"
    """Approved."""
    DECLINED = "declined"
    """Declined."""
    RESCHEDULED = "rescheduled"
    """Rescheduled."""
    REASSIGNED = "reassigned"
    """Reassigned to another host."""
    RESCHEDULE_REQUESTED = "rescheduleRequested"
    """New time requested by the host."""
    CANCELLED = "cancelled"
    """Cancelled."""
    EXPIRED = "expired"
    """Expired."""


class BookingStatus(StrEnum):
    AWAITING_VERIFICATION = "awaitingVerification"
    """
    Unverified.

    Waiting for the booker to confirm the email address.
    """
    AWAITING_APPROVAL = "awaitingApproval"
    """
    Needs approval.

    Waiting for host approval.
    """
    CONFIRMED = "confirmed"
    """
    Confirmed.

    The booking is confirmed.
    """
    RESCHEDULE_REQUESTED = "rescheduleRequested"
    """
    Reschedule asked.

    Waiting for the booker to pick a new time the host asked for.
    """
    DECLINED = "declined"
    """
    Declined.

    Declined by the host.
    """
    CANCELLED = "cancelled"
    """
    Cancelled.

    Cancelled by the booker or the host.
    """
    EXPIRED = "expired"
    """
    Expired.

    Released without completing.
    """


class BookingLocationChoice(DataType):
    key: Reference[Self, str] = Reference(str)
    """Key of the chosen location in the booking page's locations."""
    value: NullReference[Self, str] = NullReference(str, default=None)
    """
    Address, phone number or text the booker entered, for location types that ask for
    one. Other location types show the page's current value.
    """


class BookingCancellation(DataType):
    at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When it was cancelled."""
    by: Reference[Self, BookingActor | str] = Reference(BookingActor | str, default=...)
    """Who cancelled."""
    reason: NullReference[Self, BookingCancelReason | str] = NullReference(
        BookingCancelReason | str, default=None
    )
    """Reason chosen."""
    message: NullReference[Self, str] = NullReference(str, default=None)
    """Note added."""


class BookingHistoryEntry(DataType):
    at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When it happened."""
    actor: Reference[Self, BookingActor | str] = Reference(
        BookingActor | str, default=...
    )
    """Who did it."""
    action: Reference[Self, BookingHistoryAction | str] = Reference(
        BookingHistoryAction | str, default=...
    )
    """What happened."""
    account_id: NullReference[Self, str] = NullReference(str, default=None)
    """Account that acted, for hosts and administrators."""
    note: NullReference[Self, str] = NullReference(str, default=None)
    """Details."""


class Booking(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """A booking made on a booking page: an appointment or a group seat."""

    __data_type_name__: ClassVar[str] = "x:Booking"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    booker_name: Reference[Self, str] = Reference(str)
    """Booker's name."""
    booker_email: Reference[Self, str] = Reference(str)
    """Booker's email address."""
    status: Reference[Self, BookingStatus | str] = Reference(
        BookingStatus | str, default=...
    )
    """
    Where the booking stands. Hosts approve, decline, ask for a new time or cancel by
    changing it.
    """
    start: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Start of the meeting."""
    end: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """End of the meeting."""
    host_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """Hosts assigned to the meeting."""
    resource_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """Rooms or equipment booked for the meeting."""
    private_link: NullReference[Self, str] = NullReference(str, default=None)
    """
    Private link the booking was made with.

    It can't be changed once the object is created.
    """
    booker_phone: NullReference[Self, str] = NullReference(str, default=None)
    """Booker's phone number."""
    guests: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Guests invited by the booker."""
    locale: NullReference[Self, Locale | str] = NullReference(
        Locale | str, default=None
    )
    """Language the booker used; emails are sent in it."""
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """Booker's time zone, used in emails."""
    location: NullReference[Self, BookingLocationChoice] = NullReference(
        BookingLocationChoice, default=None
    )
    """Location the booker chose."""
    answers: DictReference[Self, str, FormAnswer] = DictReference(
        str, FormAnswer, default=...
    )
    """Answers to the page questions."""
    note: NullReference[Self, str] = NullReference(str, default=None)
    """Note from the booker."""
    host_note: NullReference[Self, str] = NullReference(str, default=None)
    """Private note of the hosts, never shown to the booker."""
    host_message: NullReference[Self, str] = NullReference(str, default=None)
    """Message from the host when approving, declining or asking for a new time."""
    suggested_times: DictReference[Self, str, BookingTime] = DictReference(
        str, BookingTime, default=...
    )
    """New times the host suggested when asking the booker to reschedule."""
    email_reminders: Reference[Self, bool] = Reference(bool, default=True)
    """The booker wants email reminders."""
    notify_booker: Reference[Self, bool] = Reference(bool, default=True)
    """
    When a host creates the booking, send the booker the confirmation email and the
    calendar invitation. Read on create only; later changes notify the booker as usual.
    """
    page_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Booking page the record was made on; kept after the page is deleted.

    It can't be changed once the object is created.
    """
    source: Reference[Self, BookingActor | str] = Reference(
        BookingActor | str, default=BookingActor.BOOKER
    )
    """
    Who made the booking.

    It can't be changed once the object is created.
    """
    conference: NullReference[Self, ConferenceRoom] = NullReference(
        ConferenceRoom, init=False
    )
    """Video meeting room of the booking."""
    calendar_id: NullReference[Self, str] = NullReference(str, init=False)
    """Calendar holding the meeting event."""
    event_id: NullReference[Self, str] = NullReference(str, init=False)
    """Calendar event created for the meeting."""
    event_uid: NullReference[Self, str] = NullReference(str, init=False)
    """iCalendar UID of the meeting event."""
    event_account_id: NullReference[Self, str] = NullReference(str, init=False)
    """Account whose calendar holds the meeting event."""
    previous_start: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Start before the last reschedule."""
    reschedule_reason: NullReference[Self, str] = NullReference(str, init=False)
    """Reason given for the last reschedule."""
    cancellation: NullReference[Self, BookingCancellation] = NullReference(
        BookingCancellation, init=False
    )
    """Who cancelled and why."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """Account that owns the booking page."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """When the record was created."""
    verified_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the booker confirmed the email address."""
    consent_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the booker accepted the consent text and terms."""
    purge_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """
    When retention deletes the record: the end of the last meeting plus the retention
    period.
    """
    history: DictReference[Self, str, BookingHistoryEntry] = DictReference(
        str, BookingHistoryEntry, init=False
    )
    """What happened to the record, newest last."""
    effective_time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, init=False
    )
    """
    Time zone of the booking page's times, or the owner's time zone when the page is
    gone.
    """
    event_etag: NullReference[Self, str] = NullReference(str, init=False)
    """Version of the meeting event when the booking last matched it."""
    generation: Reference[Self, int] = Reference(int, init=False)
    """Manage-link generation; increasing it invalidates links sent earlier."""
    my_rights: NullReference[Self, SchedulingRights] = NullReference(
        SchedulingRights, init=False
    )
    """What the caller may do with this record. Computed on every get, never stored."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
