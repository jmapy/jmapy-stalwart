# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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

from jmapy.capability.stalwart.common import Permissions, Roles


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


class Tenant(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines a tenant for multi-tenant environments with isolated resources and quotas.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:Tenant"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Name of the tenant."""
    logo: NullReference[Self, str] = NullReference(str, default=None)
    """URL or base64-encoded image representing the tenant."""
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
