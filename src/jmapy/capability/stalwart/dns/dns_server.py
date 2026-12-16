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
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import (
    DnsServerAlidns,
    DnsServerAutodns,
    DnsServerAzureDns,
    DnsServerBaiduCloud,
    DnsServerBluecatV2,
    DnsServerCloud,
    DnsServerCloudflare,
    DnsServerClouDns,
    DnsServerConstellix,
    DnsServerCpanel,
    DnsServerDnsimple,
    DnsServerDnsMadeEasy,
    DnsServerDomeneshop,
    DnsServerEasyDns,
    DnsServerEdgeDns,
    DnsServerExoscale,
    DnsServerGlesys,
    DnsServerGodaddy,
    DnsServerGoogleCloudDns,
    DnsServerHuaweiCloud,
    DnsServerHurricane,
    DnsServerIbmCloud,
    DnsServerInfoblox,
    DnsServerInwx,
    DnsServerJoker,
    DnsServerLightsail,
    DnsServerLuaDns,
    DnsServerMythicBeasts,
    DnsServerNamecheap,
    DnsServerNameDotCom,
    DnsServerNetcup,
    DnsServerNifcloud,
    DnsServerOracleCloud,
    DnsServerOvh,
    DnsServerPlesk,
    DnsServerPorkbun,
    DnsServerPowerDns,
    DnsServerRoute53,
    DnsServerSpaceship,
    DnsServerTencentCloud,
    DnsServerTransip,
    DnsServerTsig,
    DnsServerUltraDns,
    DnsServerVercel,
    DnsServerVolcengine,
    DnsServerWebSupport,
    DnsServerYandexCloud,
)

type DnsServerVariant = Annotated[
    Annotated[DnsServerTsig, Tag("Tsig")]
    | Annotated[DnsServerCloudflare, Tag("Cloudflare")]
    | Annotated[DnsServerCloud, Tag("DigitalOcean")]
    | Annotated[DnsServerCloud, Tag("DeSEC")]
    | Annotated[DnsServerOvh, Tag("Ovh")]
    | Annotated[DnsServerCloud, Tag("Bunny")]
    | Annotated[DnsServerPorkbun, Tag("Porkbun")]
    | Annotated[DnsServerDnsimple, Tag("Dnsimple")]
    | Annotated[DnsServerSpaceship, Tag("Spaceship")]
    | Annotated[DnsServerRoute53, Tag("Route53")]
    | Annotated[DnsServerGoogleCloudDns, Tag("GoogleCloudDns")]
    | Annotated[DnsServerAlidns, Tag("Alidns")]
    | Annotated[DnsServerCloud, Tag("ArvanCloud")]
    | Annotated[DnsServerAutodns, Tag("Autodns")]
    | Annotated[DnsServerAzureDns, Tag("AzureDns")]
    | Annotated[DnsServerBaiduCloud, Tag("BaiduCloud")]
    | Annotated[DnsServerBluecatV2, Tag("BluecatV2")]
    | Annotated[DnsServerClouDns, Tag("ClouDns")]
    | Annotated[DnsServerConstellix, Tag("Constellix")]
    | Annotated[DnsServerCpanel, Tag("Cpanel")]
    | Annotated[DnsServerCloud, Tag("Ddnss")]
    | Annotated[DnsServerDnsMadeEasy, Tag("DnsMadeEasy")]
    | Annotated[DnsServerDomeneshop, Tag("Domeneshop")]
    | Annotated[DnsServerCloud, Tag("Dreamhost")]
    | Annotated[DnsServerCloud, Tag("DuckDns")]
    | Annotated[DnsServerCloud, Tag("Dynu")]
    | Annotated[DnsServerEasyDns, Tag("EasyDns")]
    | Annotated[DnsServerEdgeDns, Tag("EdgeDns")]
    | Annotated[DnsServerExoscale, Tag("Exoscale")]
    | Annotated[DnsServerCloud, Tag("FreeMyIp")]
    | Annotated[DnsServerCloud, Tag("GandiV5")]
    | Annotated[DnsServerCloud, Tag("Gcore")]
    | Annotated[DnsServerGlesys, Tag("Glesys")]
    | Annotated[DnsServerGodaddy, Tag("Godaddy")]
    | Annotated[DnsServerCloud, Tag("Hetzner")]
    | Annotated[DnsServerCloud, Tag("HostingDe")]
    | Annotated[DnsServerCloud, Tag("Hostinger")]
    | Annotated[DnsServerHuaweiCloud, Tag("HuaweiCloud")]
    | Annotated[DnsServerHurricane, Tag("Hurricane")]
    | Annotated[DnsServerIbmCloud, Tag("IbmCloud")]
    | Annotated[DnsServerInfoblox, Tag("Infoblox")]
    | Annotated[DnsServerCloud, Tag("Infomaniak")]
    | Annotated[DnsServerInwx, Tag("Inwx")]
    | Annotated[DnsServerCloud, Tag("Ionos")]
    | Annotated[DnsServerCloud, Tag("Ipv64")]
    | Annotated[DnsServerJoker, Tag("Joker")]
    | Annotated[DnsServerLightsail, Tag("Lightsail")]
    | Annotated[DnsServerCloud, Tag("Linode")]
    | Annotated[DnsServerLuaDns, Tag("LuaDns")]
    | Annotated[DnsServerMythicBeasts, Tag("MythicBeasts")]
    | Annotated[DnsServerNamecheap, Tag("Namecheap")]
    | Annotated[DnsServerNameDotCom, Tag("NameDotCom")]
    | Annotated[DnsServerCloud, Tag("NameSilo")]
    | Annotated[DnsServerNetcup, Tag("Netcup")]
    | Annotated[DnsServerCloud, Tag("Netlify")]
    | Annotated[DnsServerNifcloud, Tag("Nifcloud")]
    | Annotated[DnsServerCloud, Tag("Ns1")]
    | Annotated[DnsServerOracleCloud, Tag("OracleCloud")]
    | Annotated[DnsServerPlesk, Tag("Plesk")]
    | Annotated[DnsServerCloud, Tag("Safedns")]
    | Annotated[DnsServerCloud, Tag("Scaleway")]
    | Annotated[DnsServerTencentCloud, Tag("TencentCloud")]
    | Annotated[DnsServerTransip, Tag("Transip")]
    | Annotated[DnsServerUltraDns, Tag("UltraDns")]
    | Annotated[DnsServerVercel, Tag("Vercel")]
    | Annotated[DnsServerVolcengine, Tag("Volcengine")]
    | Annotated[DnsServerCloud, Tag("Vultr")]
    | Annotated[DnsServerWebSupport, Tag("WebSupport")]
    | Annotated[DnsServerYandexCloud, Tag("YandexCloud")]
    | Annotated[DnsServerPowerDns, Tag("PowerDns")],
    BY_TYPE,
]
"""DnsServer of any variant, by its `@type`."""


class DnsServer(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a DNS server for automatic record management."""

    __data_type_name__: ClassVar[str] = "x:DnsServer"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "Tsig",
            "Cloudflare",
            "DigitalOcean",
            "DeSEC",
            "Ovh",
            "Bunny",
            "Porkbun",
            "Dnsimple",
            "Spaceship",
            "Route53",
            "GoogleCloudDns",
            "Alidns",
            "ArvanCloud",
            "Autodns",
            "AzureDns",
            "BaiduCloud",
            "BluecatV2",
            "ClouDns",
            "Constellix",
            "Cpanel",
            "Ddnss",
            "DnsMadeEasy",
            "Domeneshop",
            "Dreamhost",
            "DuckDns",
            "Dynu",
            "EasyDns",
            "EdgeDns",
            "Exoscale",
            "FreeMyIp",
            "GandiV5",
            "Gcore",
            "Glesys",
            "Godaddy",
            "Hetzner",
            "HostingDe",
            "Hostinger",
            "HuaweiCloud",
            "Hurricane",
            "IbmCloud",
            "Infoblox",
            "Infomaniak",
            "Inwx",
            "Ionos",
            "Ipv64",
            "Joker",
            "Lightsail",
            "Linode",
            "LuaDns",
            "MythicBeasts",
            "Namecheap",
            "NameDotCom",
            "NameSilo",
            "Netcup",
            "Netlify",
            "Nifcloud",
            "Ns1",
            "OracleCloud",
            "Plesk",
            "Safedns",
            "Scaleway",
            "TencentCloud",
            "Transip",
            "UltraDns",
            "Vercel",
            "Volcengine",
            "Vultr",
            "WebSupport",
            "YandexCloud",
            "PowerDns",
        ],
    ] = Reference(
        Literal[
            "Tsig",
            "Cloudflare",
            "DigitalOcean",
            "DeSEC",
            "Ovh",
            "Bunny",
            "Porkbun",
            "Dnsimple",
            "Spaceship",
            "Route53",
            "GoogleCloudDns",
            "Alidns",
            "ArvanCloud",
            "Autodns",
            "AzureDns",
            "BaiduCloud",
            "BluecatV2",
            "ClouDns",
            "Constellix",
            "Cpanel",
            "Ddnss",
            "DnsMadeEasy",
            "Domeneshop",
            "Dreamhost",
            "DuckDns",
            "Dynu",
            "EasyDns",
            "EdgeDns",
            "Exoscale",
            "FreeMyIp",
            "GandiV5",
            "Gcore",
            "Glesys",
            "Godaddy",
            "Hetzner",
            "HostingDe",
            "Hostinger",
            "HuaweiCloud",
            "Hurricane",
            "IbmCloud",
            "Infoblox",
            "Infomaniak",
            "Inwx",
            "Ionos",
            "Ipv64",
            "Joker",
            "Lightsail",
            "Linode",
            "LuaDns",
            "MythicBeasts",
            "Namecheap",
            "NameDotCom",
            "NameSilo",
            "Netcup",
            "Netlify",
            "Nifcloud",
            "Ns1",
            "OracleCloud",
            "Plesk",
            "Safedns",
            "Scaleway",
            "TencentCloud",
            "Transip",
            "UltraDns",
            "Vercel",
            "Volcengine",
            "Vultr",
            "WebSupport",
            "YandexCloud",
            "PowerDns",
        ],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    timeout: Reference[Self, int] = Reference(int, init=False)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, init=False)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, init=False)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, init=False)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, init=False)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    description: Reference[Self, str] = Reference(str, init=False)
    """Short description of this DNS server."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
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
    ) -> MethodChain[GetResponse[DnsServerVariant]]:
        """
        Fetch DnsServer objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[DnsServerVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, DnsServerVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy DnsServer objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
