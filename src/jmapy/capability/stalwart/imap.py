# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.common import Rate


class Imap(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Imap` object.

    Configures IMAP protocol settings including authentication, timeouts, and rate
    limits.
    """

    __data_type_name__: ClassVar[str] = "x:Imap"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    max_auth_failures: Reference[Self, int] = Reference(int, default=3)
    """
    Number of authentication attempts a user can make before being disconnected by the
    server.
    """
    allow_plain_text_auth: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow plain text authentication on unencrypted connections."""
    max_request_size: Reference[Self, int] = Reference(int, default=52428800)
    """
    Maximum size of an IMAP request that the server will accept.

    In bytes.
    """
    max_messages_per_command: Reference[Self, int] = Reference(int, default=1000000)
    """
    Maximum number of messages processed by a single FETCH, SEARCH, STORE, MOVE or UID
    EXPUNGE command, announced to clients through the MESSAGELIMIT capability. Lowering
    this truncates results for clients that do not implement RFC 9738.
    """
    max_messages_per_save: Reference[Self, int] = Reference(int, default=1000000)
    """
    Maximum number of messages accepted by a single COPY or APPEND command, announced to
    clients through the SAVELIMIT capability. These commands are atomic, so exceeding
    the limit stores nothing; keep it at or above the MESSAGELIMIT value.
    """
    enable_compression: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to offer the COMPRESS=DEFLATE extension (RFC 4978) to authenticated clients.
    Each compressed session holds about 450 KB of compression state.
    """
    compression_level: Reference[Self, int] = Reference(int, default=6)
    """
    DEFLATE compression level used for server responses on compressed sessions, from 1
    (fastest) to 9 (smallest).
    """
    min_uid_batch_size: Reference[Self, int] = Reference(int, default=500)
    """
    Smallest batch size a client may ask for in a UIDBATCHES command; smaller requests
    are rejected with a TOOFEW response code. Cannot exceed 500, which is the batch size
    every server is required to support.
    """
    max_uid_batches: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum number of UID ranges returned by a single UIDBATCHES command; wider requests
    are rejected with a TOOMANY response code.
    """
    authenticated_timeout: Reference[Self, int] = Reference(int, default=1800000)
    """
    Time an authenticated session can remain idle before the server terminates it.

    In milliseconds.
    """
    anonymous_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    Time an unauthenticated session can stay inactive before being ended by the server.

    In milliseconds.
    """
    idle_timeout: Reference[Self, int] = Reference(int, default=1800000)
    """
    Time a connection can stay idle in the IMAP IDLE state before the server breaks the
    connection.

    In milliseconds.
    """
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    Maximum number of requests an account may issue within the rate period (applies to
    IMAP, POP3 and ManageSieve).
    """
    max_concurrent_connections: NullReference[Self, int] = NullReference(
        int, default=16
    )
    """Maximum number of concurrent authenticated IMAP connections per account."""
