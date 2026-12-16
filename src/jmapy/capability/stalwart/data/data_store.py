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
    NullReference,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import (
    FoundationDbStore,
    MySqlStore,
    PostgreSqlStore,
    SqliteStore,
)

type DataStoreVariant = Annotated[
    Annotated[RocksDbStore, Tag("RocksDb")]
    | Annotated[SqliteStore, Tag("Sqlite")]
    | Annotated[FoundationDbStore, Tag("FoundationDb")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")],
    BY_TYPE,
]
"""DataStore of any variant, by its `@type`."""


class RocksDbStore(DataType):
    """RocksDB."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["RocksDb"]] = Reference(
        Literal["RocksDb"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: Reference[Self, str] = Reference(str)
    """Path to the RocksDB data directory."""
    blob_size: Reference[Self, int] = Reference(int, default=4096)
    """
    Minimum size of a blob to write to a separate RocksDB blob file; smaller blobs are
    stored inline in the LSM tree. Only applies when RocksDB is also the blob store.

    In bytes.
    """
    buffer_size: Reference[Self, int] = Reference(int, default=134217728)
    """
    Total amount of memory shared by the write buffers (memtables) of every column
    family. Higher values batch more writes in memory before they are flushed to disk.

    In bytes.
    """
    cache_size: NullReference[Self, int] = NullReference(int, default=None)
    """
    Total amount of memory shared by the block caches of every column family, used to
    cache data blocks, indexes and bloom filters read from disk. When unset, one eighth
    of the memory available to the server (the lower of physical memory and the
    container memory limit), between 256 MiB and 8 GiB; on hosts with less than 1 GiB, a
    quarter of the memory; 256 MiB when the memory cannot be determined.

    In bytes.
    """
    pool_workers: NullReference[Self, int] = NullReference(int, default=None)
    """
    Number of worker threads to use for the store, defaults to the number of cores.
    """


class DataStore(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the primary data store backend."""

    __data_type_name__: ClassVar[str] = "x:DataStore"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["RocksDb", "Sqlite", "FoundationDb", "PostgreSql", "MySql"]
    ] = Reference(
        Literal["RocksDb", "Sqlite", "FoundationDb", "PostgreSql", "MySql"],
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
    ) -> MethodChain[GetResponse[DataStoreVariant]]:
        """
        Fetch DataStore objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[DataStoreVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, DataStoreVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy DataStore objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
