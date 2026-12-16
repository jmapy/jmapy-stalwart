# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, DictReference, GettableData, Reference, SettableData

from jmapy.capability.stalwart.enums import Locale


class SearchCalendarField(StrEnum):
    TITLE = "title"
    """Event Title."""
    DESCRIPTION = "description"
    """Event Description."""
    LOCATION = "location"
    """Event Location."""
    OWNER = "owner"
    """Event Owner."""
    ATTENDEE = "attendee"
    """Event Attendee."""
    START = "start"
    """Event Start Date."""
    UID = "uid"
    """Event UID."""


class SearchContactField(StrEnum):
    MEMBER = "member"
    """Group Member."""
    KIND = "kind"
    """Contact Kind."""
    NAME = "name"
    """Contact Name."""
    NICKNAME = "nickname"
    """Contact Nickname."""
    ORGANIZATION = "organization"
    """Contact Organization."""
    EMAIL = "email"
    """Contact Email."""
    PHONE = "phone"
    """Contact Phone."""
    ONLINE_SERVICE = "onlineService"
    """Contact Online Service."""
    ADDRESS = "address"
    """Contact Address."""
    NOTE = "note"
    """Contact Note."""
    UID = "uid"
    """Contact UID."""


class SearchEmailField(StrEnum):
    FROM = "from"
    """From Address."""
    TO = "to"
    """To Address."""
    CC = "cc"
    """Cc Address."""
    BCC = "bcc"
    """Bcc Address."""
    SUBJECT = "subject"
    """Subject."""
    BODY = "body"
    """Body Content."""
    ATTACHMENT = "attachment"
    """Attachment Content."""
    RECEIVED_AT = "receivedAt"
    """Received Date."""
    SENT_AT = "sentAt"
    """Sent Date."""
    SIZE = "size"
    """Message Size."""
    HAS_ATTACHMENT = "hasAttachment"
    """Has Attachment."""
    HEADERS = "headers"
    """Email Headers."""


class SearchTracingField(StrEnum):
    EVENT_TYPE = "eventType"
    """Event Type."""
    QUEUE_ID = "queueId"
    """Queue ID."""
    KEYWORDS = "keywords"
    """Keywords."""


class Search(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Search` object.

    Configures full-text search indexing for emails, calendars, contacts, and tracing.
    """

    __data_type_name__: ClassVar[str] = "x:Search"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    default_language: Reference[Self, Locale | str] = Reference(
        Locale | str, default=Locale.EN_US
    )
    """Default language to use when language detection is not possible."""
    supported_languages: DictReference[Self, Locale | str, bool] = DictReference(
        Locale | str, bool, default=...
    )
    """List of languages to enable for full-text search."""
    index_batch_size: Reference[Self, int] = Reference(int, default=100)
    """Number of items to process in each batch during indexing operations."""
    index_email: Reference[Self, bool] = Reference(bool, default=True)
    """Enable full-text search indexing for email content and metadata."""
    index_email_fields: DictReference[Self, SearchEmailField | str, bool] = (
        DictReference(SearchEmailField | str, bool, default=...)
    )
    """List of email fields to index."""
    index_calendar: Reference[Self, bool] = Reference(bool, default=True)
    """Enable full-text search indexing for calendar data."""
    index_calendar_fields: DictReference[Self, SearchCalendarField | str, bool] = (
        DictReference(SearchCalendarField | str, bool, default=...)
    )
    """List of calendar fields to index."""
    index_contacts: Reference[Self, bool] = Reference(bool, default=True)
    """Enable full-text search indexing for contacts data."""
    index_contact_fields: DictReference[Self, SearchContactField | str, bool] = (
        DictReference(SearchContactField | str, bool, default=...)
    )
    """List of contact fields to index."""
    index_telemetry: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enable full-text search indexing for tracing data.

    Enterprise feature.
    """
    index_tracing_fields: DictReference[Self, SearchTracingField | str, bool] = (
        DictReference(SearchTracingField | str, bool, default=...)
    )
    """
    List of tracing fields to index.

    Enterprise feature.
    """
