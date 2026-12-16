# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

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
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type


class DnsResolverProtocol(StrEnum):
    TLS = "tls"
    """DNS over TLS."""
    UDP = "udp"
    """UDP."""
    TCP = "tcp"
    """TCP."""


type DnsResolverVariant = Annotated[
    Annotated[DnsResolverCommon, Tag("System")]
    | Annotated[DnsResolverCustom, Tag("Custom")]
    | Annotated[DnsResolverTls, Tag("Cloudflare")]
    | Annotated[DnsResolverTls, Tag("Quad9")]
    | Annotated[DnsResolverCommon, Tag("Google")],
    BY_TYPE,
]
"""DnsResolver of any variant, by its `@type`."""


class DnsResolverCommon(DataType):
    """System Resolver or Google DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["System", "Google"]] = Reference(
        Literal["System", "Google"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    attempts: Reference[Self, int] = Reference(int, default=2)
    """
    Number of times a resolution request will be retried before it is considered failed.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=2)
    """
    Maximum number of name servers queried in parallel for each lookup (0 or 1 queries
    them one at a time).
    """
    timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Time after which a resolution request will be timed out if no response is received.

    In milliseconds.
    """
    enable_edns: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable EDNS (Extension Mechanisms for DNS) support."""
    preserve_intermediates: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to preserve the intermediate name servers in the DNS resolution results.
    """
    tcp_on_error: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to try using TCP for resolution requests if an error occurs during a UDP
    resolution request.
    """


class DnsResolverTls(DataType):
    """Cloudflare DNS or Quad9 DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Cloudflare", "Quad9"]] = Reference(
        Literal["Cloudflare", "Quad9"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    use_tls: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to use TLS for DNS resolution."""
    attempts: Reference[Self, int] = Reference(int, default=2)
    """
    Number of times a resolution request will be retried before it is considered failed.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=2)
    """
    Maximum number of name servers queried in parallel for each lookup (0 or 1 queries
    them one at a time).
    """
    timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Time after which a resolution request will be timed out if no response is received.

    In milliseconds.
    """
    enable_edns: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable EDNS (Extension Mechanisms for DNS) support."""
    preserve_intermediates: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to preserve the intermediate name servers in the DNS resolution results.
    """
    tcp_on_error: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to try using TCP for resolution requests if an error occurs during a UDP
    resolution request.
    """


class DnsCustomResolver(DataType):
    protocol: Reference[Self, DnsResolverProtocol | str] = Reference(
        DnsResolverProtocol | str, default=DnsResolverProtocol.UDP
    )
    """Protocol to use for DNS queries."""
    address: Reference[Self, str] = Reference(str, default="127.0.0.1")
    """Address of the DNS server."""
    port: Reference[Self, int] = Reference(int, default=53)
    """Port of the DNS server."""


class DnsResolverCustom(DataType):
    """Custom DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Custom"]] = Reference(
        Literal["Custom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    servers: DictReference[Self, str, DnsCustomResolver] = DictReference(
        str, DnsCustomResolver, default=...
    )
    """List of custom DNS server URLs to use for resolution."""
    attempts: Reference[Self, int] = Reference(int, default=2)
    """
    Number of times a resolution request will be retried before it is considered failed.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=2)
    """
    Maximum number of name servers queried in parallel for each lookup (0 or 1 queries
    them one at a time).
    """
    timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Time after which a resolution request will be timed out if no response is received.

    In milliseconds.
    """
    enable_edns: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable EDNS (Extension Mechanisms for DNS) support."""
    preserve_intermediates: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to preserve the intermediate name servers in the DNS resolution results.
    """
    tcp_on_error: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to try using TCP for resolution requests if an error occurs during a UDP
    resolution request.
    """


class DnsResolver(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the DNS resolver used for domain lookups."""

    __data_type_name__: ClassVar[str] = "x:DnsResolver"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["System", "Custom", "Cloudflare", "Quad9", "Google"]
    ] = Reference(
        Literal["System", "Custom", "Cloudflare", "Quad9", "Google"],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    attempts: Reference[Self, int] = Reference(int, init=False)
    """
    Number of times a resolution request will be retried before it is considered failed.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, init=False)
    """
    Maximum number of name servers queried in parallel for each lookup (0 or 1 queries
    them one at a time).
    """
    timeout: Reference[Self, int] = Reference(int, init=False)
    """
    Time after which a resolution request will be timed out if no response is received.

    In milliseconds.
    """
    enable_edns: Reference[Self, bool] = Reference(bool, init=False)
    """Whether to enable EDNS (Extension Mechanisms for DNS) support."""
    preserve_intermediates: Reference[Self, bool] = Reference(bool, init=False)
    """
    Whether to preserve the intermediate name servers in the DNS resolution results.
    """
    tcp_on_error: Reference[Self, bool] = Reference(bool, init=False)
    """
    Whether to try using TCP for resolution requests if an error occurs during a UDP
    resolution request.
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
    ) -> MethodChain[GetResponse[DnsResolverVariant]]:
        """
        Fetch DnsResolver objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[DnsResolverVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, DnsResolverVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy DnsResolver objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
