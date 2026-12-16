# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import WorkingHoursSlot
from jmapy.capability.stalwart.enums import (
    PollEditPolicy,
    PollEmailMode,
    PollNotifyMode,
    PollParticipation,
    TimeZone,
)


class WorkingHours(DataType):
    enable: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the time outside the working hours is shown as unavailable."""
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """Time zone of the hours below. When empty, the account time zone is used."""
    slots: DictReference[Self, str, WorkingHoursSlot] = DictReference(
        str, WorkingHoursSlot, default=...
    )
    """Recurring weekly working intervals; split days are two entries."""


class PollDefaults(DataType):
    participation: Reference[Self, PollParticipation | str] = Reference(
        PollParticipation | str, default=PollParticipation.OPEN_LINK
    )
    """Whether anyone with the poll link can vote, or only invited participants."""
    voter_email: Reference[Self, PollEmailMode | str] = Reference(
        PollEmailMode | str, default=PollEmailMode.OPTIONAL
    )
    """Whether voters must give an email address, may give one, or are not asked."""
    verify_email: Reference[Self, bool] = Reference(bool, default=...)
    """Confirm voters' email addresses with a code before their vote counts."""
    edit_policy: Reference[Self, PollEditPolicy | str] = Reference(
        PollEditPolicy | str, default=PollEditPolicy.OWN
    )
    """
    Whether voters can change their own response, no response at all, or any response
    (useful on a shared device).
    """
    allow_if_need_be: Reference[Self, bool] = Reference(bool, default=True)
    """Let participants answer If need be, besides Yes and No."""
    blank_is_no: Reference[Self, bool] = Reference(bool, default=True)
    """Count unanswered options as No."""
    allow_comments: Reference[Self, bool] = Reference(bool, default=...)
    """Let participants comment."""
    reminder_before: NullReference[Self, int] = NullReference(int, default=None)
    """
    Remind participants who have not voted this long before the deadline. When empty, no
    automatic reminder is sent.
    """
    notify_votes: Reference[Self, PollNotifyMode | str] = Reference(
        PollNotifyMode | str, default=PollNotifyMode.EACH
    )
    """
    Whether organizers get an email for every new or changed vote, a digest at most once
    per follow interval, or nothing.
    """
    notify_comments: Reference[Self, bool] = Reference(bool, default=...)
    """Tell organizers about new comments."""
    calendar_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Calendar where events of finalized polls are stored. When empty, the default
    calendar is used.
    """


class CalendarSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:CalendarSettings` object.

    Calendar preferences of an account, such as the working hours published in free/busy
    answers and as the CalDAV calendar availability.
    """

    __data_type_name__: ClassVar[str] = "x:CalendarSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    working_hours: Reference[Self, WorkingHours] = Reference(WorkingHours, default=...)
    """
    Weekly working hours; time outside them is shown as unavailable in free/busy
    answers.
    """
    default_video_provider_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Video provider used when a booking page or poll asks for the default video room.
    When empty, disabled or no longer available to the account, the tenant's default
    provider is used, then the server's.
    """
    poll_defaults: Reference[Self, PollDefaults] = Reference(PollDefaults, default=...)
    """Settings new polls start with; each poll keeps its own copy."""
