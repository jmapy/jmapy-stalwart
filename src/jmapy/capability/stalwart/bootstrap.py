# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.blob_store import BlobStoreVariant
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
    LdapDirectory,
    OidcDirectory,
    SqlDirectory,
)
from jmapy.capability.stalwart.data.data_store import DataStoreVariant
from jmapy.capability.stalwart.in_memory_store import InMemoryStoreVariant
from jmapy.capability.stalwart.search.search_store import SearchStoreVariant
from jmapy.capability.stalwart.tracer import TracerVariant

type DirectoryBootstrap = Annotated[
    Annotated[DirectoryBootstrapInternal, Tag("Internal")]
    | Annotated[LdapDirectory, Tag("Ldap")]
    | Annotated[SqlDirectory, Tag("Sql")]
    | Annotated[OidcDirectory, Tag("Oidc")],
    BY_TYPE,
]


type DnsServerBootstrap = Annotated[
    Annotated[DnsServerBootstrapManual, Tag("Manual")]
    | Annotated[DnsServerTsig, Tag("Tsig")]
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


class DirectoryBootstrapInternal(DataType):
    """Use the internal directory."""

    data_type: Reference[Self, Literal["Internal"]] = Reference(
        Literal["Internal"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class DnsServerBootstrapManual(DataType):
    """Manual DNS server management."""

    data_type: Reference[Self, Literal["Manual"]] = Reference(
        Literal["Manual"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class Bootstrap(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Initial setup shown the first time Stalwart starts.

    Configures the server's identity, storage, user accounts, logging, and DNS
    management.
    """

    __data_type_name__: ClassVar[str] = "x:Bootstrap"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    default_hostname: Reference[Self, str] = Reference(str)
    """
    The public hostname this server answers to, for example mail.example.com. Used in
    SMTP greetings, outgoing message headers, and TLS certificate requests.
    """
    default_domain: Reference[Self, str] = Reference(str)
    """
    The primary email domain this installation will serve, for example example.com.
    Additional domains can be added at any time after setup.
    """
    request_tls_certificate: Reference[Self, bool] = Reference(bool, default=True)
    """
    Automatically obtain a free TLS certificate for the server hostname from Let's
    Encrypt using the ACME protocol, so clients can connect securely out of the box.
    Turn this off if you plan to install a certificate manually.
    """
    generate_dkim_keys: Reference[Self, bool] = Reference(bool, default=True)
    """
    Generate DKIM signing keys for the default domain. DKIM cryptographically signs
    outgoing mail and significantly improves the chances that messages reach the
    recipient's inbox instead of spam. Turn this off only if you plan to manage DKIM
    keys yourself.
    """
    data_store: Reference[Self, DataStoreVariant] = Reference(
        DataStoreVariant, default=...
    )
    """
    Where structured data is kept: email metadata, calendars, contacts, mailbox state,
    and server settings. RocksDB is recommended for single-node installations;
    PostgreSQL, MySQL, SQLite, and FoundationDB are also supported.
    """
    blob_store: Reference[Self, BlobStoreVariant] = Reference(
        BlobStoreVariant, default=...
    )
    """
    Where the raw content of email messages, attachments, and other large files is
    stored. Leave as default to reuse the data store, or point to an object storage
    service such as S3 for larger deployments.
    """
    search_store: Reference[Self, SearchStoreVariant] = Reference(
        SearchStoreVariant, default=...
    )
    """
    Where the full-text search index is kept, so users can search across message bodies
    and attachments. Leave as default to reuse the data store, or point to a dedicated
    search backend for larger deployments.
    """
    in_memory_store: Reference[Self, InMemoryStoreVariant] = Reference(
        InMemoryStoreVariant, default=...
    )
    """
    Where short-lived data lives: session caches, rate-limit counters, and temporary
    tokens. Leave as default to keep this data in the memory of the server process, or
    point to Stalwart Keep or Redis for multi-node deployments.
    """
    directory: Reference[Self, DirectoryBootstrap] = Reference(
        DirectoryBootstrap, default=...
    )
    """
    Where user accounts and credentials come from. The internal directory is recommended
    for ease of setup and management through the WebUI, but external OIDC or LDAP
    directories can be used for single sign-on and user provisioning in larger
    organizations.
    """
    tracer: Reference[Self, TracerVariant] = Reference(TracerVariant, default=...)
    """
    Where the server writes log messages, traces, and diagnostic events. Defaults to log
    files on disk; remote destinations such as OpenTelemetry or webhooks can be added
    after setup.
    """
    dns_server: Reference[Self, DnsServerBootstrap] = Reference(
        DnsServerBootstrap, default=...
    )
    """
    Optionally automate the DNS records your mail server needs (SPF, DKIM, DMARC, and
    more) by connecting to your DNS provider's API. Leave as manual unless your DNS is
    hosted by a supported provider; this can always be enabled later.
    """
    publish_mx: Reference[Self, bool] = Reference(bool, default=...)
    """
    With automatic DNS management, also publish the MX record, which directs all
    incoming mail for the default domain to this server and replaces any MX records at
    the domain. Enable it when this server is to receive the domain's mail from now on.
    When left off, the SPF, DMARC and MTA-STS records are held back as well, because
    they describe the server that receives the domain's mail; add them to the domain's
    published records once the MX record points to this server. Has no effect with
    manual DNS management.
    """
    secret: Reference[Self, str] = Reference(str, init=False)
    """The password for the administrator account, generated by the server."""
    username: Reference[Self, str] = Reference(str, init=False)
    """The email address of administrator, generated by the server."""
