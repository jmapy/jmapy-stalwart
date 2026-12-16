# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import Expression

type SpamDnsblServerVariant = Annotated[
    Annotated[SpamDnsblServerAny, Tag("Any")]
    | Annotated[SpamDnsblServerUrl, Tag("Url")]
    | Annotated[SpamDnsblServerDomain, Tag("Domain")]
    | Annotated[SpamDnsblServerEmail, Tag("Email")]
    | Annotated[SpamDnsblServerIp, Tag("Ip")]
    | Annotated[SpamDnsblServerHeader, Tag("Header")]
    | Annotated[SpamDnsblServerBody, Tag("Body")],
    BY_TYPE,
]
"""SpamDnsblServer of any variant, by its `@type`."""


class SpamDnsblServerAny(DataType):
    """Any."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Any"]] = Reference(
        Literal["Any"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    tag: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the DNS zone to query."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this DNSBL server."""


class SpamDnsblServerUrl(DataType):
    """URL."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Url"]] = Reference(
        Literal["Url"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    tag: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the DNS zone to query."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this DNSBL server."""


class SpamDnsblServerDomain(DataType):
    """Domain."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Domain"]] = Reference(
        Literal["Domain"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    tag: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the DNS zone to query."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this DNSBL server."""


class SpamDnsblServerEmail(DataType):
    """E-mail."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Email"]] = Reference(
        Literal["Email"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    tag: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the DNS zone to query."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this DNSBL server."""


class SpamDnsblServerIp(DataType):
    """IP."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Ip"]] = Reference(
        Literal["Ip"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    tag: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the DNS zone to query."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this DNSBL server."""


class SpamDnsblServerHeader(DataType):
    """Header."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Header"]] = Reference(
        Literal["Header"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    tag: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the DNS zone to query."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this DNSBL server."""


class SpamDnsblServerBody(DataType):
    """Body."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Body"]] = Reference(
        Literal["Body"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    tag: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the DNS zone to query."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this DNSBL server."""


class SpamDnsblServer(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a DNSBL server used for spam filtering lookups."""

    __data_type_name__: ClassVar[str] = "x:SpamDnsblServer"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["Any", "Url", "Domain", "Email", "Ip", "Header", "Body"]
    ] = Reference(
        Literal["Any", "Url", "Domain", "Email", "Ip", "Header", "Body"],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    tag: Reference[Self, Expression] = Reference(Expression, init=False)
    """Expression that returns the tag to assign to the message."""
    zone: Reference[Self, Expression] = Reference(Expression, init=False)
    """Expression that returns the DNS zone to query."""
    name: Reference[Self, str] = Reference(str, init=False)
    """
    A unique name for this DNSBL server configuration.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, init=False)
    """Description for the DNSBL server."""
    enable: Reference[Self, bool] = Reference(bool, init=False)
    """Whether to enable this DNSBL server."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[SpamDnsblServerVariant]]:
        """
        Fetch SpamDnsblServer objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[SpamDnsblServerVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, SpamDnsblServerVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy SpamDnsblServer objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
