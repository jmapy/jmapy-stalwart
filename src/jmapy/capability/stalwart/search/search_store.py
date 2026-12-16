# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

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
    FoundationDbStore,
    HttpAuth,
    MySqlStore,
    PostgreSqlStore,
)

type SearchStoreVariant = Annotated[
    Annotated[SearchStoreDefault, Tag("Default")]
    | Annotated[ElasticSearchStore, Tag("ElasticSearch")]
    | Annotated[MeilisearchStore, Tag("Meilisearch")]
    | Annotated[FoundationDbStore, Tag("FoundationDb")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")],
    BY_TYPE,
]
"""SearchStore of any variant, by its `@type`."""


class SearchStoreDefault(DataType):
    """Use data store."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ElasticSearchStore(DataType):
    """ElasticSearch."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ElasticSearch"]] = Reference(
        Literal["ElasticSearch"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """URL of the ElasticSearch server."""
    num_shards: Reference[Self, int] = Reference(int, default=3)
    """Number of shards for the index."""
    num_replicas: Reference[Self, int] = Reference(int, default=0)
    """Number of replicas for the index."""
    include_source: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to index the full source document."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Timeout for HTTP requests.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""


class MeilisearchStore(DataType):
    """MeiliSearch."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Meilisearch"]] = Reference(
        Literal["Meilisearch"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """URL of the store."""
    poll_interval: Reference[Self, int] = Reference(int, default=500)
    """
    Interval between polling for task status.

    In milliseconds.
    """
    max_polls: Reference[Self, int] = Reference(int, default=120)
    """Maximum number of task status polls before giving up."""
    fail_on_timeout: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to fail the operation if the task does not complete within the maximum
    number of polls.
    """
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Timeout for HTTP requests.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""


class SearchStore(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the full-text search backend."""

    __data_type_name__: ClassVar[str] = "x:SearchStore"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "Default",
            "ElasticSearch",
            "Meilisearch",
            "FoundationDb",
            "PostgreSql",
            "MySql",
        ],
    ] = Reference(
        Literal[
            "Default",
            "ElasticSearch",
            "Meilisearch",
            "FoundationDb",
            "PostgreSql",
            "MySql",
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
    ) -> MethodChain[GetResponse[SearchStoreVariant]]:
        """
        Fetch SearchStore objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[SearchStoreVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, SearchStoreVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy SearchStore objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
