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
    NullReference,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import HttpAuth

type AsnVariant = Annotated[
    Annotated[AsnDisabled, Tag("Disabled")]
    | Annotated[AsnResource, Tag("Resource")]
    | Annotated[AsnDns, Tag("Dns")],
    BY_TYPE,
]
"""Asn of any variant, by its `@type`."""


class AsnDisabled(DataType):
    """Disabled."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class AsnResource(DataType):
    """URL Resource."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Resource"]] = Reference(
        Literal["Resource"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    asn_urls: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """URLs to fetch CSV file containing the IP to ASN mappings."""
    geo_urls: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """URLs to fetch CSV file containing the IP to country code mappings."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    refresh_interval: Reference[Self, int] = Reference(int, default=86400000)
    """
    How often to refresh the ASN/Geo data.

    In milliseconds.
    """
    max_size: Reference[Self, int] = Reference(int, default=104857600)
    """
    Maximum size of the ASN/Geo data file.

    In bytes.
    """
    timeout: Reference[Self, int] = Reference(int, default=300000)
    """
    Time after which the ASN/Geo resource fetch is considered failed.

    In milliseconds.
    """
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""


class AsnDns(DataType):
    """DNS Lookup."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Dns"]] = Reference(
        Literal["Dns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    zone_ip_v4: Reference[Self, str] = Reference(str)
    """The DNS zone to query for IPv4 ASN and geolocation data."""
    zone_ip_v6: Reference[Self, str] = Reference(str)
    """The DNS zone to query for IPv6 ASN and geolocation data."""
    separator: Reference[Self, str] = Reference(str, default="|")
    """The separator character used in the DNS TXT record."""
    index_asn: Reference[Self, int] = Reference(int, default=0)
    """The position of the ASN in the DNS TXT record."""
    index_asn_name: NullReference[Self, int] = NullReference(int, default=None)
    """The position of the ASN Name in the DNS TXT record."""
    index_country: NullReference[Self, int] = NullReference(int, default=None)
    """The position of the country code in the DNS TXT record."""


class Asn(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures ASN and geolocation data sources for IP address lookups."""

    __data_type_name__: ClassVar[str] = "x:Asn"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Disabled", "Resource", "Dns"]] = Reference(
        Literal["Disabled", "Resource", "Dns"], attr_name="@type", init=False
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
    ) -> MethodChain[GetResponse[AsnVariant]]:
        """
        Fetch Asn objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[AsnVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, AsnVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy Asn objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
