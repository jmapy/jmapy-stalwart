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
    BookingTime,
    ConferenceSetting,
    FormAnswer,
    SchedulingRights,
)
from jmapy.capability.stalwart.enums import TimeZone


class BookingAudience(StrEnum):
    ANYONE = "anyone"
    """Anyone with the link."""
    SIGNED_IN = "signedIn"
    """Signed-in accounts of this server."""
    ORGANIZATION = "organization"
    """Signed-in accounts of the same tenant."""


class BookingEmailVerification(StrEnum):
    OFF = "off"
    """No verification."""
    CODE = "code"
    """Six-digit code entered on the page."""
    LINK = "link"
    """Confirmation link in an email."""


class BookingHostRole(StrEnum):
    REQUIRED = "required"
    """Required."""
    OPTIONAL = "optional"
    """Optional."""


class BookingHostStatus(StrEnum):
    PENDING = "pending"
    """Waiting for the host."""
    ACCEPTED = "accepted"
    """Accepted."""
    DECLINED = "declined"
    """Declined."""


class BookingInvitationMode(StrEnum):
    INVITATION = "invitation"
    """Calendar invitation (iMIP)."""
    EMAIL = "email"
    """Confirmation email with an .ics attachment."""


class BookingReasonMode(StrEnum):
    HIDDEN = "hidden"
    """Not asked."""
    OPTIONAL = "optional"
    """Optional."""
    REQUIRED = "required"
    """Required."""


class BookingRecipient(StrEnum):
    BOOKER = "booker"
    """Booker."""
    GUESTS = "guests"
    """Guests."""
    HOSTS = "hosts"
    """Hosts."""


class BookingSection(StrEnum):
    DETAILS = "details"
    """Name and description."""
    DURATIONS = "durations"
    """Durations."""
    AVAILABILITY = "availability"
    """Availability."""
    LOCATIONS = "locations"
    """Locations."""
    FORM = "form"
    """Booking form."""
    CONFIRMATION = "confirmation"
    """Confirmation."""
    CHANGES = "changes"
    """Changes and cancellation."""
    REMINDERS = "reminders"
    """Reminders."""
    RETENTION = "retention"
    """Record retention."""


class BookingVisibility(StrEnum):
    LISTED = "listed"
    """Listed on the profile page."""
    UNLISTED = "unlisted"
    """Reachable only through its link."""


class FormQuestionKind(StrEnum):
    SHORT_TEXT = "shortText"
    """One line of text."""
    LONG_TEXT = "longText"
    """Several lines of text."""
    SINGLE_CHOICE = "singleChoice"
    """One choice (radio buttons)."""
    MULTIPLE_CHOICE = "multipleChoice"
    """Several choices (checkboxes)."""
    DROPDOWN = "dropdown"
    """One choice from a list."""
    CHECKBOX = "checkbox"
    """Yes or no."""
    NUMBER = "number"
    """Number."""
    DATE = "date"
    """Date."""
    PHONE = "phone"
    """Phone number."""
    EMAIL = "email"
    """Email address."""
    URL = "url"
    """Web address."""
    ADDRESS = "address"
    """Postal address."""


type BookingKind = Annotated[
    Annotated[BookingKindOneOnOne, Tag("OneOnOne")]
    | Annotated[BookingKindGroup, Tag("Group")]
    | Annotated[BookingKindCollective, Tag("Collective")]
    | Annotated[BookingKindRoundRobin, Tag("RoundRobin")]
    | Annotated[BookingKindResource, Tag("Resource")],
    BY_TYPE,
]


type BookingLocation = Annotated[
    Annotated[BookingLocationAddress, Tag("InPerson")]
    | Annotated[BookingLocationAttendee, Tag("AttendeeAddress")]
    | Annotated[BookingLocationLabel, Tag("PhoneHostCalls")]
    | Annotated[BookingLocationPhone, Tag("PhoneBookerCalls")]
    | Annotated[BookingLocationVideo, Tag("Video")]
    | Annotated[BookingLocationCustom, Tag("Custom")],
    BY_TYPE,
]


class BookingKindOneOnOne(DataType):
    """
    One-on-one.

    One booker per time; every host attends.
    """

    data_type: Reference[Self, Literal["OneOnOne"]] = Reference(
        Literal["OneOnOne"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class BookingKindGroup(DataType):
    """
    Group.

    Several bookers share a session.
    """

    data_type: Reference[Self, Literal["Group"]] = Reference(
        Literal["Group"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    max_seats: Reference[Self, int] = Reference(int, default=10)
    """Number of bookers per session."""
    show_remaining_seats: Reference[Self, bool] = Reference(bool, default=True)
    """Show how many seats are left."""
    last_seats_threshold: NullReference[Self, int] = NullReference(int, default=None)
    """Only show the remaining seats once this many or fewer are left."""
    show_attendees: Reference[Self, bool] = Reference(bool, default=...)
    """Show the names of people already coming."""


class BookingKindCollective(DataType):
    """
    Collective.

    Every host attends; only times when all are free.
    """

    data_type: Reference[Self, Literal["Collective"]] = Reference(
        Literal["Collective"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class BookingKindRoundRobin(DataType):
    """
    Round robin.

    One of the hosts is assigned.
    """

    data_type: Reference[Self, Literal["RoundRobin"]] = Reference(
        Literal["RoundRobin"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    reschedule_same_host: Reference[Self, bool] = Reference(bool, default=True)
    """Keep the assigned host when the booker reschedules."""


class BookingKindResource(DataType):
    """
    Room or equipment.

    One of the page's rooms or pieces of equipment is booked.
    """

    data_type: Reference[Self, Literal["Resource"]] = Reference(
        Literal["Resource"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    allow_resource_choice: Reference[Self, bool] = Reference(bool, default=True)
    """Let the visitor pick one of the page's resources instead of any free one."""


class BookingHost(DataType):
    account_id: Reference[Self, ID] = Reference(ID)
    """User account of the host."""
    role: Reference[Self, BookingHostRole | str] = Reference(
        BookingHostRole | str, default=BookingHostRole.REQUIRED
    )
    """Whether the host must attend."""
    check_availability: Reference[Self, bool] = Reference(bool, default=True)
    """
    Remove times when this host is busy. Turn off for co-hosts who only receive the
    invitation.
    """
    schedule: NullReference[Self, str] = NullReference(str, default=None)
    """
    Named schedule of the host's profile used for this page. When empty, the host's
    default schedule, then the host's working hours are used.
    """
    status: Reference[Self, BookingHostStatus | str] = Reference(
        BookingHostStatus | str, init=False
    )
    """Whether the host accepted to take part; the host answers from the WebUI."""


class BookingDuration(DataType):
    length: Reference[Self, int] = Reference(int, default=1800000)
    """Length of the meeting."""


class BookingAvailability(DataType):
    schedule: NullReference[Self, str] = NullReference(str, default=None)
    """
    Schedule of the owner's profile. When empty, the profile default schedule is used.
    """
    start_date: NullReference[Self, str] = NullReference(str, default=None)
    """First bookable date."""
    end_date: NullReference[Self, str] = NullReference(str, default=None)
    """Last bookable date."""
    lock_time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """Show times only in this zone, for in-person meetings."""
    target_calendar_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Calendar of the page owner the booked event is created in. When empty, the calendar
    of the booking profile is used. Busy time comes from every calendar included in
    availability.
    """
    book_over_patterns: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Events whose title contains one of these texts do not block slots."""
    buffer_before: NullReference[Self, int] = NullReference(int, default=None)
    """Free time kept before each meeting. When empty, no buffer is kept."""
    buffer_after: NullReference[Self, int] = NullReference(int, default=None)
    """Free time kept after each meeting. When empty, no buffer is kept."""
    minimum_notice: NullReference[Self, int] = NullReference(int, default=14400000)
    """
    How far ahead a meeting must be booked. When empty, meetings can be booked up to the
    current time.
    """
    horizon: NullReference[Self, int] = NullReference(int, default=5184000000)
    """
    How far into the future visitors can book. When empty, the server maximum applies.
    """
    slot_interval: NullReference[Self, int] = NullReference(int, default=None)
    """Spacing of start times. When empty, the meeting length is used."""
    show_preferred_times: Reference[Self, bool] = Reference(bool, default=...)
    """
    Mark free times next to the hosts' existing meetings as preferred, so booked days
    stay compact.
    """
    max_per_day: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum bookings of this page per day."""
    max_per_week: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum bookings of this page per week."""
    max_per_month: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum bookings of this page per month."""


class BookingLocationAddress(DataType):
    """At an address."""

    data_type: Reference[Self, Literal["InPerson"]] = Reference(
        Literal["InPerson"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key: Reference[Self, str] = Reference(str)
    """Stable name of the location, which bookings refer to."""
    address: Reference[Self, str] = Reference(str)
    """Address of the meeting."""
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors. When empty, a default label is used."""
    show_before_booking: Reference[Self, bool] = Reference(bool, default=True)
    """
    Show the address on the page before booking instead of only in the confirmation.
    """


class BookingLocationAttendee(DataType):
    """At the visitor's address."""

    data_type: Reference[Self, Literal["AttendeeAddress"]] = Reference(
        Literal["AttendeeAddress"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key: Reference[Self, str] = Reference(str)
    """Stable name of the location, which bookings refer to."""
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors. When empty, a default label is used."""
    area: NullReference[Self, str] = NullReference(str, default=None)
    """Area served, shown to visitors."""


class BookingLocationLabel(DataType):
    """Phone, host calls the visitor."""

    data_type: Reference[Self, Literal["PhoneHostCalls"]] = Reference(
        Literal["PhoneHostCalls"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key: Reference[Self, str] = Reference(str)
    """Stable name of the location, which bookings refer to."""
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors. When empty, a default label is used."""


class BookingLocationPhone(DataType):
    """Phone, visitor calls the host."""

    data_type: Reference[Self, Literal["PhoneBookerCalls"]] = Reference(
        Literal["PhoneBookerCalls"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key: Reference[Self, str] = Reference(str)
    """Stable name of the location, which bookings refer to."""
    phone: Reference[Self, str] = Reference(str)
    """Number to call."""
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors. When empty, a default label is used."""


class BookingLocationVideo(DataType):
    """Video call."""

    data_type: Reference[Self, Literal["Video"]] = Reference(
        Literal["Video"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key: Reference[Self, str] = Reference(str)
    """Stable name of the location, which bookings refer to."""
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors. When empty, a default label is used."""
    conference: Reference[Self, ConferenceSetting] = Reference(
        ConferenceSetting, default=...
    )
    """Meeting room created for each booking, or a fixed link."""


class BookingLocationCustom(DataType):
    """Other."""

    data_type: Reference[Self, Literal["Custom"]] = Reference(
        Literal["Custom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key: Reference[Self, str] = Reference(str)
    """Stable name of the location, which bookings refer to."""
    text: Reference[Self, str] = Reference(str)
    """Location text."""
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors. When empty, a default label is used."""
    show_before_booking: Reference[Self, bool] = Reference(bool, default=True)
    """Show the text on the page before booking instead of only in the confirmation."""


class BookingChanges(DataType):
    allow_reschedule: Reference[Self, bool] = Reference(bool, default=True)
    """Let the booker reschedule from the manage link."""
    allow_cancel: Reference[Self, bool] = Reference(bool, default=True)
    """Let the booker cancel from the manage link."""
    cancel_reason: Reference[Self, BookingReasonMode | str] = Reference(
        BookingReasonMode | str, default=BookingReasonMode.OPTIONAL
    )
    """Whether the booker gives a reason when cancelling."""
    change_cutoff: NullReference[Self, int] = NullReference(int, default=None)
    """Online changes are no longer possible this long before the start."""


class BookingReminder(DataType):
    key: Reference[Self, str] = Reference(str)
    """
    Stable name of the reminder, which scheduled sends refer to, so reordering or
    editing the list never sends the wrong reminder.
    """
    offset: Reference[Self, int] = Reference(int, default=86400000)
    """How long before the start the reminder is sent."""
    recipients: DictReference[Self, BookingRecipient | str, bool] = DictReference(
        BookingRecipient | str, bool, default=...
    )
    """Who receives it."""
    extra_recipients: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Other addresses that receive it."""
    subject: NullReference[Self, str] = NullReference(str, default=None)
    """Subject. When empty, the default reminder subject is used."""
    message: NullReference[Self, str] = NullReference(str, default=None)
    """Text added to the message."""


class BookingPrivateLink(DataType):
    recipient_name: NullReference[Self, str] = NullReference(str, default=None)
    """Name prefilled on the form."""
    recipient_email: NullReference[Self, str] = NullReference(str, default=None)
    """Email address prefilled on the form."""
    prefill: DictReference[Self, str, FormAnswer] = DictReference(
        str, FormAnswer, default=...
    )
    """Answers prefilled on the form."""
    max_uses: Reference[Self, int] = Reference(int, default=1)
    """Number of bookings the link can make."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """When the link stops working."""
    duration: NullReference[Self, int] = NullReference(int, default=None)
    """Meeting length for this link."""
    message: NullReference[Self, str] = NullReference(str, default=None)
    """Personal message shown on the page."""
    offered_times: DictReference[Self, str, BookingTime] = DictReference(
        str, BookingTime, default=...
    )
    """
    Hand-picked start times, which may fall outside the normal availability. When empty,
    the page availability applies.
    """
    uses: Reference[Self, int] = Reference(int, init=False)
    """Bookings made with the link so far; purging bookings never lowers it."""
    url: NullReference[Self, str] = NullReference(str, init=False)
    """The personal link to send to the recipient."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """When the link was created."""
    generation: Reference[Self, int] = Reference(int, init=False)
    """
    Link generation; increasing it invalidates links sent earlier. Links are also bound
    to the creation time, so a name reused later never revives old links.
    """


class FormQuestion(DataType):
    key: Reference[Self, str] = Reference(str)
    """Stable identifier of the question, used in answers and link parameters."""
    label: Reference[Self, str] = Reference(str)
    """Question text."""
    kind: Reference[Self, FormQuestionKind | str] = Reference(
        FormQuestionKind | str, default=FormQuestionKind.SHORT_TEXT
    )
    """Type of answer."""
    required: Reference[Self, bool] = Reference(bool, default=...)
    """Whether an answer is required."""
    options: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Choices for choice questions."""
    placeholder: NullReference[Self, str] = NullReference(str, default=None)
    """Placeholder text."""
    help: NullReference[Self, str] = NullReference(str, default=None)
    """Help text shown under the question."""
    hosts_only: Reference[Self, bool] = Reference(bool, default=True)
    """Show answers only to hosts and organizers."""


class BookingForm(DataType):
    questions: DictReference[Self, str, FormQuestion] = DictReference(
        str, FormQuestion, default=...
    )
    """
    Questions asked after name and email; the booking page shows required questions
    first.
    """
    allow_note: Reference[Self, bool] = Reference(bool, default=True)
    """Let the visitor add a free-text note."""
    allow_guests: Reference[Self, bool] = Reference(bool, default=True)
    """Let the visitor invite guests."""
    max_guests: Reference[Self, int] = Reference(int, default=5)
    """Maximum number of guests."""
    verify_email: Reference[Self, BookingEmailVerification | str] = Reference(
        BookingEmailVerification | str, default=BookingEmailVerification.OFF
    )
    """Confirm the booker owns the email address before the booking is made."""
    allowed_domains: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    Only accept bookers from these email domains. When empty, every domain is accepted.
    """
    consent_text: NullReference[Self, str] = NullReference(str, default=None)
    """Consent statement the visitor must accept, such as how answers are used."""
    require_terms: Reference[Self, bool] = Reference(bool, default=...)
    """Require accepting the terms and the cancellation policy."""
    cancellation_policy: NullReference[Self, str] = NullReference(str, default=None)
    """Cancellation policy shown before booking."""
    allow_prefill: Reference[Self, bool] = Reference(bool, default=True)
    """Accept name, email and answers from link parameters."""


class BookingExtraLink(DataType):
    label: Reference[Self, str] = Reference(str)
    """Link text."""
    url: Reference[Self, str] = Reference(str)
    """Link address."""


class BookingConfirmation(DataType):
    require_approval: Reference[Self, bool] = Reference(bool, default=...)
    """Hosts confirm each request before it is booked."""
    approval_window: NullReference[Self, int] = NullReference(int, default=None)
    """
    How long hosts have to answer a request before it is released. When empty, the
    server default applies.
    """
    block_while_pending: Reference[Self, bool] = Reference(bool, default=True)
    """Keep the time unavailable to others while a request waits for approval."""
    invitation_mode: Reference[Self, BookingInvitationMode | str] = Reference(
        BookingInvitationMode | str, default=BookingInvitationMode.INVITATION
    )
    """How the booker receives the meeting."""
    reply_to: NullReference[Self, str] = NullReference(str, default=None)
    """Reply-to address of booking emails. When empty, the host address is used."""
    hide_host_email: Reference[Self, bool] = Reference(bool, default=...)
    """
    Do not show the host email address on the booking pages or in booking email bodies,
    and do not use it as the Reply-To of booking emails. Calendar invitations still name
    the host as organizer so that replies reach them.
    """
    links: DictReference[Self, str, BookingExtraLink] = DictReference(
        str, BookingExtraLink, default=...
    )
    """Links shown on the confirmation page and in the confirmation email."""


class BookingPage(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:BookingPage` object.

    A bookable meeting type: what visitors can book, when, where, with whom and under
    which rules.
    """

    __data_type_name__: ClassVar[str] = "x:BookingPage"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Title shown to visitors."""
    slug: Reference[Self, str] = Reference(str)
    """Name used in the page link, unique within the owner's pages."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description shown to visitors."""
    category: NullReference[Self, str] = NullReference(str, default=None)
    """Group heading on team and profile pages, such as Consultations or Workshops."""
    sort_order: Reference[Self, int] = Reference(int, default=0)
    """Position on the profile page (lower values first)."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether visitors can open the page through its public link. A disabled page answers
    as not available; its private links keep working.
    """
    visibility: Reference[Self, BookingVisibility | str] = Reference(
        BookingVisibility | str, default=BookingVisibility.LISTED
    )
    """Whether the page is listed on the profile or reachable only through its link."""
    audience: Reference[Self, BookingAudience | str] = Reference(
        BookingAudience | str, default=BookingAudience.ANYONE
    )
    """Who may open and book the page."""
    internal_note: NullReference[Self, str] = NullReference(str, default=None)
    """Private note for the hosts, never shown to visitors."""
    kind: Reference[Self, BookingKind] = Reference(BookingKind, default=...)
    """How hosts, seats and resources are assigned."""
    hosts: DictReference[Self, str, BookingHost] = DictReference(
        str, BookingHost, default=...
    )
    """
    People taking part, from the owner's tenant. Each host accepts or declines; only
    accepted hosts are offered. When empty, the owner is the only host.
    """
    resource_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """
    Rooms or equipment of the owner's tenant. Only Resource pages use them: one of them
    is booked with each meeting, and times when it is busy are not offered. Other kinds
    of page ignore them.
    """
    durations: DictReference[Self, str, BookingDuration] = DictReference(
        str, BookingDuration, default=...
    )
    """Meeting lengths the visitor can choose from; the first one is preselected."""
    availability: Reference[Self, BookingAvailability] = Reference(
        BookingAvailability, default=...
    )
    """When the page can be booked."""
    locations: DictReference[Self, str, BookingLocation] = DictReference(
        str, BookingLocation, default=...
    )
    """Where the meeting takes place. With more than one, the visitor chooses."""
    form: Reference[Self, BookingForm] = Reference(BookingForm, default=...)
    """What the visitor is asked."""
    confirmation: Reference[Self, BookingConfirmation] = Reference(
        BookingConfirmation, default=...
    )
    """Approval and what happens after booking."""
    changes: Reference[Self, BookingChanges] = Reference(BookingChanges, default=...)
    """Self-service rescheduling and cancellation."""
    reminders: DictReference[Self, str, BookingReminder] = DictReference(
        str, BookingReminder, default=...
    )
    """Reminders sent before each meeting."""
    private_links: DictReference[Self, str, BookingPrivateLink] = DictReference(
        str, BookingPrivateLink, default=...
    )
    """Single-use and offered-times links, keyed by a short name."""
    retention: NullReference[Self, int] = NullReference(int, default=None)
    """
    Keep booking records of this page for a shorter time than the server retention
    period.
    """
    is_template: Reference[Self, bool] = Reference(bool, default=...)
    """
    Use this page as a managed template copied to the assigned accounts. Needs the
    manage templates permission. Private links are never copied.
    """
    assigned_account_ids: DictReference[Self, ID, bool] = DictReference(
        ID, bool, default=...
    )
    """
    User and group accounts of the owner's tenant that receive a managed copy of this
    template. Copies start disabled until the assignee enables them.
    """
    locked_sections: DictReference[Self, BookingSection | str, bool] = DictReference(
        BookingSection | str, bool, default=...
    )
    """Template sections that managed copies cannot change; they follow the template."""
    host_reply: NullReference[Self, BookingHostStatus | str] = NullReference(
        BookingHostStatus | str, default=None
    )
    """
    Answer of the signed-in host to the invitation to host this page; never stored.
    """
    url: NullReference[Self, str] = NullReference(str, init=False)
    """Public link of the page."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """
    Account that owns the page: a user or a group (team page). Resources are booked
    through resourceIds instead.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """When the page was created."""
    host_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, init=False)
    """Accounts listed in hosts."""
    template_id: NullReference[Self, str] = NullReference(str, init=False)
    """
    Template this page was copied from; the template may belong to another account.
    """
    effective_time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, init=False
    )
    """
    Time zone the server uses to compute the page's times: the schedule or working hours
    zone of the owner when the owner takes part, else of its first host or resource, or
    else the owner's.
    """
    my_rights: NullReference[Self, SchedulingRights] = NullReference(
        SchedulingRights, init=False
    )
    """What the caller may do with this record. Computed on every get, never stored."""
    schedule_names: DictReference[Self, str, bool] = DictReference(
        str, bool, init=False
    )
    """
    Names of the owner's profile schedules this page can use. Returned only when
    requested.
    """

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
