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
    KeepStore,
    RedisClusterStore,
    RedisSentinelStore,
    RedisStore,
    SecretKeyOptional,
    SecretTextOptional,
)

type CoordinatorVariant = Annotated[
    Annotated[CoordinatorDisabled, Tag("Disabled")]
    | Annotated[CoordinatorDefault, Tag("Default")]
    | Annotated[KafkaCoordinator, Tag("Kafka")]
    | Annotated[NatsCoordinator, Tag("Nats")]
    | Annotated[ZenohCoordinator, Tag("Zenoh")]
    | Annotated[RedisStore, Tag("Redis")]
    | Annotated[RedisClusterStore, Tag("RedisCluster")]
    | Annotated[RedisSentinelStore, Tag("RedisSentinel")]
    | Annotated[KeepStore, Tag("Keep")],
    BY_TYPE,
]
"""Coordinator of any variant, by its `@type`."""


class CoordinatorDisabled(DataType):
    """Disabled."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class CoordinatorDefault(DataType):
    """Use in-memory store (Stalwart Keep or Redis only)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class KafkaCoordinator(DataType):
    """Kafka."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Kafka"]] = Reference(
        Literal["Kafka"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    group_id: Reference[Self, str] = Reference(str)
    """
    Consumer group ID prefix. Each node joins its own consumer group, named after this
    prefix followed by a dash and the node ID, so that every node receives every
    notification.
    """
    hosts: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Kafka bootstrap brokers, as host:port pairs."""
    message_timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Timeout for message processing.

    In milliseconds.
    """
    session_timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Timeout for session.

    In milliseconds.
    """
    use_tls: Reference[Self, bool] = Reference(bool, default=...)
    """Use TLS to connect to the Kafka brokers."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the Kafka brokers."""


class NatsCoordinator(DataType):
    """NATS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Nats"]] = Reference(
        Literal["Nats"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    hosts: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """NATS servers to connect to, as host:port pairs."""
    max_reconnects: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of times to attempt to reconnect to the server."""
    connect_timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Timeout for establishing a connection to the server.

    In milliseconds.
    """
    request_timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Timeout for requests to the server.

    In milliseconds.
    """
    ping_interval: Reference[Self, int] = Reference(int, default=60000)
    """
    Interval between pings to the server.

    In milliseconds.
    """
    client_capacity: Reference[Self, int] = Reference(int, default=2048)
    """
    By default, Client dispatches op's to the Client onto the channel with capacity of
    2048. This option enables overriding it.
    """
    read_buffer_capacity: Reference[Self, int] = Reference(int, default=65535)
    """
    Sets the initial capacity of the read buffer. Which is a buffer used to gather
    partial protocol messages.
    """
    subscription_capacity: Reference[Self, int] = Reference(int, default=65536)
    """
    Sets the capacity for Subscribers. Exceeding it will trigger slow consumer error
    callback and drop messages.
    """
    no_echo: Reference[Self, bool] = Reference(bool, default=True)
    """Disables delivering messages that were published from the same connection."""
    use_tls: Reference[Self, bool] = Reference(bool, default=...)
    """Use TLS to connect to the NATS server."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the NATS server."""
    auth_username: NullReference[Self, str] = NullReference(str, default="stalwart")
    """Username to connect to the store."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the store."""
    credentials: Reference[Self, SecretTextOptional] = Reference(
        SecretTextOptional, default=...
    )
    """String containing the JWT credentials."""


class ZenohCoordinator(DataType):
    """Eclipse Zenoh."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Zenoh"]] = Reference(
        Literal["Zenoh"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    config: Reference[Self, str] = Reference(str)
    """Zenoh configuration string."""


class Coordinator(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the cluster coordinator for inter-node communication."""

    __data_type_name__: ClassVar[str] = "x:Coordinator"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "Disabled",
            "Default",
            "Kafka",
            "Nats",
            "Zenoh",
            "Redis",
            "RedisCluster",
            "RedisSentinel",
            "Keep",
        ],
    ] = Reference(
        Literal[
            "Disabled",
            "Default",
            "Kafka",
            "Nats",
            "Zenoh",
            "Redis",
            "RedisCluster",
            "RedisSentinel",
            "Keep",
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
    ) -> MethodChain[GetResponse[CoordinatorVariant]]:
        """
        Fetch Coordinator objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[CoordinatorVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, CoordinatorVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy Coordinator objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
