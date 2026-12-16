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

from jmapy.capability.stalwart.common import SchedulingRights
from jmapy.capability.stalwart.enums import Locale


class PollAnswer(StrEnum):
    NO = "no"
    """No."""
    IF_NEED_BE = "ifNeedBe"
    """If need be."""
    YES = "yes"
    """Yes."""


class PollResponseSource(StrEnum):
    INVITED = "invited"
    """Invited by an organizer."""
    OPEN_LINK = "openLink"
    """Through the public link."""
    ORGANIZER = "organizer"
    """Organizer or co-host."""


class PollResponseStatus(StrEnum):
    INVITED = "invited"
    """Invited, not opened."""
    OPENED = "opened"
    """Opened, not voted."""
    RESPONDED = "responded"
    """Voted."""
    DECLINED = "declined"
    """Declined every option."""
    PENDING = "pending"
    """Vote held until the email address is confirmed."""


class PollVote(DataType):
    answer: Reference[Self, PollAnswer | str] = Reference(
        PollAnswer | str, default=PollAnswer.YES
    )
    """Answer given."""
    revision: Reference[Self, int] = Reference(int, default=0)
    """
    Option revision the answer was given for; an older revision means the option changed
    and the answer is asked again.
    """


class PollOrganizerChange(DataType):
    account_id: Reference[Self, str] = Reference(str)
    """Organizer who made it."""
    at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When it was made."""
    message: NullReference[Self, str] = NullReference(str, default=None)
    """Note sent to the participant."""


class PollHold(DataType):
    option: Reference[Self, str] = Reference(str)
    """Key of the held option."""
    calendar_id: Reference[Self, str] = Reference(str)
    """Calendar of the event."""
    event_id: Reference[Self, str] = Reference(str)
    """Calendar event."""
    start: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Start of the held time."""
    duration: Reference[Self, int] = Reference(int, default=3600000)
    """Length of the held time."""


class PollResponse(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """One participant of a poll: an invitee, a voter, or both."""

    __data_type_name__: ClassVar[str] = "x:PollResponse"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    poll_id: Reference[Self, ID] = Reference(ID)
    """
    Poll the response belongs to.

    It can't be changed once the object is created.
    """
    name: NullReference[Self, str] = NullReference(str, default=None)
    """Name shown to other participants."""
    email: NullReference[Self, str] = NullReference(str, default=None)
    """
    Email address, seen only by organizers. Inviting an address past the organizer's
    daily invitation limit fails with SetError type invitationLimit.
    """
    principal_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Internal account of the participant, when signed in or invited by account.

    It can't be changed once the object is created.
    """
    source: Reference[Self, PollResponseSource | str] = Reference(
        PollResponseSource | str, default=PollResponseSource.INVITED
    )
    """
    How the participant joined.

    It can't be changed once the object is created.
    """
    required: Reference[Self, bool] = Reference(bool, default=True)
    """
    The participant must attend; used by automatic finalizing. Participants who join
    through the open link start as optional.
    """
    locale: NullReference[Self, Locale | str] = NullReference(
        Locale | str, default=None
    )
    """Language of emails to the participant."""
    votes: DictReference[Self, str, PollVote] = DictReference(
        str, PollVote, default=...
    )
    """Answers by option key."""
    availability: NullReference[Self, str] = NullReference(str, default=None)
    """
    Painted availability for grid polls: base64 of two bits per grid cell (none, if need
    be, yes), day by day in the poll time zone.
    """
    availability_revision: Reference[Self, int] = Reference(int, default=0)
    """Poll option revision the painted availability was given for."""
    follow_votes: Reference[Self, bool] = Reference(bool, default=...)
    """Email the participant when others vote or comment."""
    wants_reminders: Reference[Self, bool] = Reference(bool, default=True)
    """Email reminders before voting closes."""
    wants_final: Reference[Self, bool] = Reference(bool, default=True)
    """Email the final time even when not invited."""
    holds: Reference[Self, bool] = Reference(bool, default=...)
    """The participant turned on tentative holds for Yes answers."""
    status: Reference[Self, PollResponseStatus | str] = Reference(
        PollResponseStatus | str, init=False
    )
    """Where the participant stands."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """Account of the poll organizer."""
    invited_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the invitation was sent."""
    opened_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the participant first opened the poll."""
    responded_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the participant first voted."""
    updated_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the response last changed."""
    verified_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the participant confirmed the email address."""
    reminders_sent: Reference[Self, int] = Reference(int, init=False)
    """Reminders sent to the participant."""
    organizer_change: NullReference[Self, PollOrganizerChange] = NullReference(
        PollOrganizerChange, init=False
    )
    """Last change an organizer made to this response."""
    url: NullReference[Self, str] = NullReference(str, init=False)
    """The participant's personal link."""
    generation: Reference[Self, int] = Reference(int, init=False)
    """Edit-link generation; increasing it invalidates links sent earlier."""
    held_events: DictReference[Self, str, PollHold] = DictReference(
        str, PollHold, init=False
    )
    """
    Tentative events in the participant's calendar holding the times they answered Yes
    to.
    """
    my_rights: NullReference[Self, SchedulingRights] = NullReference(
        SchedulingRights, init=False
    )
    """What the caller may do with this record. Computed on every get, never stored."""
    pending_email: NullReference[Self, str] = NullReference(str, init=False)
    """New email address waiting for the participant to confirm it with a code."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
