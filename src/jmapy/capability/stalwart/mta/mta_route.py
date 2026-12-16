# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    NullReference,
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import SecretKeyOptional


class MtaIpStrategy(StrEnum):
    V4_THEN_V6 = "v4ThenV6"
    """IPv4 then IPv6."""
    V6_THEN_V4 = "v6ThenV4"
    """IPv6 then IPv4."""
    V4_ONLY = "v4Only"
    """IPv4 Only."""
    V6_ONLY = "v6Only"
    """IPv6 Only."""


class MtaProtocol(StrEnum):
    SMTP = "smtp"
    """SMTP."""
    LMTP = "lmtp"
    """LMTP."""


type MtaRouteVariant = Annotated[
    Annotated[MtaRouteMx, Tag("Mx")]
    | Annotated[MtaRouteRelay, Tag("Relay")]
    | Annotated[MtaRouteCommon, Tag("Local")],
    BY_TYPE,
]
"""MtaRoute of any variant, by its `@type`."""


class MtaRouteMx(DataType):
    """Remote Delivery (MX)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Mx"]] = Reference(
        Literal["Mx"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short identifier for the route.

    It can't be changed once the object is created.
    """
    ip_lookup_strategy: Reference[Self, MtaIpStrategy | str] = Reference(
        MtaIpStrategy | str, default=MtaIpStrategy.V4_THEN_V6
    )
    """IP resolution strategy for MX hosts."""
    max_mx_hosts: Reference[Self, int] = Reference(int, default=5)
    """Maximum number of MX hosts to try on each delivery attempt."""
    max_multihomed: Reference[Self, int] = Reference(int, default=2)
    """
    For multi-homed remote servers, it is the maximum number of IP addresses to try on
    each delivery attempt.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """
    A short description of the route, which can be used to identify it in the list of
    routes.
    """


class MtaRouteRelay(DataType):
    """Relay Host."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Relay"]] = Reference(
        Literal["Relay"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    address: Reference[Self, str] = Reference(str)
    """
    The address of the remote SMTP server, which can be an IP address or a domain name.
    """
    name: Reference[Self, str] = Reference(str)
    """
    Short identifier for the route.

    It can't be changed once the object is created.
    """
    port: Reference[Self, int] = Reference(int, default=25)
    """
    The port number of the remote server, which is typically 25 for SMTP and 11200 for
    LMTP.
    """
    protocol: Reference[Self, MtaProtocol | str] = Reference(
        MtaProtocol | str, default=MtaProtocol.SMTP
    )
    """
    The protocol to use when delivering messages to the remote server, which can be
    either SMTP or LMTP.
    """
    implicit_tls: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to use TLS encryption for all connections to the remote server."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow connections to servers with invalid TLS certificates."""
    auth_username: NullReference[Self, str] = NullReference(str, default=None)
    """The username to use when authenticating with the remote server."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """The secret to use when authenticating with the remote server."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """
    A short description of the route, which can be used to identify it in the list of
    routes.
    """


class MtaRouteCommon(DataType):
    """Local Delivery."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Local"]] = Reference(
        Literal["Local"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short identifier for the route.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """
    A short description of the route, which can be used to identify it in the list of
    routes.
    """


class MtaRoute(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a routing rule for outbound message delivery."""

    __data_type_name__: ClassVar[str] = "x:MtaRoute"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Mx", "Relay", "Local"]] = Reference(
        Literal["Mx", "Relay", "Local"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str, init=False)
    """
    Short identifier for the route.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, init=False)
    """
    A short description of the route, which can be used to identify it in the list of
    routes.
    """

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[MtaRouteVariant]]:
        """
        Fetch MtaRoute objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[MtaRouteVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, MtaRouteVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy MtaRoute objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
