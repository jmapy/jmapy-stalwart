# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.common import Rate, SecretTextOptional


class CaptchaMode(StrEnum):
    ADAPTIVE = "adaptive"
    """After unusual traffic from an address, and before writes."""
    ALWAYS = "always"
    """Before every write."""
    DISABLED = "disabled"
    """Never."""


class CalendarScheduling(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures calendar scheduling, iTIP messaging, and HTTP RSVP settings."""

    __data_type_name__: ClassVar[str] = "x:CalendarScheduling"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    max_itip_size: Reference[Self, int] = Reference(int, default=524288)
    """
    Sets the maximum iCalendar object size for incoming iTIP messages.

    In bytes.
    """
    auto_add_invitations: Reference[Self, bool] = Reference(bool, default=...)
    """Automatically adds incoming invitations to the user's calendar."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enables the scheduling features for calendar events, allowing users to send and
    receive invitations.
    """
    max_recipients: Reference[Self, int] = Reference(int, default=100)
    """Sets the maximum number of recipients for outbound iTIP messages."""
    http_rsvp_link_expiry: Reference[Self, int] = Reference(int, default=7776000000)
    """
    Sets the expiration duration for HTTP RSVP links, after which they will no longer be
    valid.

    In milliseconds.
    """
    http_rsvp_enable: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enables the HTTP RSVP feature for calendar invitations, allowing users to respond
    via a web interface.
    """
    booking_approval_window: Reference[Self, int] = Reference(int, default=86400000)
    """Default time hosts have to answer a request that needs approval."""
    booking_code_attempts: Reference[Self, int] = Reference(int, default=3)
    """Wrong verification codes accepted before a new code is needed."""
    booking_code_expiry: Reference[Self, int] = Reference(int, default=600000)
    """How long an email verification code stays valid."""
    booking_enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enables public booking pages."""
    booking_from_local_part: Reference[Self, str] = Reference(str, default="bookings")
    """
    Local part of the sender address of booking emails, combined with the domain of the
    booking profile.
    """
    booking_from_name: NullReference[Self, str] = NullReference(str, default=None)
    """
    Sender name of booking emails. When empty, the brand display name, then the host
    name is used.
    """
    booking_hold_duration: Reference[Self, int] = Reference(int, default=600000)
    """How long a chosen time is held while the visitor fills in the form."""
    booking_link_expiry: Reference[Self, int] = Reference(int, default=86400000)
    """
    How long an email confirmation link stays valid. Unconfirmed requests then expire;
    their record is kept for the retention period, or deleted when the page already
    keeps many expired records.
    """
    booking_max_guests: Reference[Self, int] = Reference(int, default=10)
    """Maximum guests a booker may invite."""
    booking_max_horizon: Reference[Self, int] = Reference(int, default=31536000000)
    """How far into the future any booking page can be booked."""
    booking_max_questions: Reference[Self, int] = Reference(int, default=20)
    """Maximum questions on a booking form."""
    booking_max_seats: Reference[Self, int] = Reference(int, default=1000)
    """Maximum seats of a group session."""
    booking_max_slot_range: Reference[Self, int] = Reference(int, default=3628800000)
    """Longest period of open times returned by one request."""
    booking_reschedule_request_expiry: Reference[Self, int] = Reference(
        int, default=259200000
    )
    """
    How long a booker has to pick a new time after the host asks to reschedule, and
    never past the original start. The booking is then cancelled on the host's behalf.
    """
    booking_slug_grace_period: Reference[Self, int] = Reference(int, default=7776000000)
    """How long an old profile link name keeps redirecting after it is changed."""
    captcha_difficulty: Reference[Self, int] = Reference(int, default=18)
    """Difficulty of the proof-of-work check, in leading zero bits."""
    captcha_mode: Reference[Self, CaptchaMode | str] = Reference(
        CaptchaMode | str, default=CaptchaMode.ADAPTIVE
    )
    """When visitors must solve a proof-of-work check."""
    default_video_provider_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Video provider used when a booking page or poll asks for the default video room and
    neither the account nor its tenant sets a usable one (enabled and available to the
    account).
    """
    page_write_rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum bookings, votes and comments per booking page or poll."""
    poll_code_attempts: Reference[Self, int] = Reference(int, default=3)
    """Wrong verification codes accepted before a new code is needed."""
    poll_code_expiry: Reference[Self, int] = Reference(int, default=900000)
    """How long a voter verification code stays valid."""
    poll_enable: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enables group polls. When off, the public poll pages are not available and new polls
    and invitations are refused; existing polls stay manageable.
    """
    poll_follow_interval: Reference[Self, int] = Reference(int, default=3600000)
    """
    Minimum time between update emails to a participant following a poll, and between
    vote digests to organizers.
    """
    poll_from_local_part: Reference[Self, str] = Reference(str, default="polls")
    """
    Local part of the sender address of poll emails, combined with the organizer's
    domain.
    """
    poll_from_name: NullReference[Self, str] = NullReference(str, default=None)
    """
    Sender name of poll emails. When empty, the brand display name, then the organizer
    name is used.
    """
    poll_max_comments: Reference[Self, int] = Reference(int, default=50)
    """Maximum comments per poll; the oldest are dropped beyond it."""
    poll_max_grid_range: Reference[Self, int] = Reference(int, default=2678400000)
    """Longest date range of an availability grid, at most 62 days."""
    poll_max_invitations_per_day: Reference[Self, int] = Reference(int, default=100)
    """Maximum poll invitations an account can send per day."""
    poll_max_invitations_per_poll: Reference[Self, int] = Reference(int, default=200)
    """Maximum invitations per poll."""
    poll_max_options: Reference[Self, int] = Reference(int, default=100)
    """Maximum options per poll."""
    poll_max_participants: Reference[Self, int] = Reference(int, default=1000)
    """Maximum responses per poll."""
    poll_pending_vote_expiry: Reference[Self, int] = Reference(int, default=86400000)
    """How long a vote waiting for email confirmation is kept."""
    public_link_key: Reference[Self, SecretTextOptional] = Reference(
        SecretTextOptional, default=...
    )
    """
    Key that signs and encrypts the links of booking, poll and RSVP pages, generated at
    first start. Changing it invalidates every link already sent.
    """
    public_url: NullReference[Self, str] = NullReference(str, default=None)
    """
    Base URL of the public booking, poll and RSVP pages, and of the links in their
    emails. When empty, the default hostname is used.
    """
    read_rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum page and open-time requests per IP address."""
    write_rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Maximum bookings, votes, comments and reports per IP address."""
