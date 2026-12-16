# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import (
    AzureStore,
    FoundationDbStore,
    KeepStore,
    MySqlStore,
    PostgreSqlStore,
    RedisClusterStore,
    RedisSentinelStore,
    RedisStore,
    S3Store,
)

type CacheSwap = Annotated[
    Annotated[CacheSwapDisabled, Tag("Disabled")]
    | Annotated[LocalFileSwap, Tag("LocalFile")]
    | Annotated[InMemorySwap, Tag("InMemory")]
    | Annotated[BlobStoreSwap, Tag("BlobStore")],
    BY_TYPE,
]


type InMemorySwapStore = Annotated[
    Annotated[InMemorySwapStoreDefault, Tag("Default")]
    | Annotated[RedisStore, Tag("Redis")]
    | Annotated[RedisClusterStore, Tag("RedisCluster")]
    | Annotated[RedisSentinelStore, Tag("RedisSentinel")]
    | Annotated[KeepStore, Tag("Keep")],
    BY_TYPE,
]


type BlobSwapStore = Annotated[
    Annotated[BlobSwapStoreDefault, Tag("Default")]
    | Annotated[S3Store, Tag("S3")]
    | Annotated[AzureStore, Tag("Azure")]
    | Annotated[FoundationDbStore, Tag("FoundationDb")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")],
    BY_TYPE,
]


class CacheSwapDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class LocalFileSwap(DataType):
    """Node-local file."""

    data_type: Reference[Self, Literal["LocalFile"]] = Reference(
        Literal["LocalFile"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: Reference[Self, str] = Reference(str)
    """Directory in which cache snapshots are stored."""
    flush_changes: Reference[Self, int] = Reference(int, default=2000)
    """
    Minimum number of changes accumulated against an account cache before its snapshot
    is rewritten. Large accounts need proportionally more: one sixteenth of the messages
    or resources in the cache.
    """
    flush_interval: Reference[Self, int] = Reference(int, default=600000)
    """
    Shortest interval between two snapshot writes for the same account.

    In milliseconds.
    """
    min_account_size: Reference[Self, int] = Reference(int, default=1048576)
    """
    Smallest snapshot worth persisting. Below this the rebuild costs less than the
    write, so the account is skipped. This is the uncompressed snapshot size, which is
    close to the account's in-memory cache size and much smaller than its compressed
    size in the database.

    In bytes.
    """
    max_account_size: Reference[Self, int] = Reference(int, default=1073741824)
    """
    Largest snapshot that will be persisted. Accounts whose snapshot would exceed this
    are skipped.

    In bytes.
    """


class InMemorySwapStoreDefault(DataType):
    """Use in-memory store (Stalwart Keep or Redis)."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class InMemorySwap(DataType):
    """In-memory store (Stalwart Keep or Redis)."""

    data_type: Reference[Self, Literal["InMemory"]] = Reference(
        Literal["InMemory"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    store: Reference[Self, InMemorySwapStore] = Reference(
        InMemorySwapStore, default=...
    )
    """Stalwart Keep or Redis deployment in which cache snapshots are stored."""
    chunk_size: Reference[Self, int] = Reference(int, default=262144)
    """
    Size of each snapshot chunk, stored as one value. Smaller chunks hold up other
    requests to the store for less time.

    In bytes.
    """
    retention: Reference[Self, int] = Reference(int, default=604800000)
    """
    How long a snapshot survives in Stalwart Keep or Redis without being rewritten
    before it expires. Loading a snapshot does not extend it, so the deployment holds
    the snapshots of every account written within this period, which can need far more
    memory than the rest of the in-memory data.

    In milliseconds.
    """
    flush_changes: Reference[Self, int] = Reference(int, default=2000)
    """
    Minimum number of changes accumulated against an account cache before its snapshot
    is rewritten. Large accounts need proportionally more: one sixteenth of the messages
    or resources in the cache.
    """
    flush_interval: Reference[Self, int] = Reference(int, default=600000)
    """
    Shortest interval between two snapshot writes for the same account.

    In milliseconds.
    """
    min_account_size: Reference[Self, int] = Reference(int, default=1048576)
    """
    Smallest snapshot worth persisting. Below this the rebuild costs less than the
    write, so the account is skipped. This is the uncompressed snapshot size, which is
    close to the account's in-memory cache size and much smaller than its compressed
    size in the database.

    In bytes.
    """
    max_account_size: Reference[Self, int] = Reference(int, default=1073741824)
    """
    Largest snapshot that will be persisted. Accounts whose snapshot would exceed this
    are skipped.

    In bytes.
    """


class BlobSwapStoreDefault(DataType):
    """Use blob store."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class BlobStoreSwap(DataType):
    """Blob store."""

    data_type: Reference[Self, Literal["BlobStore"]] = Reference(
        Literal["BlobStore"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    store: Reference[Self, BlobSwapStore] = Reference(BlobSwapStore, default=...)
    """Blob store in which cache snapshots are stored."""
    retention: Reference[Self, int] = Reference(int, default=604800000)
    """
    Minimum time a snapshot survives in the blob store without being rewritten. Expiry
    times are rounded up to a multiple of this period, so the cleanup task removes a
    snapshot between one and two periods after its last write.

    In milliseconds.
    """
    flush_changes: Reference[Self, int] = Reference(int, default=2000)
    """
    Minimum number of changes accumulated against an account cache before its snapshot
    is rewritten. Large accounts need proportionally more: one sixteenth of the messages
    or resources in the cache.
    """
    flush_interval: Reference[Self, int] = Reference(int, default=600000)
    """
    Shortest interval between two snapshot writes for the same account.

    In milliseconds.
    """
    min_account_size: Reference[Self, int] = Reference(int, default=1048576)
    """
    Smallest snapshot worth persisting. Below this the rebuild costs less than the
    write, so the account is skipped. This is the uncompressed snapshot size, which is
    close to the account's in-memory cache size and much smaller than its compressed
    size in the database.

    In bytes.
    """
    max_account_size: Reference[Self, int] = Reference(int, default=1073741824)
    """
    Largest snapshot that will be persisted. Accounts whose snapshot would exceed this
    are skipped.

    In bytes.
    """


class Cache(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Cache` object.

    Configures in-memory cache sizes for data, DNS records, and authorization tokens.
    """

    __data_type_name__: ClassVar[str] = "x:Cache"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    messages: Reference[Self, int] = Reference(int, default=335544320)
    """
    Maximum size of the e-mail data cache.

    In bytes.
    """
    messages_large: Reference[Self, int] = Reference(int, default=536870912)
    """
    Maximum size of the e-mail data cache for accounts too large for the main e-mail
    data cache. Set it to zero to disable it, so that these accounts are only shared
    between the requests using them at the same time.

    In bytes.
    """
    events: Reference[Self, int] = Reference(int, default=50331648)
    """
    Maximum size of the calendar and events cache.

    In bytes.
    """
    contacts: Reference[Self, int] = Reference(int, default=33554432)
    """
    Maximum size of the address books and contacts cache.

    In bytes.
    """
    files: Reference[Self, int] = Reference(int, default=25165824)
    """
    Maximum size of the file storage data cache.

    In bytes.
    """
    exchange: Reference[Self, int] = Reference(int, default=33554432)
    """
    Maximum size of the Exchange account cache, which holds for each account the
    identifiers that Exchange clients use for messages, calendar and contact items and
    folders and their mapping to the stored items, along with the account's replica
    GUIDs, named properties, categories, ActiveSync devices and folder change numbers.

    In bytes.
    """
    groupware_large: Reference[Self, int] = Reference(int, default=536870912)
    """
    Maximum size of the calendar, contact, file and scheduling caches for accounts too
    large for their main cache. Set it to zero to disable it, so that these accounts are
    only shared between the requests using them at the same time.

    In bytes.
    """
    access_tokens: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the access tokens cache.

    In bytes.
    """
    http_auth: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the HTTP authorization headers cache.

    In bytes.
    """
    spam_lookup: Reference[Self, int] = Reference(int, default=6291456)
    """
    Maximum size of the spam filter lookup cache, which holds DNSBL results and resolved
    URL redirects.

    In bytes.
    """
    dns_txt: Reference[Self, int] = Reference(int, default=8388608)
    """
    Maximum size of the TXT record cache.

    In bytes.
    """
    dns_mx: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the MX record cache.

    In bytes.
    """
    dns_ipv_4: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the IPv4 record cache.

    In bytes.
    """
    dns_ipv_6: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the IPv6 record cache.

    In bytes.
    """
    dns_ptr: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the PTR record cache.

    In bytes.
    """
    dns_tlsa: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the TLSA record cache.

    In bytes.
    """
    dns_mta_sts: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the MTA-STS record cache.

    In bytes.
    """
    directory_recipients: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the cache that records which recipients were recently resolved
    against an external directory.

    In bytes.
    """
    domains: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the domains cache.

    In bytes.
    """
    domain_names: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the domain name lookup cache.

    In bytes.
    """
    domain_names_negative: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the domain name lookup negative cache.

    In bytes.
    """
    email_addresses: Reference[Self, int] = Reference(int, default=8388608)
    """
    Maximum size of the email addresses lookup cache.

    In bytes.
    """
    email_addresses_negative: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the email addresses lookup negative cache.

    In bytes.
    """
    accounts: Reference[Self, int] = Reference(int, default=16777216)
    """
    Maximum size of the accounts cache.

    In bytes.
    """
    roles: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the roles cache.

    In bytes.
    """
    tenants: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the tenants cache.

    In bytes. Enterprise feature.
    """
    mailing_lists: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the mailing lists cache.

    In bytes.
    """
    dkim_signatures: Reference[Self, int] = Reference(int, default=8388608)
    """
    Maximum size of the DKIM signatures cache.

    In bytes.
    """
    external_public_keys: Reference[Self, int] = Reference(int, default=16777216)
    """
    Maximum size of the cache of parsed recipient keys used by the encryption gateway.

    In bytes.
    """
    negative_ttl: Reference[Self, int] = Reference(int, default=3600000)
    """
    Time-to-live for negative cache entries of domain and account name lookups, and the
    maximum time a negative DNS answer is cached.

    In milliseconds.
    """
    directory_recipients_ttl: Reference[Self, int] = Reference(int, default=600000)
    """
    How long a recipient resolved against an external directory is trusted before the
    directory is queried again.

    In milliseconds.
    """
    messages_large_ttl: Reference[Self, int] = Reference(int, default=3600000)
    """
    Minimum time the e-mail data cache of a large account is kept in memory after it was
    last used. Once it has passed, the cache is released the next time an e-mail data
    cache is updated. Set it to zero to keep these caches until the space is needed for
    another large account.

    In milliseconds.
    """
    groupware_large_ttl: Reference[Self, int] = Reference(int, default=3600000)
    """
    Minimum time the calendar, contact, file or scheduling cache of a large account is
    kept in memory after it was last used. Once it has passed, the cache is released the
    next time one of these caches is updated. Set it to zero to keep these caches until
    the space is needed for another large account.

    In milliseconds.
    """
    scheduling: Reference[Self, int] = Reference(int, default=6291456)
    """
    Maximum size of the scheduling cache.

    In bytes.
    """
    swap: Reference[Self, CacheSwap] = Reference(CacheSwap, default=...)
    """
    Where account cache snapshots are persisted, so a cache miss reloads a snapshot and
    catches it up from the change log instead of rebuilding the whole cache from the
    data store.
    """
