# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from jmapy.orm.filtering import FilterCondition
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import BrandText, Expression, PublicLink
from jmapy.capability.stalwart.enums import (
    BrandColorScheme,
    BrandCorners,
    BrandFont,
    DnsRecordType,
    Locale,
)


class DkimRsaKeySize(StrEnum):
    RSA2048 = "rsa2048"
    """2048 bits."""
    RSA3072 = "rsa3072"
    """3072 bits."""
    RSA4096 = "rsa4096"
    """4096 bits."""


class DkimSignatureType(StrEnum):
    DKIM1_ED25519_SHA256 = "Dkim1Ed25519Sha256"
    """DKIM1 (Ed25519 SHA-256)."""
    DKIM1_RSA_SHA256 = "Dkim1RsaSha256"
    """DKIM1 (RSA SHA-256)."""
    DKIM2_ED25519_SHA256 = "Dkim2Ed25519Sha256"
    """DKIM2 (Ed25519 SHA-256)."""
    DKIM2_RSA_SHA256 = "Dkim2RsaSha256"
    """DKIM2 (RSA SHA-256)."""
    DKIM2_ML_DSA44 = "Dkim2MlDsa44"
    """DKIM2 (ML-DSA-44)."""


type SubAddressing = Annotated[
    Annotated[SubAddressingEnabled, Tag("Enabled")]
    | Annotated[SubAddressingCustom, Tag("Custom")]
    | Annotated[SubAddressingDisabled, Tag("Disabled")],
    BY_TYPE,
]


type DkimManagement = Annotated[
    Annotated[DkimManagementProperties, Tag("Automatic")]
    | Annotated[DkimManagementManual, Tag("Manual")],
    BY_TYPE,
]


type CertificateManagement = Annotated[
    Annotated[CertificateManagementManual, Tag("Manual")]
    | Annotated[CertificateManagementProperties, Tag("Automatic")],
    BY_TYPE,
]


type DnsManagement = Annotated[
    Annotated[DnsManagementManual, Tag("Manual")]
    | Annotated[DnsManagementProperties, Tag("Automatic")],
    BY_TYPE,
]


class SubAddressingEnabled(DataType):
    """Enable sub-addressing."""

    data_type: Reference[Self, Literal["Enabled"]] = Reference(
        Literal["Enabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SubAddressingCustom(DataType):
    """Enable custom sub-addressing."""

    data_type: Reference[Self, Literal["Custom"]] = Reference(
        Literal["Custom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    custom_rule: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that defines custom sub-addressing rules for the domain."""


class SubAddressingDisabled(DataType):
    """Disable sub-addressing."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class DkimManagementProperties(DataType):
    """Automatic DKIM management."""

    data_type: Reference[Self, Literal["Automatic"]] = Reference(
        Literal["Automatic"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    algorithms: DictReference[Self, DkimSignatureType | str, bool] = DictReference(
        DkimSignatureType | str, bool, default=...
    )
    """List of signing algorithms to use when generating new DKIM keys."""
    selector_template: Reference[Self, str] = Reference(
        str, default="v{version}-{algorithm}-{date-%Y%m%d}"
    )
    """
    Template for generating DKIM selectors during key rotation. Supported variables: -
    `{algorithm}`: signing algorithm in lowercase (`rsa`, `ed25519`, `mldsa44`) -
    `{hash}`: hash algorithm (`sha256`, or `none` for ML-DSA-44) - `{version}`: DKIM
    version number (`1`, `2`) - `{date-<fmt>}`: current UTC date formatted with strftime
    specifiers (e.g. `{date-%Y%m%d}`) - `{epoch}`: current UTC unix timestamp -
    `{random}`: random 8-character alphanumeric string.
    """
    rsa_key_size: Reference[Self, DkimRsaKeySize | str] = Reference(
        DkimRsaKeySize | str, default=DkimRsaKeySize.RSA2048
    )
    """
    Size of the RSA keys generated for the RSA signing algorithms. New sizes apply to
    keys created from then on, at the next rotation or when an RSA algorithm is added.
    """
    rotate_after: Reference[Self, int] = Reference(int, default=7776000000)
    """
    How often to rotate DKIM keys. Requires automatic DNS management to be enabled for
    the domain.

    In milliseconds.
    """
    retire_after: Reference[Self, int] = Reference(int, default=604800000)
    """
    How long to keep the old key's DNS record published after rotation before removing
    it. Requires automatic DNS management.

    In milliseconds.
    """
    delete_after: Reference[Self, int] = Reference(int, default=2592000000)
    """
    How long to retain old DKIM keys on the server after their DNS record has been
    removed before deleting them permanently. Requires automatic DNS management.

    In milliseconds.
    """


class DkimManagementManual(DataType):
    """Manual DKIM management."""

    data_type: Reference[Self, Literal["Manual"]] = Reference(
        Literal["Manual"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class CertificateManagementManual(DataType):
    """Manual TLS certificate management."""

    data_type: Reference[Self, Literal["Manual"]] = Reference(
        Literal["Manual"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class CertificateManagementProperties(DataType):
    """ACME TLS certificate management."""

    data_type: Reference[Self, Literal["Automatic"]] = Reference(
        Literal["Automatic"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    acme_provider_id: Reference[Self, ID] = Reference(ID)
    """Identifier for the ACME provider managing certificates for this domain."""
    subject_alternative_names: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    Hostnames to include in the certificate as Subject Alternative Names (SANs),
    replacing the default names. Enter hostnames only (e.g. `mta-sts`, `autoconfig`),
    the domain is appended automatically. Entries containing a dot are used as written.
    To include the apex domain, enter it in full (e.g. `example.org`). Leave empty to
    use the default names: the domain and a wildcard with DNS-01, otherwise the names
    Stalwart serves under the domain.
    """


class DnsManagementManual(DataType):
    """Manual DNS management."""

    data_type: Reference[Self, Literal["Manual"]] = Reference(
        Literal["Manual"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class DnsManagementProperties(DataType):
    """Automatic DNS management."""

    data_type: Reference[Self, Literal["Automatic"]] = Reference(
        Literal["Automatic"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    dns_server_id: Reference[Self, ID] = Reference(ID)
    """Identifier for the DNS server provider managing DNS records for this domain."""
    origin: NullReference[Self, str] = NullReference(str, default=None)
    """
    Origin domain used to determine the correct DNS zone for managing records. For
    example, if the domain is "sub.example.com" and DNS records should be managed in the
    "example.com" zone, set the origin to "example.com". Leave empty to use the domain
    name itself as the zone origin.
    """
    publish_records: DictReference[Self, DnsRecordType | str, bool] = DictReference(
        DnsRecordType | str, bool, default=...
    )
    """Which DNS record types should be automatically published and kept in sync."""
    allow_subdomain_signing: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether DKIM2 signatures made by a subdomain of this domain may make From addresses
    at this domain authentic. When disabled, this server does not DKIM2-sign messages
    from this domain with a subdomain, and the DKIM2 domain policy record is published
    with the strict flag when the dkim2Policy record type is selected. With manual DNS
    management, the policy record found in DNS decides instead.
    """


class Brand(DataType):
    display_name: NullReference[Self, str] = NullReference(str, default=None)
    """
    Name shown in the brand bar, page titles and as the sender name of system emails.

    Enterprise feature.
    """
    logo: NullReference[Self, str] = NullReference(str, default=None)
    """
    URL or base64-encoded logo for light backgrounds (PNG, JPEG, WebP or SVG, up to 256
    KB).

    Enterprise feature.
    """
    logo_dark: NullReference[Self, str] = NullReference(str, default=None)
    """
    URL or base64-encoded logo for dark backgrounds. When empty, the light logo is used.

    Enterprise feature.
    """
    icon: NullReference[Self, str] = NullReference(str, default=None)
    """
    URL or base64-encoded square PNG used as the favicon and as the logo in emails, at
    least 128x128 pixels and up to 64 KB. When empty, it is derived from the logo on
    pages and the built-in icon is used in emails.

    Enterprise feature.
    """
    accent_color: NullReference[Self, str] = NullReference(str, default=None)
    """
    Accent colour of buttons, links and highlights in light mode and in emails. Text on
    it is black or white, whichever has the higher contrast.

    Enterprise feature.
    """
    accent_color_dark: NullReference[Self, str] = NullReference(str, default=None)
    """
    Accent colour in dark mode. When empty, a lighter shade of the light accent is used.

    Enterprise feature.
    """
    font: NullReference[Self, BrandFont | str] = NullReference(
        BrandFont | str, default=None
    )
    """
    Typeface of the public pages. Emails always use the system typeface.

    Enterprise feature.
    """
    corners: NullReference[Self, BrandCorners | str] = NullReference(
        BrandCorners | str, default=None
    )
    """
    Corner style of buttons, inputs and cards.

    Enterprise feature.
    """
    color_scheme: NullReference[Self, BrandColorScheme | str] = NullReference(
        BrandColorScheme | str, default=None
    )
    """
    Colour scheme of the public pages before the visitor picks one.

    Enterprise feature.
    """
    footer_text: NullReference[Self, str] = NullReference(str, default=None)
    """
    Short text shown in the footer of public pages and emails, such as the company name
    and registration number.
    """
    links: DictReference[Self, str, PublicLink] = DictReference(
        str, PublicLink, default=...
    )
    """
    Links shown in the footer and about page of public pages and in email footers, such
    as the privacy notice, imprint, terms or support. When empty, the links of the level
    above are used.
    """
    cookie_notice: NullReference[Self, str] = NullReference(str, default=None)
    """Cookie notice shown on the first visit to a public page."""
    hide_powered_by: NullReference[Self, bool] = NullReference(bool, default=None)
    """
    Hide the Powered by Stalwart footer.

    Enterprise feature.
    """
    translations: DictReference[Self, Locale | str, BrandText] = DictReference(
        Locale | str, BrandText, default=...
    )
    """
    Display name, footer text and cookie notice in other languages. Visitors and email
    recipients get the translation of their language, then of another region of it, then
    the fields above. Each translated field follows the access of its field.
    """


class Domain(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an email domain and its DNS, DKIM, and TLS certificate settings."""

    __data_type_name__: ClassVar[str] = "x:Domain"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Domain name."""
    aliases: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of additional domain names that are aliases of this domain."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether this domain is enabled."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this domain belongs to.

    Enterprise feature.
    """
    directory_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the directory where accounts for this domain are stored, or null to
    use the internal directory.

    Enterprise feature.
    """
    allow_scim_provisioning: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether external SCIM clients may provision accounts in this domain. When enabled,
    SCIM becomes authoritative for accounts in this domain and just-in-time directory
    provisioning no longer modifies them.

    Enterprise feature.
    """
    catch_all_address: NullReference[Self, str] = NullReference(str, default=None)
    """
    Catch-all email address that receives messages addressed to unknown local
    recipients.
    """
    sub_addressing: Reference[Self, SubAddressing] = Reference(
        SubAddressing, default=...
    )
    """Whether sub-addressing (plus addressing) is enabled for the domain."""
    allow_relaying: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to allow relaying for non-local recipients, useful in split delivery
    scenarios.
    """
    dkim_management: Reference[Self, DkimManagement] = Reference(
        DkimManagement, default=...
    )
    """
    Whether DKIM keys for this domain are managed manually or automatically by the
    server.
    """
    certificate_management: Reference[Self, CertificateManagement] = Reference(
        CertificateManagement, default=...
    )
    """
    Whether TLS certificates for this domain are managed manually or automatically by an
    ACME provider.
    """
    dns_management: Reference[Self, DnsManagement] = Reference(
        DnsManagement, default=...
    )
    """
    Whether DNS records for this domain are managed manually or automatically by a DNS
    provider.
    """
    report_address_uri: NullReference[Self, str] = NullReference(
        str, default="mailto:postmaster"
    )
    """
    Email address to receive DMARC, TLS-RPT and CAA reports for this domain, or null to
    not receive reports.
    """
    public_hostname: NullReference[Self, str] = NullReference(str, default=None)
    """
    Host name that serves this domain's public pages, such as booking and poll pages,
    for example pages.example.com. Links on it omit the domain.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the domain."""
    branding: Reference[Self, Brand] = Reference(Brand, default=...)
    """
    Branding of this domain's login and public pages and of the emails of its accounts;
    empty fields use the tenant and server branding.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the domain."""
    dns_zone_file: Reference[Self, str] = Reference(str, init=False)
    """Current DNS zone data for the domain."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
