# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class CalendarScheduling(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures calendar scheduling, iTIP messaging, and HTTP RSVP settings."""

    __data_type_name__: ClassVar[str] = "x:CalendarScheduling"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    itip_max_size: Reference[Self, int] = Reference(int, default=524288)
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
    email_template: NullReference[Self, str] = NullReference(str, default=None)
    """
    Specifies the HTML template used for rendering iMIP invitations.

    Enterprise feature.
    """
    http_rsvp_url: NullReference[Self, str] = NullReference(str, default=None)
    """
    Specifies a custom URL for the HTTP RSVP endpoint, where users can respond to
    calendar invitations.
    """
    http_rsvp_link_expiry: Reference[Self, int] = Reference(int, default=7776000000)
    """
    Sets the expiration duration for HTTP RSVP links, after which they will no longer be
    valid.

    In milliseconds.
    """
    http_rsvp_template: NullReference[Self, str] = NullReference(str, default=None)
    """
    Replaces the built-in HTTP RSVP page. The document is served verbatim and is
    responsible for calling the /api/calendar/rsvp endpoint itself.

    Enterprise feature.
    """
    http_rsvp_enable: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enables the HTTP RSVP feature for calendar invitations, allowing users to respond
    via a web interface.
    """
