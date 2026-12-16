# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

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
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import (
    ConferenceRoom,
    ConferenceSetting,
    SchedulingRights,
)
from jmapy.capability.stalwart.enums import (
    Locale,
    PollEditPolicy,
    PollEmailMode,
    PollNotifyMode,
    PollParticipation,
    TimeZone,
)


class PollActivityAction(StrEnum):
    CREATED = "created"
    """Poll created."""
    OPTION_ADDED = "optionAdded"
    """Option added."""
    OPTION_CHANGED = "optionChanged"
    """Option changed."""
    OPTION_REMOVED = "optionRemoved"
    """Option removed."""
    SETTINGS_CHANGED = "settingsChanged"
    """Settings changed."""
    INVITED = "invited"
    """Participants invited."""
    REMINDED = "reminded"
    """Reminder sent."""
    RESPONSE_DELETED = "responseDeleted"
    """Response deleted."""
    CLOSED = "closed"
    """Voting closed."""
    REOPENED = "reopened"
    """Voting reopened."""
    FINALIZED = "finalized"
    """Time chosen."""
    CANCELLED = "cancelled"
    """Poll cancelled."""


class PollAutoFinalize(StrEnum):
    OFF = "off"
    """Never; an organizer chooses the time."""
    ALL_RESPONDED = "allResponded"
    """Once every invited participant has answered."""
    AT_DEADLINE = "atDeadline"
    """At the deadline, which must be set."""


class PollCloseReason(StrEnum):
    MANUAL = "manual"
    """Closed by an organizer."""
    DEADLINE = "deadline"
    """Deadline passed."""
    PAST = "past"
    """Every proposed time passed."""
    CONSENSUS = "consensus"
    """Finalized automatically on consensus."""


class PollStatus(StrEnum):
    OPEN = "open"
    """
    Open.

    Open for voting.
    """
    CLOSED = "closed"
    """
    Closed.

    Voting closed, no time chosen.
    """
    SCHEDULED = "scheduled"
    """
    Scheduled.

    Time chosen and invitations sent.
    """
    CANCELLED = "cancelled"
    """Cancelled."""
    ARCHIVED = "archived"
    """
    Archived.

    Meeting took place, read-only until deletion.
    """


type PollKind = Annotated[
    Annotated[PollOptions, Tag("Times")] | Annotated[PollGrid, Tag("Grid")],
    BY_TYPE,
]


type PollOptionTime = Annotated[
    Annotated[PollOptionSlot, Tag("Slot")] | Annotated[PollOptionDate, Tag("AllDay")],
    BY_TYPE,
]


class PollGrid(DataType):
    """Availability grid."""

    data_type: Reference[Self, Literal["Grid"]] = Reference(
        Literal["Grid"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    start_date: Reference[Self, str] = Reference(str)
    """First day of the grid."""
    end_date: Reference[Self, str] = Reference(str)
    """Last day of the grid."""
    day_start: Reference[Self, str] = Reference(str, default="09:00")
    """First time of each day."""
    day_end: Reference[Self, str] = Reference(str, default="17:00")
    """Last time of each day."""
    cell_duration: Reference[Self, int] = Reference(int, default=900000)
    """Length of each cell participants paint."""
    meeting_duration: NullReference[Self, int] = NullReference(int, default=None)
    """Length of the meeting, used to suggest the best windows."""


class PollFinal(DataType):
    option: NullReference[Self, str] = NullReference(str, default=None)
    """
    Key of the chosen option; empty for availability grids, where start and duration are
    required.
    """
    start: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """Start of the meeting, for grid polls or to override the option time."""
    duration: NullReference[Self, int] = NullReference(int, default=None)
    """Length of the meeting, for grid polls or to override the option length."""
    invitee_ids: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Responses of the participants invited to the meeting."""
    optional_invitee_ids: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Responses of the invitees marked as optional."""
    extra_invitees: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Other people invited who did not vote."""
    preset_rsvp: Reference[Self, bool] = Reference(bool, default=True)
    """
    Set invitees' answers from their votes: Yes becomes Accepted, If need be becomes
    Tentative.
    """
    notify_others: Reference[Self, bool] = Reference(bool, default=True)
    """Tell participants who are not invited that the poll is closed."""
    message: NullReference[Self, str] = NullReference(str, default=None)
    """Message to participants."""
    calendar_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Calendar the event is created in. When empty, the organizer's default calendar is
    used.
    """
    conference: NullReference[Self, ConferenceRoom] = NullReference(
        ConferenceRoom, init=False
    )
    """Video room of the meeting."""
    event_id: NullReference[Self, str] = NullReference(str, init=False)
    """Calendar event created for the meeting."""
    event_uid: NullReference[Self, str] = NullReference(str, init=False)
    """iCalendar UID of the meeting event."""
    automatic: Reference[Self, bool] = Reference(bool, init=False)
    """The poll was finalized automatically on consensus."""
    finalized_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the poll was finalized."""


class PollComment(DataType):
    author: Reference[Self, str] = Reference(str)
    """Name shown with the comment."""
    text: Reference[Self, str] = Reference(str)
    """Comment text."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When it was written."""
    response_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Response of the participant who wrote it; deleting the response deletes the comment.
    """
    author_account_id: NullReference[Self, str] = NullReference(str, default=None)
    """Account of the organizer or internal user who wrote it."""


class PollActivity(DataType):
    at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When it happened."""
    account_id: NullReference[Self, str] = NullReference(str, default=None)
    """Organizer who made the change."""
    action: Reference[Self, PollActivityAction | str] = Reference(
        PollActivityAction | str, default=...
    )
    """What changed."""
    note: NullReference[Self, str] = NullReference(str, default=None)
    """Details."""


class PollOptionSlot(DataType):
    """Start and duration."""

    data_type: Reference[Self, Literal["Slot"]] = Reference(
        Literal["Slot"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    start: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Start of the option."""
    duration: Reference[Self, int] = Reference(int, default=3600000)
    """Length of the option."""


class PollOptionDate(DataType):
    """All day."""

    data_type: Reference[Self, Literal["AllDay"]] = Reference(
        Literal["AllDay"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    date: Reference[Self, str] = Reference(str)
    """Date of the option."""


class PollOption(DataType):
    when: Reference[Self, PollOptionTime] = Reference(PollOptionTime, default=...)
    """Time of the option."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Details shown under the option."""
    location: NullReference[Self, str] = NullReference(str, default=None)
    """Where this option takes place, when it differs from the poll."""
    revision: Reference[Self, int] = Reference(int, init=False)
    """Poll option revision of the last change to the time."""


class PollOptions(DataType):
    """Proposed times."""

    data_type: Reference[Self, Literal["Times"]] = Reference(
        Literal["Times"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    options: DictReference[Self, str, PollOption] = DictReference(
        str, PollOption, default=...
    )
    """Times proposed to participants, who answer each one."""


class Poll(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Poll` object.

    A group poll: proposed times or an availability grid, voted on through a public link
    or by invited participants.
    """

    __data_type_name__: ClassVar[str] = "x:Poll"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    title: Reference[Self, str] = Reference(str)
    """Title shown to participants."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description shown to participants."""
    location: NullReference[Self, str] = NullReference(str, default=None)
    """Where the meeting takes place."""
    conference: NullReference[Self, ConferenceSetting] = NullReference(
        ConferenceSetting, default=None
    )
    """
    Video room announced to participants and added when the poll is finalized. When
    empty, there is no video room.
    """
    slug: NullReference[Self, str] = NullReference(str, default=None)
    """
    Readable name used in the poll link instead of the random identifier, unique within
    the domain. Anyone who guesses it can open the poll.
    """
    co_host_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """Accounts of the organizer's tenant that manage the poll with the organizer."""
    language: NullReference[Self, Locale | str] = NullReference(
        Locale | str, default=None
    )
    """Language of poll emails when the recipient's language is unknown."""
    kind: Reference[Self, PollKind] = Reference(PollKind, default=...)
    """What participants answer."""
    participation: Reference[Self, PollParticipation | str] = Reference(
        PollParticipation | str, default=PollParticipation.OPEN_LINK
    )
    """Who can vote."""
    voter_email: Reference[Self, PollEmailMode | str] = Reference(
        PollEmailMode | str, default=PollEmailMode.OPTIONAL
    )
    """
    Whether voters give an email address. Turning it off does not make the poll
    anonymous: voter names are still shown to the organizer and to other voters.
    """
    verify_email: Reference[Self, bool] = Reference(bool, default=...)
    """Confirm voters' email addresses with a code before their vote counts."""
    edit_policy: Reference[Self, PollEditPolicy | str] = Reference(
        PollEditPolicy | str, default=PollEditPolicy.OWN
    )
    """Which responses a voter may change."""
    max_participants: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of responses. When empty, the server limit applies."""
    allow_if_need_be: Reference[Self, bool] = Reference(bool, default=True)
    """Let participants answer If need be, besides Yes and No."""
    blank_is_no: Reference[Self, bool] = Reference(bool, default=True)
    """Count unanswered options as No."""
    max_votes_per_voter: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of Yes answers per voter."""
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """
    Time zone the poll times are defined in. When empty, the organizer's time zone is
    used.
    """
    lock_time_zone: Reference[Self, bool] = Reference(bool, default=...)
    """Show times only in the poll time zone, as wall-clock times."""
    deadline: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """When voting closes."""
    auto_close_past: Reference[Self, bool] = Reference(bool, default=True)
    """Close voting once every proposed time has passed."""
    auto_finalize: Reference[Self, PollAutoFinalize | str] = Reference(
        PollAutoFinalize | str, default=PollAutoFinalize.OFF
    )
    """
    When the earliest time every required participant answered Yes to is chosen
    automatically and the invitations are sent.
    """
    allow_comments: Reference[Self, bool] = Reference(bool, default=...)
    """Let participants comment."""
    tentative_holds: Reference[Self, bool] = Reference(bool, default=...)
    """
    Let internal voters hold the times they answer Yes to as tentative events in their
    calendars.
    """
    reminder_before: NullReference[Self, int] = NullReference(int, default=None)
    """
    Remind participants who have not voted this long before the deadline. When empty, no
    automatic reminder is sent.
    """
    notify_votes: Reference[Self, PollNotifyMode | str] = Reference(
        PollNotifyMode | str, default=PollNotifyMode.EACH
    )
    """How organizers are told about new and changed votes."""
    notify_comments: Reference[Self, bool] = Reference(bool, default=...)
    """Tell organizers about new comments."""
    status: Reference[Self, PollStatus | str] = Reference(
        PollStatus | str, default=PollStatus.OPEN
    )
    """
    Where the poll stands. Organizers close, reopen or cancel the poll by changing it. A
    refused change fails with SetError type pollFinalizing (invitations are still being
    sent), pollOutcomeChanged (reopening would clear the outcome), pollDeadlinePassed
    (the deadline is over) or invitationLimit (the daily invitation limit is reached).
    """
    status_message: NullReference[Self, str] = NullReference(str, default=None)
    """Message to participants given when closing or cancelling."""
    outcome: NullReference[Self, PollFinal] = NullReference(PollFinal, default=None)
    """
    Chosen option and invitation details. Setting it finalizes the poll and sends the
    invitations. A refused change fails with SetError type pollChoicePassed (the chosen
    time has passed), pollFinalizing (invitations are still being sent),
    pollOutcomeChanged (the outcome would be cleared), pollDeadlinePassed or
    invitationLimit (the daily invitation limit is reached).
    """
    retention: NullReference[Self, int] = NullReference(int, default=None)
    """Delete the poll sooner than the server retention period."""
    remind: Reference[Self, bool] = Reference(bool, default=...)
    """
    Remind every participant who has not voted; never stored. A refused reminder fails
    with SetError type pollNotOpen (the poll is not open), pollReminderTooSoon (everyone
    was invited or reminded less than an hour ago), pollAllAnswered (everyone has voted)
    or pollMailDisabled (poll emails cannot be sent for the domain).
    """
    link_id: Reference[Self, str] = Reference(str, init=False)
    """Random identifier used in the public poll link."""
    url: NullReference[Self, str] = NullReference(str, init=False)
    """Public link of the poll."""
    domain_id: Reference[Self, ID] = Reference(ID, init=False)
    """Domain of the organizer, which scopes the custom link name."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """Account of the organizer."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """When the poll was created."""
    close_reason: NullReference[Self, PollCloseReason | str] = NullReference(
        PollCloseReason | str, init=False
    )
    """Why voting closed."""
    closed_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When voting closed."""
    comments: DictReference[Self, str, PollComment] = DictReference(
        str, PollComment, init=False
    )
    """Comments, oldest first; the oldest are dropped beyond the limit."""
    activity: DictReference[Self, str, PollActivity] = DictReference(
        str, PollActivity, init=False
    )
    """Changes made by organizers, oldest first."""
    option_revision: Reference[Self, int] = Reference(int, init=False)
    """
    Counter increased on every option or grid change; options carry the value of their
    last change, so answers given to an older revision are asked again.
    """
    purge_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When retention deletes the poll and its responses and comments."""
    effective_time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, init=False
    )
    """
    Time zone the server uses for the poll times: the poll time zone, or else the
    organizer's.
    """
    my_rights: NullReference[Self, SchedulingRights] = NullReference(
        SchedulingRights, init=False
    )
    """What the caller may do with this record. Computed on every get, never stored."""
    reminded_count: NullReference[Self, int] = NullReference(int, init=False)
    """
    Number of participants reminded by the update that set remind. Returned only in the
    response to that update, never stored.
    """

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
