# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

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
    HEADERS = "headers"
    """Email Headers."""


class Search(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Search` object.

    Configures full-text search indexing for emails, calendars, contacts, files, and
    tracing.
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
    max_concurrent_index_tasks: Reference[Self, int] = Reference(int, default=5)
    """Maximum number of indexing tasks that run at the same time."""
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
    index_files: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enable full-text search indexing for file storage content (file names are always
    searchable).
    """
    max_extract_document_size: Reference[Self, int] = Reference(int, default=67108864)
    """
    Maximum size in bytes of a document (file or email attachment) from which text is
    extracted for indexing.
    """
    max_extract_text_size: Reference[Self, int] = Reference(int, default=4194304)
    """Maximum amount of text in bytes extracted from a single document for indexing."""
    max_extract_decompressed_size: Reference[Self, int] = Reference(
        int, default=268435456
    )
    """
    Maximum number of bytes decompressed while extracting text from a single document.
    """
    max_extract_part_size: Reference[Self, int] = Reference(int, default=67108864)
    """
    Maximum decompressed size in bytes of a single part (XML part, EPUB chapter or PDF
    stream) inside a document.
    """
    max_extract_parts: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum number of parts (XML parts, slides, sheets or chapters) read from a single
    document.
    """
    max_extract_archive_entries: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum number of ZIP entries accepted in an Office, OpenDocument or EPUB file.
    """
    max_extract_pdf_objects: Reference[Self, int] = Reference(int, default=1048576)
    """Maximum number of objects in a PDF cross-reference table."""
    max_extract_rtf_depth: Reference[Self, int] = Reference(int, default=256)
    """Maximum group nesting depth of an RTF document."""
    index_telemetry: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enable full-text search indexing for tracing data.

    Enterprise feature.
    """
