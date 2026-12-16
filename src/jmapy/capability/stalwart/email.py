# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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


class CompressionAlgo(StrEnum):
    LZ4 = "lz4"
    """LZ4."""
    NONE = "none"
    """None."""


class SpecialUse(StrEnum):
    INBOX = "inbox"
    """Inbox."""
    TRASH = "trash"
    """Trash."""
    JUNK = "junk"
    """Junk."""
    DRAFTS = "drafts"
    """Drafts."""
    ARCHIVE = "archive"
    """Archive."""
    SENT = "sent"
    """Sent."""
    SHARED = "shared"
    """Shared Folders."""
    IMPORTANT = "important"
    """Important."""
    MEMOS = "memos"
    """Memos."""
    SCHEDULED = "scheduled"
    """Scheduled."""
    SNOOZED = "snoozed"
    """Snoozed."""


class EmailFolder(DataType):
    name: Reference[Self, str] = Reference(str)
    """Default name for the folder."""
    create: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to create the folder automatically."""
    subscribe: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to subscribe to the folder automatically."""
    aliases: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of folder aliases."""


class Email(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Email` object.

    Configures email message limits, encryption, compression, and default folder
    settings.
    """

    __data_type_name__: ClassVar[str] = "x:Email"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    compression_algorithm: Reference[Self, CompressionAlgo | str] = Reference(
        CompressionAlgo | str, default=CompressionAlgo.LZ4
    )
    """Algorithm to use to compress e-mail data."""
    default_folders: DictReference[Self, SpecialUse | str, EmailFolder] = DictReference(
        SpecialUse | str, EmailFolder, default=...
    )
    """Default special-use folders to create for new users."""
    encrypt_at_rest: Reference[Self, bool] = Reference(bool, default=True)
    """Allow users to configure encryption at rest for their data."""
    encrypt_on_append: Reference[Self, bool] = Reference(bool, default=...)
    """Encrypt messages that are manually appended by the user using JMAP or IMAP."""
    max_attachment_size: Reference[Self, int] = Reference(int, default=50000000)
    """
    Specifies the maximum size for an email attachment.

    In bytes.
    """
    max_identities: NullReference[Self, int] = NullReference(int, default=20)
    """The default maximum number of identities a user can create."""
    max_mailbox_depth: Reference[Self, int] = Reference(int, default=10)
    """Restricts the maximum depth of nested mailboxes a user can create."""
    max_mailbox_name_length: Reference[Self, int] = Reference(int, default=255)
    """Establishes the maximum length of a mailbox name."""
    max_mailboxes: NullReference[Self, int] = NullReference(int, default=250)
    """The default maximum number of mailboxes a user can create."""
    max_masked_addresses: NullReference[Self, int] = NullReference(int, default=5)
    """
    The default maximum number of masked email addresses a user can create.

    Enterprise feature.
    """
    max_message_size: Reference[Self, int] = Reference(int, default=75000000)
    """
    Determines the maximum size for an email message.

    In bytes.
    """
    max_messages: NullReference[Self, int] = NullReference(int, default=None)
    """The default maximum number of emails a user can create."""
    max_public_keys: NullReference[Self, int] = NullReference(int, default=5)
    """
    The default maximum number of encryption-at-rest public keys a user can create.
    """
    max_submissions: NullReference[Self, int] = NullReference(int, default=500)
    """The default maximum number of email submissions a user can create."""
