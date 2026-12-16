# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID, UTCDate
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
from jmapy.orm.filtering import FilterCondition
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import (
    CredentialPermissions,
    CustomRoles,
    EmailAlias,
    EncryptionAtRest,
    Permissions,
    Roles,
)
from jmapy.capability.stalwart.enums import Locale, TimeZone


class StorageQuota(StrEnum):
    MAX_EMAILS = "maxEmails"
    """Maximum number of emails."""
    MAX_MAILBOXES = "maxMailboxes"
    """Maximum number of mailboxes."""
    MAX_EMAIL_SUBMISSIONS = "maxEmailSubmissions"
    """Maximum number of email submissions."""
    MAX_EMAIL_IDENTITIES = "maxEmailIdentities"
    """Maximum number of email identities."""
    MAX_PARTICIPANT_IDENTITIES = "maxParticipantIdentities"
    """Maximum number of participant identities."""
    MAX_SIEVE_SCRIPTS = "maxSieveScripts"
    """Maximum number of Sieve scripts."""
    MAX_PUSH_SUBSCRIPTIONS = "maxPushSubscriptions"
    """Maximum number of push subscriptions."""
    MAX_CALENDARS = "maxCalendars"
    """Maximum number of calendars."""
    MAX_CALENDAR_EVENTS = "maxCalendarEvents"
    """Maximum number of calendar events."""
    MAX_CALENDAR_EVENT_NOTIFICATIONS = "maxCalendarEventNotifications"
    """Maximum number of calendar event notifications."""
    MAX_ADDRESS_BOOKS = "maxAddressBooks"
    """Maximum number of address books."""
    MAX_CONTACT_CARDS = "maxContactCards"
    """Maximum number of contact cards."""
    MAX_FILES = "maxFiles"
    """Maximum number of files."""
    MAX_FOLDERS = "maxFolders"
    """Maximum number of folders."""
    MAX_MASKED_ADDRESSES = "maxMaskedAddresses"
    """Maximum number of masked email addresses."""
    MAX_APP_PASSWORDS = "maxAppPasswords"
    """Maximum number of app passwords."""
    MAX_API_KEYS = "maxApiKeys"
    """Maximum number of API keys."""
    MAX_PUBLIC_KEYS = "maxPublicKeys"
    """Maximum number of public keys."""
    MAX_DISK_QUOTA = "maxDiskQuota"
    """Maximum disk space allocated (bytes)."""


type AccountVariant = Annotated[
    Annotated[UserAccount, Tag("User")] | Annotated[GroupAccount, Tag("Group")],
    BY_TYPE,
]
"""Account of any variant, by its `@type`."""


type Credential = Annotated[
    Annotated[PasswordCredential, Tag("Password")]
    | Annotated[SecondaryCredential, Tag("AppPassword")]
    | Annotated[SecondaryCredential, Tag("ApiKey")],
    BY_TYPE,
]


type UserRoles = Annotated[
    Annotated[UserRolesUser, Tag("User")]
    | Annotated[UserRolesAdmin, Tag("Admin")]
    | Annotated[CustomRoles, Tag("Custom")],
    BY_TYPE,
]


class GroupAccount(DataType):
    """Group account."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Group"]] = Reference(
        Literal["Group"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """Name of the group, typically an email address local part."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier for the domain this group belongs to. This is used to determine the email
    address of the group, which is formed as name@domain.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the group."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this group belongs to.

    Enterprise feature.
    """
    roles: Reference[Self, Roles] = Reference(Roles, default=...)
    """Roles assigned to this group."""
    permissions: Reference[Self, Permissions] = Reference(Permissions, default=...)
    """Permissions assigned to this group."""
    aliases: DictReference[Self, str, EmailAlias] = DictReference(
        str, EmailAlias, default=...
    )
    """List of email aliases for the group."""
    quotas: DictReference[Self, StorageQuota | str, int] = DictReference(
        StorageQuota | str, int, default=...
    )
    """Quotas for different object types within this group."""
    locale: Reference[Self, Locale | str] = Reference(
        Locale | str, default=Locale.EN_US
    )
    """Preferred locale for the group."""
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """Preferred time zone for the account."""
    external_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Identifier assigned by an external provisioning client such as a SCIM identity
    provider.

    Enterprise feature.
    """
    email_address: Reference[Self, str] = Reference(str, init=False)
    """Email address of the group, formed as name@domain."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the account."""
    used_disk_quota: Reference[Self, int] = Reference(int, init=False)
    """Amount of disk space currently used by this account (bytes)."""


class PasswordCredential(DataType):
    """Password for authenticating to the account."""

    data_type: Reference[Self, Literal["Password"]] = Reference(
        Literal["Password"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    secret: Reference[Self, str] = Reference(str)
    """Secret value of the account."""
    otp_url: NullReference[Self, str] = NullReference(str, default=None)
    """OTP authentication URI for the account."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """Expiration date of the credential."""
    allowed_ips: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of allowed IP addresses or CIDR ranges for this credential."""
    credential_id: Reference[Self, str] = Reference(str, init=False)
    """Unique identifier for the credential."""


class SecondaryCredential(DataType):
    """App password for third-party applications or API key for programmatic access."""

    data_type: Reference[Self, Literal["AppPassword", "ApiKey"]] = Reference(
        Literal["AppPassword", "ApiKey"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Description of the credential."""
    permissions: Reference[Self, CredentialPermissions] = Reference(
        CredentialPermissions, default=...
    )
    """List of permissions assigned to this credential."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """Expiration date of the credential."""
    allowed_ips: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of allowed IP addresses or CIDR ranges for this credential."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the credential."""
    secret: Reference[Self, str] = Reference(str, init=False)
    """Secret value of the credential."""
    credential_id: Reference[Self, str] = Reference(str, init=False)
    """Unique identifier for the credential."""


class UserRolesUser(DataType):
    """User role."""

    data_type: Reference[Self, Literal["User"]] = Reference(
        Literal["User"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class UserRolesAdmin(DataType):
    """Administrator role."""

    data_type: Reference[Self, Literal["Admin"]] = Reference(
        Literal["Admin"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class UserAccount(DataType):
    """User account."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["User"]] = Reference(
        Literal["User"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """Name of the account, typically an email address local part."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier for the domain this account belongs to. This is used to determine the
    email address of the account, which is formed as name@domain.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the account."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this account belongs to.

    Enterprise feature.
    """
    credentials: DictReference[Self, str, Credential] = DictReference(
        str, Credential, default=...
    )
    """
    List of credential objects representing authentication methods for the account.
    """
    member_group_ids: DictReference[Self, ID, bool] = DictReference(
        ID, bool, default=...
    )
    """List of groups that this account is a member of."""
    roles: Reference[Self, UserRoles] = Reference(UserRoles, default=...)
    """Roles assigned to this user account."""
    permissions: Reference[Self, Permissions] = Reference(Permissions, default=...)
    """Permissions assigned to this account."""
    aliases: DictReference[Self, str, EmailAlias] = DictReference(
        str, EmailAlias, default=...
    )
    """List of email aliases for the account."""
    quotas: DictReference[Self, StorageQuota | str, int] = DictReference(
        StorageQuota | str, int, default=...
    )
    """Quotas for different object types within this account."""
    locale: Reference[Self, Locale | str] = Reference(
        Locale | str, default=Locale.EN_US
    )
    """Preferred locale for the account."""
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """Preferred time zone for the account."""
    encryption_at_rest: Reference[Self, EncryptionAtRest] = Reference(
        EncryptionAtRest, default=...
    )
    """Encryption-at-rest settings for the account."""
    external_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Identifier assigned by an external provisioning client such as a SCIM identity
    provider.

    Enterprise feature.
    """
    email_address: Reference[Self, str] = Reference(str, init=False)
    """Email address for the user account, formed as name@domain."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the account."""
    used_disk_quota: Reference[Self, int] = Reference(int, init=False)
    """Amount of disk space currently used by this account (bytes)."""


class Account(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a user or group account for authentication and email access."""

    __data_type_name__: ClassVar[str] = "x:Account"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["User", "Group"]] = Reference(
        Literal["User", "Group"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    email_address: Reference[Self, str] = Reference(str, init=False)
    """Email address for the user account, formed as name@domain."""
    name: Reference[Self, str] = Reference(str, init=False)
    """Name of the account, typically an email address local part."""
    domain_id: Reference[Self, ID] = Reference(ID, init=False)
    """
    Identifier for the domain this account belongs to. This is used to determine the
    email address of the account, which is formed as name@domain.
    """
    description: NullReference[Self, str] = NullReference(str, init=False)
    """Description of the account."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """
    Identifier for the tenant this account belongs to.

    Enterprise feature.
    """
    permissions: Reference[Self, Permissions] = Reference(Permissions, init=False)
    """Permissions assigned to this account."""
    aliases: DictReference[Self, str, EmailAlias] = DictReference(
        str, EmailAlias, init=False
    )
    """List of email aliases for the account."""
    quotas: DictReference[Self, StorageQuota | str, int] = DictReference(
        StorageQuota | str, int, init=False
    )
    """Quotas for different object types within this account."""
    locale: Reference[Self, Locale | str] = Reference(Locale | str, init=False)
    """Preferred locale for the account."""
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, init=False
    )
    """Preferred time zone for the account."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the account."""
    used_disk_quota: Reference[Self, int] = Reference(int, init=False)
    """Amount of disk space currently used by this account (bytes)."""
    external_id: NullReference[Self, str] = NullReference(str, init=False)
    """
    Identifier assigned by an external provisioning client such as a SCIM identity
    provider.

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
    ) -> MethodChain[GetResponse[AccountVariant]]:
        """
        Fetch Account objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[AccountVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, AccountVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy Account objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
