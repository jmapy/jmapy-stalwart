# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from enum import StrEnum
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


class MetadataDataType(StrEnum):
    EMAIL = "Email"
    """Email."""
    MAILBOX = "Mailbox"
    """Mailbox."""
    SIEVE_SCRIPT = "SieveScript"
    """Sieve Script."""
    CALENDAR = "Calendar"
    """Calendar."""
    CALENDAR_EVENT = "CalendarEvent"
    """Calendar Event."""
    ADDRESS_BOOK = "AddressBook"
    """Address Book."""
    CONTACT_CARD = "ContactCard"
    """Contact Card."""
    FILE_NODE = "FileNode"
    """File Node."""


class Metadata(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Metadata` object.

    Configures object metadata: JMAP metadata, WebDAV dead properties and IMAP
    annotations.
    """

    __data_type_name__: ClassVar[str] = "x:Metadata"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_types: DictReference[Self, MetadataDataType | str, bool] = DictReference(
        MetadataDataType | str, bool, default=...
    )
    """JMAP data types that support the metadata and privateMetadata properties."""
    vendor_namespaces: Reference[Self, bool] = Reference(bool, default=True)
    """Whether JMAP clients may store metadata under vendor (domain name) namespaces."""
    private_metadata: Reference[Self, bool] = Reference(bool, default=True)
    """Whether users may store private metadata that only they can see."""
    max_depth: NullReference[Self, int] = NullReference(int, default=8)
    """
    Maximum nesting depth of a JMAP metadata namespace value. Leave empty for no limit.
    """
    max_query_scan: Reference[Self, int] = Reference(int, default=50000)
    """
    Maximum number of annotated objects a JMAP query scans to evaluate a metadata text
    condition. Queries above this limit reject text conditions.
    """
    max_entry_size: Reference[Self, int] = Reference(int, default=8192)
    """
    Maximum size of a single entry: a JMAP namespace value, a WebDAV dead property or an
    IMAP annotation.

    In bytes.
    """
    max_size: Reference[Self, int] = Reference(int, default=65536)
    """
    Maximum size of the shared metadata of an object.

    In bytes.
    """
    max_private_size: Reference[Self, int] = Reference(int, default=16384)
    """
    Maximum size of the private metadata a user stores on an object.

    In bytes.
    """
    max_entries: Reference[Self, int] = Reference(int, default=128)
    """Maximum number of entries in the metadata of an object."""
    imap_server_comment: NullReference[Self, str] = NullReference(str, default=None)
    """Comment returned to IMAP clients as the /shared/comment server annotation."""
    imap_server_admin: NullReference[Self, str] = NullReference(str, default=None)
    """
    URI for contacting the server administrator (for example
    mailto:postmaster@example.org), returned to IMAP clients as the /shared/admin server
    annotation.
    """
