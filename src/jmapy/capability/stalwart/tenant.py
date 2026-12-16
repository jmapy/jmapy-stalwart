# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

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

from jmapy.capability.stalwart.common import BrandText, Permissions, PublicLink, Roles
from jmapy.capability.stalwart.enums import (
    BrandColorScheme,
    BrandCorners,
    BrandField,
    BrandFieldAccess,
    BrandFont,
    Locale,
)


class TenantStorageQuota(StrEnum):
    MAX_ACCOUNTS = "maxAccounts"
    """Maximum number of accounts."""
    MAX_GROUPS = "maxGroups"
    """Maximum number of groups."""
    MAX_DOMAINS = "maxDomains"
    """Maximum number of domains."""
    MAX_MAILING_LISTS = "maxMailingLists"
    """Maximum number of mailing lists."""
    MAX_ROLES = "maxRoles"
    """Maximum number of roles."""
    MAX_OAUTH_CLIENTS = "maxOauthClients"
    """Maximum number of OAuth clients."""
    MAX_DKIM_KEYS = "maxDkimKeys"
    """Maximum number of DKIM keys."""
    MAX_DNS_SERVERS = "maxDnsServers"
    """Maximum number of DNS servers."""
    MAX_DIRECTORIES = "maxDirectories"
    """Maximum number of external directories."""
    MAX_ACME_PROVIDERS = "maxAcmeProviders"
    """Maximum number of ACME providers."""
    MAX_DISK_QUOTA = "maxDiskQuota"
    """Maximum disk space allocated (bytes)."""
    MAX_VIDEO_PROVIDERS = "maxVideoProviders"
    """Maximum number of video providers."""


class ManagedBrand(DataType):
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
    field_access: DictReference[Self, BrandField | str, BrandFieldAccess | str] = (
        DictReference(BrandField | str, BrandFieldAccess | str, default=...)
    )
    """
    Who below this level may change each field. A field without an entry keeps the
    access set above, or at server level can be changed by tenant and domain
    administrators. A level cannot change the access of a field locked above it.

    Enterprise feature.
    """


class Tenant(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines a tenant for multi-tenant environments with isolated resources and quotas.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:Tenant"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Name of the tenant, unique across the server."""
    branding: Reference[Self, ManagedBrand] = Reference(ManagedBrand, default=...)
    """
    Branding of the tenant's login and public pages and of its emails; empty fields use
    the server branding.
    """
    default_video_provider_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Video provider used when a booking page or poll of the tenant's accounts asks for
    the default video room and the account sets no usable one. When empty or disabled,
    the server's default provider is used.
    """
    roles: Reference[Self, Roles] = Reference(Roles, default=...)
    """Roles assigned to this tenant."""
    permissions: Reference[Self, Permissions] = Reference(Permissions, default=...)
    """Permissions assigned to this tenant."""
    quotas: DictReference[Self, TenantStorageQuota | str, int] = DictReference(
        TenantStorageQuota | str, int, default=...
    )
    """Quotas for different object types within this tenant."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the tenant."""
    used_disk_quota: Reference[Self, int] = Reference(int, init=False)
    """Amount of disk space currently used by this tenant (bytes)."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
