# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import Annotated, ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import (
    KeepStore,
    MySqlStore,
    PostgreSqlStore,
    RedisClusterStore,
    RedisSentinelStore,
    RedisStore,
    ShardedInMemoryStore,
    SqliteStore,
)

type LookupStore = Annotated[
    Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")]
    | Annotated[SqliteStore, Tag("Sqlite")]
    | Annotated[ShardedInMemoryStore, Tag("Sharded")]
    | Annotated[RedisStore, Tag("Redis")]
    | Annotated[RedisClusterStore, Tag("RedisCluster")]
    | Annotated[RedisSentinelStore, Tag("RedisSentinel")]
    | Annotated[KeepStore, Tag("Keep")],
    BY_TYPE,
]


class StoreLookup(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an external store used for lookups."""

    __data_type_name__: ClassVar[str] = "x:StoreLookup"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    namespace: Reference[Self, str] = Reference(str)
    """
    Unique identifier for this store when used in lookups.

    It can't be changed once the object is created.
    """
    store: Reference[Self, LookupStore] = Reference(LookupStore, default=...)
    """Store to use for lookups."""
