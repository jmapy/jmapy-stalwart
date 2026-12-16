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
    KeepStore,
    RedisClusterStore,
    RedisSentinelStore,
    RedisStore,
    ShardedInMemoryStore,
)

type InMemoryStoreVariant = Annotated[
    Annotated[InMemoryStoreDefault, Tag("Default")]
    | Annotated[ShardedInMemoryStore, Tag("Sharded")]
    | Annotated[RedisStore, Tag("Redis")]
    | Annotated[RedisClusterStore, Tag("RedisCluster")]
    | Annotated[RedisSentinelStore, Tag("RedisSentinel")]
    | Annotated[KeepStore, Tag("Keep")],
    BY_TYPE,
]
"""InMemoryStore of any variant, by its `@type`."""


class InMemoryStoreDefault(DataType):
    """Local in-process store (single node only)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class InMemoryStore(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the in-memory cache and lookup store."""

    __data_type_name__: ClassVar[str] = "x:InMemoryStore"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal["Default", "Sharded", "Redis", "RedisCluster", "RedisSentinel", "Keep"],
    ] = Reference(
        Literal["Default", "Sharded", "Redis", "RedisCluster", "RedisSentinel", "Keep"],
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
    ) -> MethodChain[GetResponse[InMemoryStoreVariant]]:
        """
        Fetch InMemoryStore objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[InMemoryStoreVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, InMemoryStoreVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy InMemoryStore objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
