# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from collections.abc import Iterable, Mapping
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import (
    AzureStore,
    FoundationDbStore,
    MySqlStore,
    PostgreSqlStore,
    S3Store,
)

type BlobStoreVariant = Annotated[
    Annotated[BlobStoreDefault, Tag("Default")]
    | Annotated[ShardedBlobStore, Tag("Sharded")]
    | Annotated[S3Store, Tag("S3")]
    | Annotated[AzureStore, Tag("Azure")]
    | Annotated[FileSystemStore, Tag("FileSystem")]
    | Annotated[FoundationDbStore, Tag("FoundationDb")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")]
    | Annotated[MirroredBlobStore, Tag("Mirrored")],
    BY_TYPE,
]
"""BlobStore of any variant, by its `@type`."""


type BlobStoreBase = Annotated[
    Annotated[S3Store, Tag("S3")]
    | Annotated[AzureStore, Tag("Azure")]
    | Annotated[FileSystemStore, Tag("FileSystem")]
    | Annotated[FoundationDbStore, Tag("FoundationDb")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")],
    BY_TYPE,
]


class BlobStoreDefault(DataType):
    """Use data store."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class FileSystemStore(DataType):
    """Filesystem."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["FileSystem"]] = Reference(
        Literal["FileSystem"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: Reference[Self, str] = Reference(str)
    """Where to store the data in the server's filesystem."""
    depth: Reference[Self, int] = Reference(int, default=2)
    """Maximum depth of nested directories."""


class ShardedBlobStore(DataType):
    """Sharded Blob Store."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Sharded"]] = Reference(
        Literal["Sharded"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    stores: DictReference[Self, str, BlobStoreBase] = DictReference(
        str, BlobStoreBase, default=...
    )
    """Stores to use for sharding."""


class MirroredBlobStore(DataType):
    """Mirrored Blob Store."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Mirrored"]] = Reference(
        Literal["Mirrored"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    primary: Reference[Self, BlobStoreBase] = Reference(BlobStoreBase, default=...)
    """Store that receives every blob and serves reads while it is healthy."""
    secondary: Reference[Self, BlobStoreBase] = Reference(BlobStoreBase, default=...)
    """
    Store that holds a copy of every blob and serves reads when the primary is down or
    misses a blob.
    """
    read_timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Maximum time to wait for one side to return a whole blob before reading from the
    other side. It covers the full transfer, so set it above the time needed to read the
    largest blob from the slower store.

    In milliseconds.
    """
    write_timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Base time to wait for one side to store or delete a blob before recording it for
    repair. One second is added for every megabyte written, so large blobs are not cut
    off on slow links.

    In milliseconds.
    """
    failure_threshold: Reference[Self, int] = Reference(int, default=3)
    """
    Number of consecutive failures after which a side is considered down and skipped.
    """
    down_duration: Reference[Self, int] = Reference(int, default=30000)
    """
    Time a side is skipped after reaching the failure threshold before it is tried
    again.

    In milliseconds.
    """
    repair_interval: Reference[Self, int] = Reference(int, default=300000)
    """
    How often blobs missed by one side are copied to it or removed from it.

    In milliseconds.
    """


class BlobStore(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the blob storage backend for messages and files."""

    __data_type_name__: ClassVar[str] = "x:BlobStore"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "Default",
            "Sharded",
            "S3",
            "Azure",
            "FileSystem",
            "FoundationDb",
            "PostgreSql",
            "MySql",
            "Mirrored",
        ],
    ] = Reference(
        Literal[
            "Default",
            "Sharded",
            "S3",
            "Azure",
            "FileSystem",
            "FoundationDb",
            "PostgreSql",
            "MySql",
            "Mirrored",
        ],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[BlobStoreVariant]]:
        """
        Fetch BlobStore objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[BlobStoreVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, BlobStoreVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy BlobStore objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
