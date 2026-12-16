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

from jmapy.capability.stalwart.common import Expression


class SieveCapability(StrEnum):
    ENVELOPE = "envelope"
    """Envelope Test."""
    ENVELOPE_DSN = "envelope-dsn"
    """Envelope DSN (Delivery Status Notification)."""
    ENVELOPE_DELIVERBY = "envelope-deliverby"
    """Envelope Deliver-By."""
    FILEINTO = "fileinto"
    """File Into Mailbox."""
    ENCODED_CHARACTER = "encoded-character"
    """Encoded Character Support."""
    COMPARATOR_ELBONIA = "comparator-elbonia"
    """Elbonia Comparator."""
    COMPARATOR_I_OCTET = "comparator-i;octet"
    """Octet Comparator."""
    COMPARATOR_I_ASCII_CASEMAP = "comparator-i;ascii-casemap"
    """ASCII Case Map Comparator."""
    COMPARATOR_I_ASCII_NUMERIC = "comparator-i;ascii-numeric"
    """ASCII Numeric Comparator."""
    BODY = "body"
    """Body Test."""
    CONVERT = "convert"
    """Message Conversion."""
    COPY = "copy"
    """Copying Without Side Effects."""
    RELATIONAL = "relational"
    """Relational Tests."""
    DATE = "date"
    """Date Tests."""
    INDEX = "index"
    """Header Index."""
    DUPLICATE = "duplicate"
    """Duplicate Delivery Detection."""
    VARIABLES = "variables"
    """Variables."""
    EDITHEADER = "editheader"
    """Edit Header."""
    FOREVERYPART = "foreverypart"
    """For Every MIME Part."""
    MIME = "mime"
    """MIME Part Tests."""
    REPLACE = "replace"
    """MIME Part Replacement."""
    ENCLOSE = "enclose"
    """MIME Part Enclosure."""
    EXTRACTTEXT = "extracttext"
    """Extract Text from MIME Parts."""
    ENOTIFY = "enotify"
    """Email Notifications."""
    REDIRECT_DSN = "redirect-dsn"
    """Redirect with DSN."""
    REDIRECT_DELIVERBY = "redirect-deliverby"
    """Redirect with Deliver-By."""
    ENVIRONMENT = "environment"
    """Environment Information."""
    REJECT = "reject"
    """Reject Message."""
    EREJECT = "ereject"
    """Extended Reject (SMTP-level)."""
    EXTLISTS = "extlists"
    """Externally Stored Lists."""
    SUBADDRESS = "subaddress"
    """Subaddress (Detail) Matching."""
    VACATION = "vacation"
    """Vacation Auto-Reply."""
    VACATION_SECONDS = "vacation-seconds"
    """Vacation with Seconds Parameter."""
    FCC = "fcc"
    """File Carbon Copy."""
    MAILBOX = "mailbox"
    """Mailbox Existence Check."""
    MAILBOXID = "mailboxid"
    """Mailbox by OBJECTID."""
    MBOXMETADATA = "mboxmetadata"
    """Mailbox Metadata Access."""
    SERVERMETADATA = "servermetadata"
    """Server Metadata Access."""
    SPECIAL_USE = "special-use"
    """Special-Use Mailboxes."""
    IMAP4FLAGS = "imap4flags"
    """IMAP Flags."""
    IHAVE = "ihave"
    """Conditional Extension Test."""
    IMAPSIEVE = "imapsieve"
    """IMAP Events in Sieve."""
    INCLUDE = "include"
    """Script Inclusion."""
    REGEX = "regex"
    """Regular Expression Matching."""
    SPAMTEST = "spamtest"
    """Spam Test."""
    SPAMTESTPLUS = "spamtestplus"
    """Extended Spam Test."""
    VIRUSTEST = "virustest"
    """Virus Test."""
    VND_STALWART_WHILE = "vnd.stalwart.while"
    """While Loop (Stalwart)."""
    VND_STALWART_EXPRESSIONS = "vnd.stalwart.expressions"
    """Expression Evaluation (Stalwart)."""


class SieveUserInterpreter(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the user-level Sieve script interpreter settings and limits."""

    __data_type_name__: ClassVar[str] = "x:SieveUserInterpreter"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    allowed_notify_uris: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """List of allowed URIs for the notify extension."""
    protected_headers: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    List of headers that cannot be deleted or added using the editheader extension.
    """
    disable_capabilities: DictReference[Self, SieveCapability | str, bool] = (
        DictReference(SieveCapability | str, bool, default=...)
    )
    """List of capabilities to disable in the user interpreter."""
    default_subject: Reference[Self, str] = Reference(str, default="Automated reply")
    """Default subject of vacation responses."""
    default_subject_prefix: Reference[Self, str] = Reference(str, default="Auto: ")
    """Default subject prefix of vacation responses."""
    default_expiry_vacation: Reference[Self, int] = Reference(int, default=2592000000)
    """
    Default expiration time for IDs stored by the vacation extension.

    In milliseconds.
    """
    default_expiry_duplicate: Reference[Self, int] = Reference(int, default=604800000)
    """
    Default expiration time for IDs stored by the duplicate extension from user scripts.

    In milliseconds.
    """
    max_scripts: NullReference[Self, int] = NullReference(int, default=100)
    """The default maximum number of sieve scripts a user can create."""
    max_script_name_length: Reference[Self, int] = Reference(int, default=512)
    """Maximum length of a script name."""
    max_script_size: Reference[Self, int] = Reference(int, default=102400)
    """
    Maximum size of a script.

    In bytes.
    """
    max_string_length: Reference[Self, int] = Reference(int, default=4096)
    """Maximum length of a string."""
    max_var_name_length: Reference[Self, int] = Reference(int, default=32)
    """Maximum length of a variable name."""
    max_var_size: Reference[Self, int] = Reference(int, default=4096)
    """Maximum size of a variable."""
    max_nested_blocks: Reference[Self, int] = Reference(int, default=15)
    """Maximum number of nested blocks."""
    max_nested_tests: Reference[Self, int] = Reference(int, default=15)
    """Maximum number of nested tests."""
    max_nested_for_every: Reference[Self, int] = Reference(int, default=3)
    """Maximum number of nested foreach blocks."""
    max_match_vars: Reference[Self, int] = Reference(int, default=30)
    """Maximum number of match variables."""
    max_local_vars: Reference[Self, int] = Reference(int, default=128)
    """Maximum number of local variables."""
    max_header_size: Reference[Self, int] = Reference(int, default=1024)
    """Maximum size of a header."""
    max_includes: Reference[Self, int] = Reference(int, default=3)
    """Maximum number of includes."""
    max_nested_includes: Reference[Self, int] = Reference(int, default=3)
    """Maximum number of nested includes."""
    max_cpu_cycles: Reference[Self, int] = Reference(int, default=5000)
    """Maximum number CPU cycles a script can use."""
    max_redirects: Reference[Self, int] = Reference(int, default=1)
    """Maximum number of redirects."""
    max_received_headers: Reference[Self, int] = Reference(int, default=50)
    """Maximum number of received headers."""
    max_out_messages: Reference[Self, int] = Reference(int, default=3)
    """Maximum number of outgoing messages."""
    dkim_sign_domain: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Which domain's DKIM signatures to use when signing messages generated by a user's
    Sieve script, such as vacation auto-replies.
    """
