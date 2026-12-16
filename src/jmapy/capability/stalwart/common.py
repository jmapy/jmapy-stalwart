# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import Annotated, Literal, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, DictReference, NullReference, Reference
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.enums import (
    AzureEnvironment,
    DkimAuthResult,
    DmarcActionDisposition,
    DmarcAlignment,
    DmarcDiscovery,
    DmarcDisposition,
    DmarcPolicyOverride,
    DmarcResult,
    FailureReportingOption,
    FoundationDbProtocol,
    HeaderProtection,
    IpProtocol,
    KeepStreamMode,
    Locale,
    OidcIntrospectionAuth,
    OidcOpaqueTokenValidation,
    OidcUnscopedTokenPolicy,
    OvhEndpoint,
    Permission,
    PostgreSqlRecyclingMethod,
    PublicLinkKind,
    RedisProtocol,
    SpfAuthResult,
    SpfDomainScope,
    TlsPolicyType,
    TlsResultType,
    TsigAlgorithm,
    Weekday,
)

type Permissions = Annotated[
    Annotated[PermissionsInherit, Tag("Inherit")]
    | Annotated[PermissionsList, Tag("Merge")]
    | Annotated[PermissionsList, Tag("Replace")],
    BY_TYPE,
]


type EncryptionAtRest = Annotated[
    Annotated[EncryptionAtRestDisabled, Tag("Disabled")]
    | Annotated[EncryptionSettings, Tag("Enabled")],
    BY_TYPE,
]


type Roles = Annotated[
    Annotated[RolesDefault, Tag("Default")] | Annotated[CustomRoles, Tag("Custom")],
    BY_TYPE,
]


type CredentialPermissions = Annotated[
    Annotated[CredentialPermissionsInherit, Tag("Inherit")]
    | Annotated[CredentialPermissionsList, Tag("Disable")]
    | Annotated[CredentialPermissionsList, Tag("Replace")],
    BY_TYPE,
]


type SecretKeyOptional = Annotated[
    Annotated[SecretKeyOptionalNone, Tag("None")]
    | Annotated[SecretKeyValue, Tag("Value")]
    | Annotated[SecretKeyEnvironmentVariable, Tag("EnvironmentVariable")]
    | Annotated[SecretKeyFile, Tag("File")],
    BY_TYPE,
]


type HttpAuth = Annotated[
    Annotated[HttpAuthUnauthenticated, Tag("Unauthenticated")]
    | Annotated[HttpAuthBasic, Tag("Basic")]
    | Annotated[HttpAuthBearer, Tag("Bearer")],
    BY_TYPE,
]


type SecretKey = Annotated[
    Annotated[SecretKeyValue, Tag("Value")]
    | Annotated[SecretKeyEnvironmentVariable, Tag("EnvironmentVariable")]
    | Annotated[SecretKeyFile, Tag("File")],
    BY_TYPE,
]


type S3StoreRegion = Annotated[
    Annotated[S3StoreRegionUsEast1, Tag("UsEast1")]
    | Annotated[S3StoreRegionUsEast2, Tag("UsEast2")]
    | Annotated[S3StoreRegionUsWest1, Tag("UsWest1")]
    | Annotated[S3StoreRegionUsWest2, Tag("UsWest2")]
    | Annotated[S3StoreRegionCaCentral1, Tag("CaCentral1")]
    | Annotated[S3StoreRegionAfSouth1, Tag("AfSouth1")]
    | Annotated[S3StoreRegionApEast1, Tag("ApEast1")]
    | Annotated[S3StoreRegionApSouth1, Tag("ApSouth1")]
    | Annotated[S3StoreRegionApNortheast1, Tag("ApNortheast1")]
    | Annotated[S3StoreRegionApNortheast2, Tag("ApNortheast2")]
    | Annotated[S3StoreRegionApNortheast3, Tag("ApNortheast3")]
    | Annotated[S3StoreRegionApSoutheast1, Tag("ApSoutheast1")]
    | Annotated[S3StoreRegionApSoutheast2, Tag("ApSoutheast2")]
    | Annotated[S3StoreRegionCnNorth1, Tag("CnNorth1")]
    | Annotated[S3StoreRegionCnNorthwest1, Tag("CnNorthwest1")]
    | Annotated[S3StoreRegionEuNorth1, Tag("EuNorth1")]
    | Annotated[S3StoreRegionEuCentral1, Tag("EuCentral1")]
    | Annotated[S3StoreRegionEuCentral2, Tag("EuCentral2")]
    | Annotated[S3StoreRegionEuWest1, Tag("EuWest1")]
    | Annotated[S3StoreRegionEuWest2, Tag("EuWest2")]
    | Annotated[S3StoreRegionEuWest3, Tag("EuWest3")]
    | Annotated[S3StoreRegionIlCentral1, Tag("IlCentral1")]
    | Annotated[S3StoreRegionMeSouth1, Tag("MeSouth1")]
    | Annotated[S3StoreRegionSaEast1, Tag("SaEast1")]
    | Annotated[S3StoreRegionDoNyc3, Tag("DoNyc3")]
    | Annotated[S3StoreRegionDoAms3, Tag("DoAms3")]
    | Annotated[S3StoreRegionDoSgp1, Tag("DoSgp1")]
    | Annotated[S3StoreRegionDoFra1, Tag("DoFra1")]
    | Annotated[S3StoreRegionYandex, Tag("Yandex")]
    | Annotated[S3StoreRegionWaUsEast1, Tag("WaUsEast1")]
    | Annotated[S3StoreRegionWaUsEast2, Tag("WaUsEast2")]
    | Annotated[S3StoreRegionWaUsCentral1, Tag("WaUsCentral1")]
    | Annotated[S3StoreRegionWaUsWest1, Tag("WaUsWest1")]
    | Annotated[S3StoreRegionWaCaCentral1, Tag("WaCaCentral1")]
    | Annotated[S3StoreRegionWaEuCentral1, Tag("WaEuCentral1")]
    | Annotated[S3StoreRegionWaEuCentral2, Tag("WaEuCentral2")]
    | Annotated[S3StoreRegionWaEuWest1, Tag("WaEuWest1")]
    | Annotated[S3StoreRegionWaEuWest2, Tag("WaEuWest2")]
    | Annotated[S3StoreRegionWaApNortheast1, Tag("WaApNortheast1")]
    | Annotated[S3StoreRegionWaApNortheast2, Tag("WaApNortheast2")]
    | Annotated[S3StoreRegionWaApSoutheast1, Tag("WaApSoutheast1")]
    | Annotated[S3StoreRegionWaApSoutheast2, Tag("WaApSoutheast2")]
    | Annotated[S3StoreCustomRegion, Tag("Custom")],
    BY_TYPE,
]


type PublicStringOptional = Annotated[
    Annotated[PublicStringOptionalNone, Tag("None")]
    | Annotated[PublicStringValue, Tag("Value")]
    | Annotated[SecretKeyEnvironmentVariable, Tag("EnvironmentVariable")]
    | Annotated[SecretKeyFile, Tag("File")],
    BY_TYPE,
]


type AzureAuth = Annotated[
    Annotated[AzureAuthSharedKey, Tag("SharedKey")]
    | Annotated[AzureAuthSasToken, Tag("SasToken")]
    | Annotated[AzureAuthClientSecret, Tag("ClientSecret")]
    | Annotated[AzureAuthManagedIdentity, Tag("ManagedIdentity")]
    | Annotated[AzureAuthWorkloadIdentity, Tag("WorkloadIdentity")],
    BY_TYPE,
]


type FoundationDbCluster = Annotated[
    Annotated[FoundationDbClusterFile, Tag("File")]
    | Annotated[FoundationDbClusterManual, Tag("Manual")],
    BY_TYPE,
]


type FoundationDbTls = Annotated[
    Annotated[FoundationDbTlsDefault, Tag("Default")]
    | Annotated[FoundationDbTlsManual, Tag("Manual")],
    BY_TYPE,
]


type TlsClientSettings = Annotated[
    Annotated[TlsClientSettingsDefault, Tag("Default")]
    | Annotated[TlsClientSettingsCustom, Tag("Custom")],
    BY_TYPE,
]


type PublicTextOptional = Annotated[
    Annotated[PublicTextOptionalNone, Tag("None")]
    | Annotated[PublicTextValue, Tag("Text")]
    | Annotated[SecretKeyEnvironmentVariable, Tag("EnvironmentVariable")]
    | Annotated[SecretKeyFile, Tag("File")],
    BY_TYPE,
]


type SecretTextOptional = Annotated[
    Annotated[SecretTextOptionalNone, Tag("None")]
    | Annotated[SecretTextValue, Tag("Text")]
    | Annotated[SecretKeyEnvironmentVariable, Tag("EnvironmentVariable")]
    | Annotated[SecretKeyFile, Tag("File")],
    BY_TYPE,
]


type ConferenceSetting = Annotated[
    Annotated[ConferenceSettingDefault, Tag("Default")]
    | Annotated[ConferenceProvider, Tag("Provider")]
    | Annotated[ConferenceLink, Tag("Link")],
    BY_TYPE,
]


type SqlAuthStore = Annotated[
    Annotated[SqlAuthStoreDefault, Tag("Default")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")]
    | Annotated[SqliteStore, Tag("Sqlite")],
    BY_TYPE,
]


type SecretText = Annotated[
    Annotated[SecretTextValue, Tag("Text")]
    | Annotated[SecretKeyEnvironmentVariable, Tag("EnvironmentVariable")]
    | Annotated[SecretKeyFile, Tag("File")],
    BY_TYPE,
]


type JokerAuth = Annotated[
    Annotated[JokerAuthApiKey, Tag("ApiKey")]
    | Annotated[JokerAuthUsernamePassword, Tag("UsernamePassword")],
    BY_TYPE,
]


type KeepTls = Annotated[
    Annotated[KeepTlsDisabled, Tag("Disabled")]
    | Annotated[KeepTlsRawPublicKeys, Tag("RawPublicKeys")]
    | Annotated[KeepTlsAuthority, Tag("Authority")],
    BY_TYPE,
]


type PublicText = Annotated[
    Annotated[PublicTextValue, Tag("Text")]
    | Annotated[SecretKeyEnvironmentVariable, Tag("EnvironmentVariable")]
    | Annotated[SecretKeyFile, Tag("File")],
    BY_TYPE,
]


type InMemoryStoreBase = Annotated[
    Annotated[RedisStore, Tag("Redis")]
    | Annotated[RedisClusterStore, Tag("RedisCluster")]
    | Annotated[RedisSentinelStore, Tag("RedisSentinel")],
    BY_TYPE,
]


class CustomRoles(DataType):
    """Custom role."""

    data_type: Reference[Self, Literal["Custom"]] = Reference(
        Literal["Custom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    role_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """List of roles assigned to this principal."""


class PermissionsInherit(DataType):
    """Inherited permissions."""

    data_type: Reference[Self, Literal["Inherit"]] = Reference(
        Literal["Inherit"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class PermissionsList(DataType):
    """
    A `PermissionsList`.

    Permissions are combined with inherited permissions or Permissions replace all
    inherited permissions.
    """

    data_type: Reference[Self, Literal["Merge", "Replace"]] = Reference(
        Literal["Merge", "Replace"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    enabled_permissions: DictReference[Self, Permission | str, bool] = DictReference(
        Permission | str, bool, default=...
    )
    """List of permissions that are explicitly enabled."""
    disabled_permissions: DictReference[Self, Permission | str, bool] = DictReference(
        Permission | str, bool, default=...
    )
    """
    List of permissions that are explicitly disabled, even if they would be inherited
    through other roles or groups. This takes precedence over enabled permissions.
    """


class EmailAlias(DataType):
    name: Reference[Self, str] = Reference(str)
    """The local part of the email alias (the part before the @ symbol)."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """Identifier for the domain of the email alias (the part after the @ symbol)."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the email alias."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether this email alias is enabled."""


class EncryptionAtRestDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class EncryptionSettings(DataType):
    """Enabled."""

    data_type: Reference[Self, Literal["Enabled"]] = Reference(
        Literal["Enabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    public_key: Reference[Self, ID] = Reference(ID)
    """Public key used for encrypting emails."""
    header_protection: Reference[Self, HeaderProtection | str] = Reference(
        HeaderProtection | str, default=HeaderProtection.NO_CONFIDENTIALITY
    )
    """
    Whether message headers are also protected inside the encrypted part (Subject hiding
    is not available at rest).
    """
    encrypt_on_append: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to encrypt emails when they are appended to mailboxes."""
    allow_spam_training: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to allow training the spam classifier with plaintext emails before
    encryption.
    """


class RolesDefault(DataType):
    """Default role."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class CredentialPermissionsInherit(DataType):
    """Same permissions as account."""

    data_type: Reference[Self, Literal["Inherit"]] = Reference(
        Literal["Inherit"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class CredentialPermissionsList(DataType):
    """Disable some permissions or Replace all permissions."""

    data_type: Reference[Self, Literal["Disable", "Replace"]] = Reference(
        Literal["Disable", "Replace"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    permissions: DictReference[Self, Permission | str, bool] = DictReference(
        Permission | str, bool, default=...
    )
    """List of permissions to assign."""


class SecretKeyOptionalNone(DataType):
    """No secret."""

    data_type: Reference[Self, Literal["None"]] = Reference(
        Literal["None"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SecretKeyValue(DataType):
    """Secret value."""

    data_type: Reference[Self, Literal["Value"]] = Reference(
        Literal["Value"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    secret: Reference[Self, str] = Reference(str)
    """Password or secret value."""


class SecretKeyEnvironmentVariable(DataType):
    """Value read from environment variable."""

    data_type: Reference[Self, Literal["EnvironmentVariable"]] = Reference(
        Literal["EnvironmentVariable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    variable_name: Reference[Self, str] = Reference(str)
    """Environment variable name to read the secret from."""


class SecretKeyFile(DataType):
    """Value read from file."""

    data_type: Reference[Self, Literal["File"]] = Reference(
        Literal["File"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    file_path: Reference[Self, str] = Reference(str)
    """File path to read the secret from."""


class Rate(DataType):
    count: Reference[Self, int] = Reference(int, default=0)
    """Count."""
    period: Reference[Self, int] = Reference(int, default=0)
    """
    Period.

    In milliseconds.
    """


class ExpressionMatch(DataType):
    if_: Reference[Self, str] = Reference(str)
    """If condition."""
    then: Reference[Self, str] = Reference(str)
    """Then clause."""


class Expression(DataType):
    else_: Reference[Self, str] = Reference(str)
    """Else condition."""
    match_: DictReference[Self, str, ExpressionMatch] = DictReference(
        str, ExpressionMatch, default=...
    )
    """List of conditions and their corresponding results."""


class HttpAuthUnauthenticated(DataType):
    """Anonymous."""

    data_type: Reference[Self, Literal["Unauthenticated"]] = Reference(
        Literal["Unauthenticated"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class HttpAuthBasic(DataType):
    """Basic Authentication."""

    data_type: Reference[Self, Literal["Basic"]] = Reference(
        Literal["Basic"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """Username for HTTP Basic Authentication."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Password for HTTP Basic Authentication."""


class HttpAuthBearer(DataType):
    """Bearer Token."""

    data_type: Reference[Self, Literal["Bearer"]] = Reference(
        Literal["Bearer"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    bearer_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Bearer token for HTTP Bearer Authentication."""


class S3StoreRegionUsEast1(DataType):
    """us-east-1."""

    data_type: Reference[Self, Literal["UsEast1"]] = Reference(
        Literal["UsEast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionUsEast2(DataType):
    """us-east-2."""

    data_type: Reference[Self, Literal["UsEast2"]] = Reference(
        Literal["UsEast2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionUsWest1(DataType):
    """us-west-1."""

    data_type: Reference[Self, Literal["UsWest1"]] = Reference(
        Literal["UsWest1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionUsWest2(DataType):
    """us-west-2."""

    data_type: Reference[Self, Literal["UsWest2"]] = Reference(
        Literal["UsWest2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionCaCentral1(DataType):
    """ca-central-1."""

    data_type: Reference[Self, Literal["CaCentral1"]] = Reference(
        Literal["CaCentral1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionAfSouth1(DataType):
    """af-south-1."""

    data_type: Reference[Self, Literal["AfSouth1"]] = Reference(
        Literal["AfSouth1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionApEast1(DataType):
    """ap-east-1."""

    data_type: Reference[Self, Literal["ApEast1"]] = Reference(
        Literal["ApEast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionApSouth1(DataType):
    """ap-south-1."""

    data_type: Reference[Self, Literal["ApSouth1"]] = Reference(
        Literal["ApSouth1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionApNortheast1(DataType):
    """ap-northeast-1."""

    data_type: Reference[Self, Literal["ApNortheast1"]] = Reference(
        Literal["ApNortheast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionApNortheast2(DataType):
    """ap-northeast-2."""

    data_type: Reference[Self, Literal["ApNortheast2"]] = Reference(
        Literal["ApNortheast2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionApNortheast3(DataType):
    """ap-northeast-3."""

    data_type: Reference[Self, Literal["ApNortheast3"]] = Reference(
        Literal["ApNortheast3"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionApSoutheast1(DataType):
    """ap-southeast-1."""

    data_type: Reference[Self, Literal["ApSoutheast1"]] = Reference(
        Literal["ApSoutheast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionApSoutheast2(DataType):
    """ap-southeast-2."""

    data_type: Reference[Self, Literal["ApSoutheast2"]] = Reference(
        Literal["ApSoutheast2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionCnNorth1(DataType):
    """cn-north-1."""

    data_type: Reference[Self, Literal["CnNorth1"]] = Reference(
        Literal["CnNorth1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionCnNorthwest1(DataType):
    """cn-northwest-1."""

    data_type: Reference[Self, Literal["CnNorthwest1"]] = Reference(
        Literal["CnNorthwest1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionEuNorth1(DataType):
    """eu-north-1."""

    data_type: Reference[Self, Literal["EuNorth1"]] = Reference(
        Literal["EuNorth1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionEuCentral1(DataType):
    """eu-central-1."""

    data_type: Reference[Self, Literal["EuCentral1"]] = Reference(
        Literal["EuCentral1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionEuCentral2(DataType):
    """eu-central-2."""

    data_type: Reference[Self, Literal["EuCentral2"]] = Reference(
        Literal["EuCentral2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionEuWest1(DataType):
    """eu-west-1."""

    data_type: Reference[Self, Literal["EuWest1"]] = Reference(
        Literal["EuWest1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionEuWest2(DataType):
    """eu-west-2."""

    data_type: Reference[Self, Literal["EuWest2"]] = Reference(
        Literal["EuWest2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionEuWest3(DataType):
    """eu-west-3."""

    data_type: Reference[Self, Literal["EuWest3"]] = Reference(
        Literal["EuWest3"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionIlCentral1(DataType):
    """il-central-1."""

    data_type: Reference[Self, Literal["IlCentral1"]] = Reference(
        Literal["IlCentral1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionMeSouth1(DataType):
    """me-south-1."""

    data_type: Reference[Self, Literal["MeSouth1"]] = Reference(
        Literal["MeSouth1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionSaEast1(DataType):
    """sa-east-1."""

    data_type: Reference[Self, Literal["SaEast1"]] = Reference(
        Literal["SaEast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionDoNyc3(DataType):
    """Digital Ocean nyc3."""

    data_type: Reference[Self, Literal["DoNyc3"]] = Reference(
        Literal["DoNyc3"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionDoAms3(DataType):
    """Digital Ocean ams3."""

    data_type: Reference[Self, Literal["DoAms3"]] = Reference(
        Literal["DoAms3"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionDoSgp1(DataType):
    """Digital Ocean sgp1."""

    data_type: Reference[Self, Literal["DoSgp1"]] = Reference(
        Literal["DoSgp1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionDoFra1(DataType):
    """Digital Ocean fra1."""

    data_type: Reference[Self, Literal["DoFra1"]] = Reference(
        Literal["DoFra1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionYandex(DataType):
    """Yandex Object Storage."""

    data_type: Reference[Self, Literal["Yandex"]] = Reference(
        Literal["Yandex"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaUsEast1(DataType):
    """Wasabi us-east-1."""

    data_type: Reference[Self, Literal["WaUsEast1"]] = Reference(
        Literal["WaUsEast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaUsEast2(DataType):
    """Wasabi us-east-2."""

    data_type: Reference[Self, Literal["WaUsEast2"]] = Reference(
        Literal["WaUsEast2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaUsCentral1(DataType):
    """Wasabi us-central-1."""

    data_type: Reference[Self, Literal["WaUsCentral1"]] = Reference(
        Literal["WaUsCentral1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaUsWest1(DataType):
    """Wasabi us-west-1."""

    data_type: Reference[Self, Literal["WaUsWest1"]] = Reference(
        Literal["WaUsWest1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaCaCentral1(DataType):
    """Wasabi ca-central-1."""

    data_type: Reference[Self, Literal["WaCaCentral1"]] = Reference(
        Literal["WaCaCentral1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaEuCentral1(DataType):
    """Wasabi eu-central-1."""

    data_type: Reference[Self, Literal["WaEuCentral1"]] = Reference(
        Literal["WaEuCentral1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaEuCentral2(DataType):
    """Wasabi eu-central-2."""

    data_type: Reference[Self, Literal["WaEuCentral2"]] = Reference(
        Literal["WaEuCentral2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaEuWest1(DataType):
    """Wasabi eu-west-1."""

    data_type: Reference[Self, Literal["WaEuWest1"]] = Reference(
        Literal["WaEuWest1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaEuWest2(DataType):
    """Wasabi eu-west-2."""

    data_type: Reference[Self, Literal["WaEuWest2"]] = Reference(
        Literal["WaEuWest2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaApNortheast1(DataType):
    """Wasabi ap-northeast-1."""

    data_type: Reference[Self, Literal["WaApNortheast1"]] = Reference(
        Literal["WaApNortheast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaApNortheast2(DataType):
    """Wasabi ap-northeast-2."""

    data_type: Reference[Self, Literal["WaApNortheast2"]] = Reference(
        Literal["WaApNortheast2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaApSoutheast1(DataType):
    """Wasabi ap-southeast-1."""

    data_type: Reference[Self, Literal["WaApSoutheast1"]] = Reference(
        Literal["WaApSoutheast1"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreRegionWaApSoutheast2(DataType):
    """Wasabi ap-southeast-2."""

    data_type: Reference[Self, Literal["WaApSoutheast2"]] = Reference(
        Literal["WaApSoutheast2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class S3StoreCustomRegion(DataType):
    """Custom."""

    data_type: Reference[Self, Literal["Custom"]] = Reference(
        Literal["Custom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Endpoint URL."""
    region: Reference[Self, str] = Reference(str)
    """Region name."""


class PublicStringOptionalNone(DataType):
    """No value."""

    data_type: Reference[Self, Literal["None"]] = Reference(
        Literal["None"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class PublicStringValue(DataType):
    """Value."""

    data_type: Reference[Self, Literal["Value"]] = Reference(
        Literal["Value"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, str] = Reference(str)
    """Value."""


class S3Store(DataType):
    """S3-compatible storage."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["S3"]] = Reference(
        Literal["S3"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    bucket: Reference[Self, str] = Reference(str)
    """
    The S3 bucket where blobs (e-mail messages, Sieve scripts, etc.) will be stored.
    """
    region: Reference[Self, S3StoreRegion] = Reference(S3StoreRegion, default=...)
    """The S3 region where the bucket resides."""
    key_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """
    A prefix that will be added to the keys of all objects stored in the blob store.
    """
    max_retries: Reference[Self, int] = Reference(int, default=3)
    """
    The maximum number of times to retry failed requests. Set to 0 to disable retries.
    """
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for S3 operations.

    In milliseconds.
    """
    verify_after_write: Reference[Self, bool] = Reference(bool, default=True)
    """
    After each successful write, verify the object is readable on the backend. Defends
    against the rare case where an S3-compatible backend returns success but does not
    actually persist the data. Adds one extra request per write.
    """
    access_key_id: Reference[Self, PublicStringOptional] = Reference(
        PublicStringOptional, default=...
    )
    """Access key ID that identifies the S3 account."""
    secret_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """The secret access key for the S3 account."""
    session_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """
    Session token for temporary credentials, sent as the x-amz-security-token header.
    """
    profile: NullReference[Self, str] = NullReference(str, default=None)
    """
    Used when retrieving credentials from a shared credentials file. If specified, the
    server will use the access key ID, secret access key, and session token (if
    available) associated with the given profile.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the S3 service."""


class AzureAuthSharedKey(DataType):
    """Shared Key."""

    data_type: Reference[Self, Literal["SharedKey"]] = Reference(
        Literal["SharedKey"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The shared key of the Azure Storage Account."""


class AzureAuthSasToken(DataType):
    """SAS Token."""

    data_type: Reference[Self, Literal["SasToken"]] = Reference(
        Literal["SasToken"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    sas_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """
    SAS token granting read, write and delete permissions on the container. The leading
    '?' is optional.
    """


class AzureAuthClientSecret(DataType):
    """Service Principal (Client Secret)."""

    data_type: Reference[Self, Literal["ClientSecret"]] = Reference(
        Literal["ClientSecret"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    tenant_id: Reference[Self, str] = Reference(str)
    """Microsoft Entra ID tenant ID."""
    client_id: Reference[Self, str] = Reference(str)
    """Application (client) ID of the service principal."""
    client_secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Application client secret."""


class AzureAuthManagedIdentity(DataType):
    """Managed Identity."""

    data_type: Reference[Self, Literal["ManagedIdentity"]] = Reference(
        Literal["ManagedIdentity"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    client_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Client ID of a user-assigned managed identity. When empty, the system-assigned
    identity is used.
    """


class AzureAuthWorkloadIdentity(DataType):
    """Workload Identity."""

    data_type: Reference[Self, Literal["WorkloadIdentity"]] = Reference(
        Literal["WorkloadIdentity"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    tenant_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Microsoft Entra ID tenant ID. When empty, the AZURE_TENANT_ID environment variable
    is used.
    """
    client_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Application (client) ID. When empty, the AZURE_CLIENT_ID environment variable is
    used.
    """
    token_file: NullReference[Self, str] = NullReference(str, default=None)
    """
    Path to the federated token file. When empty, the AZURE_FEDERATED_TOKEN_FILE
    environment variable is used.
    """


class AzureStore(DataType):
    """Azure blob storage."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Azure"]] = Reference(
        Literal["Azure"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    storage_account: Reference[Self, str] = Reference(str)
    """
    The Azure Storage Account where blobs (e-mail messages, Sieve scripts, etc.) will be
    stored.
    """
    container: Reference[Self, str] = Reference(str)
    """The name of the container in the Storage Account."""
    environment: Reference[Self, AzureEnvironment | str] = Reference(
        AzureEnvironment | str, default=AzureEnvironment.PUBLIC
    )
    """
    Azure cloud environment, used to derive the default blob service URL and the
    Microsoft Entra ID authority.
    """
    url: NullReference[Self, str] = NullReference(str, default=None)
    """
    Custom blob service URL, for private endpoints or the Azurite emulator. When empty,
    it is derived from the storage account and the cloud environment.
    """
    auth: Reference[Self, AzureAuth] = Reference(AzureAuth, default=...)
    """Authentication method used to access the Storage Account."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for Azure Blob Storage operations.

    In milliseconds.
    """
    max_retries: Reference[Self, int] = Reference(int, default=3)
    """
    The maximum number of times to retry failed requests. Set to 0 to disable retries.
    """
    key_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """
    A prefix that will be added to the keys of all objects stored in the blob store.
    """


class FoundationDbClusterFile(DataType):
    """Cluster file."""

    data_type: Reference[Self, Literal["File"]] = Reference(
        Literal["File"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: NullReference[Self, str] = NullReference(str, default=None)
    """
    Path to the cluster file. When empty, the platform default
    (/etc/foundationdb/fdb.cluster on Linux, /usr/local/etc/foundationdb/fdb.cluster on
    macOS and FreeBSD, C:\\ProgramData\\foundationdb\\fdb.cluster on Windows).
    """


class FoundationDbClusterManual(DataType):
    """Manual."""

    id: Reference[Self, str] = Reference(str)
    """
    Cluster ID, the part of the connection string between ':' and '@' (letters and
    digits).
    """
    data_type: Reference[Self, Literal["Manual"]] = Reference(
        Literal["Manual"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """
    Cluster description, the part of the connection string before ':' (letters, digits
    and underscores).
    """
    coordinators: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Coordinators as ip:port or hostname:port, with a ':tls' suffix for coordinators that
    require TLS.
    """


class FoundationDbTlsDefault(DataType):
    """FoundationDB default files."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class TlsClientSettingsDefault(DataType):
    """Default trust store, no client certificate."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class PostgreSqlSettings(DataType):
    host: Reference[Self, str] = Reference(str)
    """Hostname of the database server."""
    port: Reference[Self, int] = Reference(int, default=5432)
    """Port of the database server."""
    database: Reference[Self, str] = Reference(str, default="stalwart")
    """Name of the database."""
    options: NullReference[Self, str] = NullReference(str, default=None)
    """Additional connection options."""
    auth_username: NullReference[Self, str] = NullReference(str, default="stalwart")
    """Username to connect to the store."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the store."""


class MySqlSettings(DataType):
    host: Reference[Self, str] = Reference(str)
    """Hostname of the database server."""
    port: Reference[Self, int] = Reference(int, default=3306)
    """Port of the database server."""
    database: Reference[Self, str] = Reference(str, default="stalwart")
    """Name of the database."""
    auth_username: NullReference[Self, str] = NullReference(str, default="stalwart")
    """Username to connect to the store."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the store."""


class PublicTextOptionalNone(DataType):
    """No value."""

    data_type: Reference[Self, Literal["None"]] = Reference(
        Literal["None"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class PublicTextValue(DataType):
    """Text value."""

    data_type: Reference[Self, Literal["Text"]] = Reference(
        Literal["Text"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, str] = Reference(str)
    """Text value."""


class SecretTextOptionalNone(DataType):
    """No secret."""

    data_type: Reference[Self, Literal["None"]] = Reference(
        Literal["None"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SecretTextValue(DataType):
    """Secret value."""

    data_type: Reference[Self, Literal["Text"]] = Reference(
        Literal["Text"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    secret: Reference[Self, str] = Reference(str)
    """Password or secret value."""


class FoundationDbTlsManual(DataType):
    """Manual."""

    data_type: Reference[Self, Literal["Manual"]] = Reference(
        Literal["Manual"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    certificate: Reference[Self, PublicTextOptional] = Reference(
        PublicTextOptional, default=...
    )
    """
    Client certificate chain in PEM format, leaf certificate first. Certificates read
    from a file are reloaded when the file changes.
    """
    private_key: Reference[Self, SecretTextOptional] = Reference(
        SecretTextOptional, default=...
    )
    """
    Client private key in PEM format (PKCS#8, optionally encrypted). Keys read from a
    file are reloaded when the file changes.
    """
    private_key_password: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Passphrase of an encrypted private key."""
    ca_certificate: Reference[Self, PublicTextOptional] = Reference(
        PublicTextOptional, default=...
    )
    """
    Trusted CA certificates in PEM format. When empty, the last certificate of the
    client chain is the trusted certificate.
    """
    verify_peers: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Peer verification rules in FoundationDB tls_verify_peers syntax; a peer is accepted
    when any rule matches. When empty, Check.Valid=1.
    """
    disable_plaintext_connection: Reference[Self, bool] = Reference(bool, default=...)
    """Refuse coordinators and servers that do not use TLS."""


class FoundationDbStore(DataType):
    """FoundationDB."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["FoundationDb"]] = Reference(
        Literal["FoundationDb"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    cluster: Reference[Self, FoundationDbCluster] = Reference(
        FoundationDbCluster, default=...
    )
    """
    How the FoundationDB cluster is located: from a cluster file or from coordinators
    entered manually.
    """
    protocol: Reference[Self, FoundationDbProtocol | str] = Reference(
        FoundationDbProtocol | str, default=FoundationDbProtocol.NEGOTIATE
    )
    """
    FoundationDB protocol version to speak. Negotiate accepts every supported version; a
    fixed version refuses clusters running any other.
    """
    tls: Reference[Self, FoundationDbTls] = Reference(FoundationDbTls, default=...)
    """
    TLS certificates and policy used for coordinators and servers with a ':tls' address.
    """
    machine_id: NullReference[Self, str] = NullReference(str, default=None)
    """Machine ID in the FoundationDB cluster (optional)."""
    datacenter_id: NullReference[Self, str] = NullReference(str, default=None)
    """Data center ID (optional)."""
    transaction_timeout: NullReference[Self, int] = NullReference(int, default=None)
    """
    Transaction timeout.

    In milliseconds.
    """
    transaction_retry_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Transaction maximum retry delay.

    In milliseconds.
    """
    transaction_retry_limit: NullReference[Self, int] = NullReference(int, default=None)
    """Transaction retry limit."""


class TlsClientSettingsCustom(DataType):
    """Custom."""

    data_type: Reference[Self, Literal["Custom"]] = Reference(
        Literal["Custom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    ca_certificates: Reference[Self, PublicTextOptional] = Reference(
        PublicTextOptional, default=...
    )
    """
    Trusted certificate authorities in PEM format. When set, they replace the system
    trust store.
    """
    revocation_lists: Reference[Self, PublicTextOptional] = Reference(
        PublicTextOptional, default=...
    )
    """
    Certificate revocation lists in PEM format, checked against the trusted certificate
    authorities. Certificates issued by an authority without a matching list are
    accepted.
    """
    verify_hostname: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether the server certificate must be valid for the hostname. When disabled, the
    certificate only needs to chain to a trusted certificate authority.
    """
    certificate: Reference[Self, PublicTextOptional] = Reference(
        PublicTextOptional, default=...
    )
    """
    Client certificate chain in PEM format, leaf certificate first, presented to the
    remote server.
    """
    private_key: Reference[Self, SecretTextOptional] = Reference(
        SecretTextOptional, default=...
    )
    """Private key of the client certificate in PEM format."""


class PostgreSqlStore(DataType):
    """PostgreSQL."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["PostgreSql"]] = Reference(
        Literal["PostgreSql"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    host: Reference[Self, str] = Reference(str)
    """Hostname of the database server."""
    port: Reference[Self, int] = Reference(int, default=5432)
    """Port of the database server."""
    database: Reference[Self, str] = Reference(str, default="stalwart")
    """Name of the database."""
    options: NullReference[Self, str] = NullReference(str, default=None)
    """Additional connection options."""
    connect_timeout: NullReference[Self, int] = NullReference(int, default=15000)
    """
    Maximum time to wait for a connection to the database server to be established.

    In milliseconds.
    """
    response_timeout: NullReference[Self, int] = NullReference(int, default=120000)
    """
    Maximum time to wait for the database server to start answering a request before the
    connection is closed and the request fails. When unset, requests wait indefinitely.

    In milliseconds.
    """
    auth_username: NullReference[Self, str] = NullReference(str, default="stalwart")
    """Username to connect to the store."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the store."""
    use_tls: Reference[Self, bool] = Reference(bool, default=...)
    """Use TLS to connect to the store."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the store."""
    tls_settings: Reference[Self, TlsClientSettings] = Reference(
        TlsClientSettings, default=...
    )
    """
    Trusted certificate authorities, revocation lists and client certificate used when
    TLS is enabled.
    """
    read_replicas: DictReference[Self, str, PostgreSqlSettings] = DictReference(
        str, PostgreSqlSettings, default=...
    )
    """
    List of read replicas for the store.

    Enterprise feature.
    """
    pool_max_connections: NullReference[Self, int] = NullReference(int, default=None)
    """
    Maximum number of connections to the store. When unset, 4 per CPU core, between 16
    and 32.
    """
    pool_recycling_method: Reference[Self, PostgreSqlRecyclingMethod | str] = Reference(
        PostgreSqlRecyclingMethod | str, default=PostgreSqlRecyclingMethod.FAST
    )
    """Method to use when recycling connections in the pool."""


class MySqlStore(DataType):
    """mySQL."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["MySql"]] = Reference(
        Literal["MySql"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    host: Reference[Self, str] = Reference(str)
    """Hostname of the database server."""
    port: Reference[Self, int] = Reference(int, default=3306)
    """Port of the database server."""
    database: Reference[Self, str] = Reference(str, default="stalwart")
    """Name of the database."""
    idle_timeout: NullReference[Self, int] = NullReference(int, default=15000)
    """
    Time an idle connection may stay open before the server closes it (sets the MySQL
    wait_timeout session variable).

    In milliseconds.
    """
    max_allowed_packet: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum size of a packet in bytes."""
    auth_username: NullReference[Self, str] = NullReference(str, default="stalwart")
    """Username to connect to the store."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the store."""
    use_tls: Reference[Self, bool] = Reference(bool, default=...)
    """Use TLS to connect to the store."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the store."""
    tls_settings: Reference[Self, TlsClientSettings] = Reference(
        TlsClientSettings, default=...
    )
    """
    Trusted certificate authorities, revocation lists and client certificate used when
    TLS is enabled.
    """
    read_replicas: DictReference[Self, str, MySqlSettings] = DictReference(
        str, MySqlSettings, default=...
    )
    """
    List of read replicas for the store.

    Enterprise feature.
    """
    pool_max_connections: NullReference[Self, int] = NullReference(int, default=None)
    """
    Maximum number of connections to the store. When unset, 4 per CPU core, between 16
    and 32.
    """
    pool_min_connections: NullReference[Self, int] = NullReference(int, default=5)
    """Minimum number of connections to the store."""


class ConferenceRoom(DataType):
    provider_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """Provider that hosts the room. Empty for a fixed link."""
    room_id: NullReference[Self, str] = NullReference(str, default=None)
    """Random room identifier used to build the join links."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Fixed meeting link."""
    join_url: NullReference[Self, str] = NullReference(str, init=False)
    """Join link returned by a provider that creates meetings through its API."""
    host_url: NullReference[Self, str] = NullReference(str, init=False)
    """Host or moderator link returned by the provider."""
    external_id: NullReference[Self, str] = NullReference(str, init=False)
    """Meeting identifier at the provider, used to update or delete the meeting."""
    passcode: NullReference[Self, str] = NullReference(str, init=False)
    """Meeting passcode set by the provider."""


class FormAnswer(DataType):
    key: Reference[Self, str] = Reference(str)
    """Key of the question."""
    values: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Answer values; several for multiple-choice questions."""


class BookingTime(DataType):
    start: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Start time."""


class SchedulingRights(DataType):
    may_update: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the caller may change the record."""
    may_destroy: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the caller may delete the record."""
    may_reply: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether the caller may answer the host invitation of a booking page through
    hostReply, the only change a co-host can make.
    """


class ConferenceSettingDefault(DataType):
    """Use the default video provider."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ConferenceProvider(DataType):
    """Video provider."""

    data_type: Reference[Self, Literal["Provider"]] = Reference(
        Literal["Provider"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    provider_id: Reference[Self, ID] = Reference(ID)
    """Video provider that creates the room."""


class ConferenceLink(DataType):
    """Fixed link."""

    data_type: Reference[Self, Literal["Link"]] = Reference(
        Literal["Link"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Meeting link."""


class WorkingHoursSlot(DataType):
    days: DictReference[Self, Weekday | str, bool] = DictReference(
        Weekday | str, bool, default=...
    )
    """Days of the week the interval applies to."""
    start: Reference[Self, str] = Reference(str, default="09:00")
    """Start of the interval."""
    end: Reference[Self, str] = Reference(str, default="17:00")
    """End of the interval; 24:00 is the end of the day."""


class LdapDirectory(DataType):
    """LDAP Directory."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Ldap"]] = Reference(
        Literal["Ldap"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this directory."""
    base_dn: Reference[Self, str] = Reference(str)
    """The base distinguished name (DN) from where searches should begin."""
    url: Reference[Self, str] = Reference(str, default="ldap://localhost:389")
    """URL of the LDAP server."""
    url_failover: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    URLs of backup LDAP servers, tried in order when the primary server is unreachable.

    Enterprise feature.
    """
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Timeout for establishing a connection to the LDAP server and for each LDAP
    operation.

    In milliseconds.
    """
    use_tls: Reference[Self, bool] = Reference(bool, default=...)
    """Use TLS to connect to the remote server."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the server."""
    tls_settings: Reference[Self, TlsClientSettings] = Reference(
        TlsClientSettings, default=...
    )
    """
    Trusted certificate authorities, revocation lists and client certificate used when
    TLS is enabled.
    """
    bind_dn: NullReference[Self, str] = NullReference(str, default=None)
    """
    The distinguished name of the account that the server will bind as to connect to the
    LDAP directory.
    """
    bind_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """The password or secret for the bind DN account."""
    bind_authentication: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to use bind authentication. When enabled, the server will use the
    filterLogin to search for the user account and then attempt to bind as that account
    using the provided password. When disabled, the server will use the bind DN and
    secret to connect to the LDAP server and obtain the secret from the account entry
    using the attrSecret attribute.
    """
    filter_login: Reference[Self, str] = Reference(
        str, default="(&(objectClass=inetOrgPerson)(mail=?))"
    )
    """Searches for user accounts by e-mail address during authentication."""
    filter_recipient: Reference[Self, str] = Reference(
        str,
        default="(|(&(objectClass=inetOrgPerson)(|(mail=?)(mailAlias=?)))(&(objectClass=groupOfNames)(|(mail=?)(mailAlias=?))))",
    )
    """Searches for users or groups matching a recipient e-mail address or alias."""
    filter_member_of: NullReference[Self, str] = NullReference(
        str, default="(&(objectClass=groupOfNames)(member=?))"
    )
    """
    Searches for groups that an account is member of. Use when the group membership is
    not provided in the account entry. The ? in the filter will be replaced with the
    account DN.
    """
    attr_class: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """LDAP attribute for the user's account type, if missing defaults to individual."""
    attr_description: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """LDAP attributes used to store the user's description."""
    attr_email: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """LDAP attribute for the user's primary email address."""
    attr_email_alias: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """LDAP attribute for the user's email alias(es)."""
    attr_member_of: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    LDAP attributes for the groups that a user belongs to. Used when filterMemberOf is
    not configured or when the group membership is also provided in the account entry.
    """
    attr_secret: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    LDAP attribute for the user's password hash. This setting is required when binding
    as a service user. When using bind authentication, configure the secret-changed
    attribute instead.
    """
    attr_secret_changed: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    LDAP attribute that provides a password change hash or a timestamp indicating when
    the password was last changed. When using bind authentication, this attribute is
    used to determine when to invalidate OAuth tokens.
    """
    group_class: Reference[Self, str] = Reference(str, default="groupOfNames")
    """LDAP object class used to identify group entries."""
    pool_max_connections: Reference[Self, int] = Reference(int, default=10)
    """
    Maximum number of connections that can be maintained simultaneously in the
    connection pool.
    """
    pool_timeout_create: Reference[Self, int] = Reference(int, default=30000)
    """
    Maximum amount of time that the connection pool will wait for a new connection to be
    created.

    In milliseconds.
    """
    pool_timeout_recycle: Reference[Self, int] = Reference(int, default=30000)
    """
    Maximum amount of time that the connection pool manager will wait for a connection
    to be recycled.

    In milliseconds.
    """
    pool_timeout_wait: Reference[Self, int] = Reference(int, default=30000)
    """
    Maximum amount of time that the connection pool will wait for a connection to become
    available.

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this directory belongs to.

    Enterprise feature.
    """


class OidcDirectory(DataType):
    """OpenID Connect."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Oidc"]] = Reference(
        Literal["Oidc"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this directory."""
    issuer_url: Reference[Self, str] = Reference(str)
    """
    The issuer URL of the OpenID Connect provider (e.g.
    https://sso.example.com/realms/myrealm). It is compared exactly with the issuer
    reported by the provider, so enter it exactly as the provider reports it, including
    any trailing slash. Endpoints are discovered from
    /.well-known/oauth-authorization-server first and then from
    /.well-known/openid-configuration. For Microsoft Entra ID, use the tenant-specific
    issuer.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the OpenID Connect provider."""
    accepted_audiences: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    Additional values accepted in the token's aud claim besides this server's resource
    identifiers. Use it for the audience the identity provider puts in access tokens,
    for example the client id of the web interface, an API identifier, or a project id.
    """
    opaque_token_validation: Reference[Self, OidcOpaqueTokenValidation | str] = (
        Reference(
            OidcOpaqueTokenValidation | str, default=OidcOpaqueTokenValidation.NONE
        )
    )
    """
    How access tokens that are not JWTs are validated. Disabled rejects them. User info
    calls the provider's UserInfo endpoint, which cannot check the token's audience or
    scopes, so any token the provider issued to any application is accepted, with the
    access set by the tokens without scopes option. Introspection calls the provider's
    RFC 7662 introspection endpoint, checks audience and scopes, and requires client
    credentials. Only one method is used per token.
    """
    introspection_client_id: NullReference[Self, str] = NullReference(str, default=None)
    """Client id used to authenticate to the introspection endpoint."""
    introspection_client_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Client secret used to authenticate to the introspection endpoint."""
    introspection_auth_method: Reference[Self, OidcIntrospectionAuth | str] = Reference(
        OidcIntrospectionAuth | str, default=OidcIntrospectionAuth.CLIENT_SECRET_BASIC
    )
    """How the server authenticates to the introspection endpoint."""
    claim_username: Reference[Self, str] = Reference(str, default="preferred_username")
    """
    The claim name used to retrieve the user's login name from the token or user info
    response. Common values are preferred_username, email, or sub depending on the
    provider's configuration. If the claim value is not an email address and
    usernameDomain is set, the domain will be appended automatically (e.g. john becomes
    john@example.com). If the claim value already contains an @, it is used as-is. If
    the claim value is not an email address and no usernameDomain is configured,
    Stalwart will fall back to the email claim. If neither yields a valid email address,
    authentication will be rejected.
    """
    username_domain: NullReference[Self, str] = NullReference(str, default=None)
    """
    The domain name to append to the username when the value of claimUsername does not
    contain an @ symbol (e.g. setting this to example.com will turn john into
    john@example.com). If not set, Stalwart will fall back to the email claim when the
    username claim does not contain a valid email address.
    """
    claim_name: NullReference[Self, str] = NullReference(str, default=None)
    """
    The claim name used to retrieve the user's display name from the token or user info
    response. Common values are name or display_name. If not set, the display name will
    not be populated. When it is set and the access token does not carry the claim,
    every login calls the provider's user info endpoint to fetch it, so leave it unset
    unless the provider includes it in access tokens or the extra request is acceptable.
    """
    claim_groups: NullReference[Self, str] = NullReference(str, default=None)
    """
    The claim name used to retrieve the user's group memberships from the token or user
    info response. Common values are groups or roles depending on the provider's
    configuration. If not set, group information will not be populated. Note that some
    providers omit group claims from the token to keep its size small and only return
    them via the user info endpoint. When it is set and the access token does not carry
    the claim, every login calls the user info endpoint to fetch it.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this directory belongs to.

    Enterprise feature.
    """
    unscoped_tokens: Reference[Self, OidcUnscopedTokenPolicy | str] = Reference(
        OidcUnscopedTokenPolicy | str, default=OidcUnscopedTokenPolicy.REJECT
    )
    """
    How access tokens that carry none of the interoperable mail, contacts, calendars or
    files scopes are handled. Tokens issued to this server's web interface always have
    full access. Reject follows the OAuth profile for open public clients. Interoperable
    services grants access to mail, contacts, calendars and files, which is enough for
    mail clients when the provider cannot issue these scopes. Full access also grants
    management permissions to any such token and should only be used together with a
    strict audience check.
    """
    skip_audience_validation: Reference[Self, bool] = Reference(bool, default=...)
    """
    Accept access tokens whose aud claim is missing or matches none of this server's
    resource identifiers or accepted audiences. Tokens issued to any application at the
    provider will then be accepted.
    """
    allow_id_token_claims: Reference[Self, bool] = Reference(bool, default=...)
    """
    Accept JWT access tokens that carry ID token claims such as nonce or at_hash. Needed
    for providers whose access tokens are copies of the ID token. When enabled, an ID
    token can be presented as an access token.
    """
    lenient_issuer_match: Reference[Self, bool] = Reference(bool, default=...)
    """
    Ignore a trailing slash difference between the configured issuer URL and the issuer
    reported by the provider and found in tokens.
    """


class DnsServerTsig(DataType):
    """RFC2136 (TSIG)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Tsig"]] = Reference(
        Literal["Tsig"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    host: Reference[Self, str] = Reference(str)
    """The IP address of the DNS server."""
    key_name: Reference[Self, str] = Reference(str)
    """The key used to authenticate with the DNS server."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    port: Reference[Self, int] = Reference(int, default=53)
    """The port used to communicate with the DNS server."""
    protocol: Reference[Self, IpProtocol | str] = Reference(
        IpProtocol | str, default=IpProtocol.UDP
    )
    """The protocol used to communicate with the DNS server."""
    tsig_algorithm: Reference[Self, TsigAlgorithm | str] = Reference(
        TsigAlgorithm | str, default=TsigAlgorithm.HMAC_SHA512
    )
    """The TSIG algorithm used to authenticate with the DNS server."""
    key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The secret or token used to authenticate with the DNS server."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerCloudflare(DataType):
    """Cloudflare."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Cloudflare"]] = Reference(
        Literal["Cloudflare"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The secret or token used to authenticate with the DNS server."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerCloud(DataType):
    """
    A `DnsServerCloud`.

    DigitalOcean, DeSEC, BunnyDNS, ArvanCloud, DDNSS.de, Dreamhost, DuckDNS, Dynu,
    freemyip.com, Gandi LiveDNS v5, Gcore, Hetzner, hosting.de, Hostinger, Infomaniak,
    IONOS, IPv64, Linode, NameSilo, Netlify, NS1, ANS SafeDNS, Scaleway or Vultr.
    """

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "DigitalOcean",
            "DeSEC",
            "Bunny",
            "ArvanCloud",
            "Ddnss",
            "Dreamhost",
            "DuckDns",
            "Dynu",
            "FreeMyIp",
            "GandiV5",
            "Gcore",
            "Hetzner",
            "HostingDe",
            "Hostinger",
            "Infomaniak",
            "Ionos",
            "Ipv64",
            "Linode",
            "NameSilo",
            "Netlify",
            "Ns1",
            "Safedns",
            "Scaleway",
            "Vultr",
        ],
    ] = Reference(
        Literal[
            "DigitalOcean",
            "DeSEC",
            "Bunny",
            "ArvanCloud",
            "Ddnss",
            "Dreamhost",
            "DuckDns",
            "Dynu",
            "FreeMyIp",
            "GandiV5",
            "Gcore",
            "Hetzner",
            "HostingDe",
            "Hostinger",
            "Infomaniak",
            "Ionos",
            "Ipv64",
            "Linode",
            "NameSilo",
            "Netlify",
            "Ns1",
            "Safedns",
            "Scaleway",
            "Vultr",
        ],
        attr_name="@type",
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The secret or token used to authenticate with the DNS server."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerOvh(DataType):
    """OVH."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Ovh"]] = Reference(
        Literal["Ovh"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    application_key: Reference[Self, str] = Reference(str)
    """The application key used to authenticate with the OVH DNS server."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    application_secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The application secret used to authenticate with the OVH DNS server."""
    consumer_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The consumer key used to authenticate with the OVH DNS server."""
    ovh_endpoint: Reference[Self, OvhEndpoint | str] = Reference(
        OvhEndpoint | str, default=OvhEndpoint.OVH_EU
    )
    """Which OVH endpoint to use."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerPorkbun(DataType):
    """Porkbun."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Porkbun"]] = Reference(
        Literal["Porkbun"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key_id: Reference[Self, str] = Reference(str)
    """The public API key identifier used to authenticate with Porkbun."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The secret API key used to authenticate with Porkbun."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerDnsimple(DataType):
    """DNSimple."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Dnsimple"]] = Reference(
        Literal["Dnsimple"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_identifier: Reference[Self, str] = Reference(str)
    """The account ID used to authenticate with DNSimple."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The API token used to authenticate with DNSimple."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerSpaceship(DataType):
    """Spaceship."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Spaceship"]] = Reference(
        Literal["Spaceship"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key_id: Reference[Self, str] = Reference(str)
    """The API key identifier used to authenticate with Spaceship."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The secret or token used to authenticate with the DNS server."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerRoute53(DataType):
    """AWS Route53."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Route53"]] = Reference(
        Literal["Route53"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """The AWS access key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The AWS secret access key."""
    session_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Optional session token for temporary AWS credentials."""
    region: Reference[Self, str] = Reference(str, default="us-east-1")
    """The AWS region."""
    hosted_zone_id: NullReference[Self, str] = NullReference(str, default=None)
    """Hosted zone ID to use (resolved automatically by name if not set)."""
    private_zone_only: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to restrict zone resolution to private zones only."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerGoogleCloudDns(DataType):
    """Google Cloud DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["GoogleCloudDns"]] = Reference(
        Literal["GoogleCloudDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    project_id: Reference[Self, str] = Reference(str)
    """The Google Cloud project ID that owns the managed zone."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    service_account_json: Reference[Self, SecretText] = Reference(
        SecretText, default=...
    )
    """Service account JSON credentials used to authenticate with Google Cloud."""
    impersonate_service_account: NullReference[Self, str] = NullReference(
        str, default=None
    )
    """Optional service account email to impersonate."""
    managed_zone: NullReference[Self, str] = NullReference(str, default=None)
    """Managed zone name (resolved automatically by longest suffix match if not set)."""
    private_zone: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to restrict zone resolution to private zones only."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerAlidns(DataType):
    """Alibaba Cloud DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Alidns"]] = Reference(
        Literal["Alidns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """The Alibaba Cloud access key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The Alibaba Cloud access key secret."""
    session_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Optional STS security token for temporary credentials."""
    region: NullReference[Self, str] = NullReference(str, default=None)
    """Optional regional endpoint (defaults to the global endpoint)."""
    line: NullReference[Self, str] = NullReference(str, default=None)
    """Optional ISP line identifier (used for split-resolution accounts)."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerAutodns(DataType):
    """InterNetX AutoDNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Autodns"]] = Reference(
        Literal["Autodns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """AutoDNS account username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """AutoDNS account password."""
    context: NullReference[Self, int] = NullReference(int, default=None)
    """Optional account context identifier."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerAzureDns(DataType):
    """Microsoft Azure DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["AzureDns"]] = Reference(
        Literal["AzureDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    tenant_id: Reference[Self, str] = Reference(str)
    """Azure Active Directory tenant ID."""
    client_id: Reference[Self, str] = Reference(str)
    """Application (client) ID."""
    subscription_id: Reference[Self, str] = Reference(str)
    """Azure subscription ID that owns the DNS zone."""
    resource_group: Reference[Self, str] = Reference(str)
    """Resource group that contains the DNS zone."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    client_secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Application client secret."""
    environment: Reference[Self, AzureEnvironment | str] = Reference(
        AzureEnvironment | str, default=AzureEnvironment.PUBLIC
    )
    """Azure cloud environment."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerBaiduCloud(DataType):
    """Baidu Cloud DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["BaiduCloud"]] = Reference(
        Literal["BaiduCloud"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """Baidu Cloud access key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Baidu Cloud secret key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerBluecatV2(DataType):
    """BlueCat Address Manager."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["BluecatV2"]] = Reference(
        Literal["BluecatV2"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Base URL of the BlueCat Address Manager."""
    username: Reference[Self, str] = Reference(str)
    """BlueCat account username."""
    config_name: Reference[Self, str] = Reference(str)
    """BlueCat configuration name."""
    view_name: Reference[Self, str] = Reference(str)
    """BlueCat DNS view name."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """BlueCat account password."""
    skip_deploy: Reference[Self, bool] = Reference(bool, default=...)
    """Skip deploying changes after applying them."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerClouDns(DataType):
    """ClouDNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ClouDns"]] = Reference(
        Literal["ClouDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    auth_id: NullReference[Self, str] = NullReference(str, default=None)
    """ClouDNS auth ID (use either auth-id or sub-auth-id)."""
    sub_auth_id: NullReference[Self, str] = NullReference(str, default=None)
    """ClouDNS sub-auth ID."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """ClouDNS auth password."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerConstellix(DataType):
    """Constellix."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Constellix"]] = Reference(
        Literal["Constellix"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key_id: Reference[Self, str] = Reference(str)
    """Constellix API key identifier."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Constellix secret key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerCpanel(DataType):
    """cPanel."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Cpanel"]] = Reference(
        Literal["Cpanel"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Base URL of the cPanel server (e.g. https://host:2083)."""
    username: Reference[Self, str] = Reference(str)
    """cPanel account username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """cPanel API token."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerDnsMadeEasy(DataType):
    """DNS Made Easy."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["DnsMadeEasy"]] = Reference(
        Literal["DnsMadeEasy"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key_id: Reference[Self, str] = Reference(str)
    """DNS Made Easy API key identifier."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """DNS Made Easy API secret."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerDomeneshop(DataType):
    """Domeneshop."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Domeneshop"]] = Reference(
        Literal["Domeneshop"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    token: Reference[Self, str] = Reference(str)
    """
    Domeneshop API token (the public half of the credential, paired with the API
    secret).
    """
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Domeneshop API secret."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerEasyDns(DataType):
    """EasyDNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["EasyDns"]] = Reference(
        Literal["EasyDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    token: Reference[Self, str] = Reference(str)
    """EasyDNS API token (the public half of the credential, paired with the key)."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """EasyDNS key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerEdgeDns(DataType):
    """Akamai EdgeDNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["EdgeDns"]] = Reference(
        Literal["EdgeDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    host: Reference[Self, str] = Reference(str)
    """Akamai API host."""
    client_token: Reference[Self, str] = Reference(str)
    """Akamai client token."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    client_secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Akamai client secret."""
    access_token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Akamai access token."""
    account_switch_key: NullReference[Self, str] = NullReference(str, default=None)
    """Optional account switch key for managing multiple accounts."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerExoscale(DataType):
    """Exoscale."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Exoscale"]] = Reference(
        Literal["Exoscale"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key_id: Reference[Self, str] = Reference(str)
    """Exoscale API key identifier."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Exoscale API secret."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerGlesys(DataType):
    """GleSYS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Glesys"]] = Reference(
        Literal["Glesys"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """GleSYS API username (the account or project name)."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """GleSYS API key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerGodaddy(DataType):
    """GoDaddy."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Godaddy"]] = Reference(
        Literal["Godaddy"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key_id: Reference[Self, str] = Reference(str)
    """GoDaddy API key identifier."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """GoDaddy API secret."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerHuaweiCloud(DataType):
    """Huawei Cloud DNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["HuaweiCloud"]] = Reference(
        Literal["HuaweiCloud"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """Huawei Cloud access key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Huawei Cloud secret key."""
    region: Reference[Self, str] = Reference(str, default="ap-southeast-1")
    """Huawei Cloud region."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerIbmCloud(DataType):
    """IBM Cloud."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["IbmCloud"]] = Reference(
        Literal["IbmCloud"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """IBM Cloud account username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """IBM Cloud API key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerInfoblox(DataType):
    """Infoblox NIOS WAPI."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Infoblox"]] = Reference(
        Literal["Infoblox"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    host: Reference[Self, str] = Reference(str)
    """Infoblox grid master host."""
    username: Reference[Self, str] = Reference(str)
    """Infoblox account username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    port: NullReference[Self, int] = NullReference(int, default=None)
    """Optional port (defaults to 443)."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Infoblox account password."""
    wapi_version: NullReference[Self, str] = NullReference(str, default=None)
    """WAPI version to use (defaults to 2.11)."""
    dns_view: NullReference[Self, str] = NullReference(str, default=None)
    """DNS view name (defaults to External)."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerInwx(DataType):
    """INWX."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Inwx"]] = Reference(
        Literal["Inwx"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """INWX account username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """INWX account password."""
    shared_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Optional shared secret for TOTP-based two-factor authentication."""
    sandbox: Reference[Self, bool] = Reference(bool, default=...)
    """Use the INWX sandbox API instead of production."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerLightsail(DataType):
    """AWS Lightsail."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Lightsail"]] = Reference(
        Literal["Lightsail"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """AWS access key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """AWS secret access key."""
    session_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Optional session token for temporary AWS credentials."""
    region: NullReference[Self, str] = NullReference(str, default=None)
    """AWS region (defaults to us-east-1)."""
    domain: NullReference[Self, str] = NullReference(str, default=None)
    """Optional Lightsail domain name to scope record operations to."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerLuaDns(DataType):
    """LuaDNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["LuaDns"]] = Reference(
        Literal["LuaDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """LuaDNS account email or username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """LuaDNS API token."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerMythicBeasts(DataType):
    """Mythic Beasts."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["MythicBeasts"]] = Reference(
        Literal["MythicBeasts"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """Mythic Beasts API key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Mythic Beasts API key secret."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerNamecheap(DataType):
    """Namecheap."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Namecheap"]] = Reference(
        Literal["Namecheap"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_user: Reference[Self, str] = Reference(str)
    """Namecheap API user."""
    client_ip: Reference[Self, str] = Reference(str)
    """Whitelisted client IP address registered with Namecheap."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Namecheap API key."""
    username: NullReference[Self, str] = NullReference(str, default=None)
    """Optional account username (defaults to the API user)."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerNameDotCom(DataType):
    """Name.com."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["NameDotCom"]] = Reference(
        Literal["NameDotCom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """Name.com account username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Name.com API token."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerNetcup(DataType):
    """Netcup."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Netcup"]] = Reference(
        Literal["Netcup"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Netcup API key used to authenticate with the netcup REST API."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerNifcloud(DataType):
    """Nifcloud."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Nifcloud"]] = Reference(
        Literal["Nifcloud"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """Nifcloud access key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Nifcloud secret key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerOracleCloud(DataType):
    """Oracle Cloud."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["OracleCloud"]] = Reference(
        Literal["OracleCloud"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    tenancy_ocid: Reference[Self, str] = Reference(str)
    """Tenancy OCID."""
    user_ocid: Reference[Self, str] = Reference(str)
    """User OCID."""
    fingerprint: Reference[Self, str] = Reference(str)
    """API signing key fingerprint."""
    region: Reference[Self, str] = Reference(str)
    """OCI region (e.g. us-ashburn-1)."""
    compartment_ocid: Reference[Self, str] = Reference(str)
    """Compartment OCID that owns the DNS zone."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    private_key_pem: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """API signing private key in PEM format."""
    private_key_password: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Optional passphrase for the private key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerPlesk(DataType):
    """Plesk."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Plesk"]] = Reference(
        Literal["Plesk"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Base URL of the Plesk server (e.g. https://host:8443)."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Plesk API key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerTencentCloud(DataType):
    """Tencent Cloud DNSPod."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["TencentCloud"]] = Reference(
        Literal["TencentCloud"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """Tencent Cloud SecretId that identifies the API key."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Tencent Cloud secret key."""
    session_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Optional STS session token for temporary credentials."""
    region: NullReference[Self, str] = NullReference(str, default=None)
    """Optional regional endpoint."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerTransip(DataType):
    """TransIP."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Transip"]] = Reference(
        Literal["Transip"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """TransIP account login."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    private_key_pem: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """TransIP private key in PEM format."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerUltraDns(DataType):
    """UltraDNS."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["UltraDns"]] = Reference(
        Literal["UltraDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """UltraDNS account username."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """UltraDNS account password."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Optional REST API base URL override."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerVercel(DataType):
    """Vercel."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Vercel"]] = Reference(
        Literal["Vercel"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    token: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Vercel auth token."""
    team_id: NullReference[Self, str] = NullReference(str, default=None)
    """Optional team ID to scope API requests to."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerVolcengine(DataType):
    """Volcano Engine."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Volcengine"]] = Reference(
        Literal["Volcengine"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    access_key_id: Reference[Self, str] = Reference(str)
    """Volcengine access key ID."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Volcengine secret key."""
    region: NullReference[Self, str] = NullReference(str, default=None)
    """Optional regional endpoint."""
    host: NullReference[Self, str] = NullReference(str, default=None)
    """Optional API host override."""
    scheme: NullReference[Self, str] = NullReference(str, default=None)
    """Optional URL scheme (http or https)."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerWebSupport(DataType):
    """WebSupport."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["WebSupport"]] = Reference(
        Literal["WebSupport"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key_id: Reference[Self, str] = Reference(str)
    """WebSupport API key identifier."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """WebSupport API secret."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerYandexCloud(DataType):
    """Yandex Cloud."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["YandexCloud"]] = Reference(
        Literal["YandexCloud"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    folder_id: Reference[Self, str] = Reference(str)
    """Yandex Cloud folder ID that owns the DNS zone."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    api_key: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """Base64-encoded IAM service account key JSON."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class DnsServerPowerDns(DataType):
    """PowerDNS Authoritative."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["PowerDns"]] = Reference(
        Literal["PowerDns"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Base URL of the PowerDNS HTTP API (defaults to http://localhost:8081)."""
    server_id: NullReference[Self, str] = NullReference(str, default=None)
    """PowerDNS server ID used in API paths (defaults to localhost)."""
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """PowerDNS API key."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class SqlAuthStoreDefault(DataType):
    """Use data store (SQL only)."""

    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SqliteStore(DataType):
    """SQLite."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Sqlite"]] = Reference(
        Literal["Sqlite"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: Reference[Self, str] = Reference(str)
    """
    Path to the SQLite database file, created if missing. When a directory is given, the
    database is stored in it as stalwart.db.
    """
    pool_workers: NullReference[Self, int] = NullReference(int, default=None)
    """
    Number of worker threads to use for the store, defaults to the number of cores.
    """
    pool_max_connections: NullReference[Self, int] = NullReference(int, default=None)
    """
    Maximum number of connections to the store. When unset, the number of worker
    threads, between 4 and 16.
    """


class SqlDirectory(DataType):
    """SQL Database."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Sql"]] = Reference(
        Literal["Sql"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this directory."""
    store: Reference[Self, SqlAuthStore] = Reference(SqlAuthStore, default=...)
    """Storage backend where accounts and groups are stored."""
    column_email: Reference[Self, str] = Reference(str, default="name")
    """
    Column holding the account's primary e-mail address. When the column is missing from
    the result or does not hold an address, the login name is used as the address at
    sign-in, and recipient lookups find no aliases or groups.
    """
    column_secret: Reference[Self, str] = Reference(str, default="secret")
    """Column name for the account password."""
    column_class: NullReference[Self, str] = NullReference(str, default="type")
    """Column name for account type."""
    column_description: NullReference[Self, str] = NullReference(
        str, default="description"
    )
    """Column name for account full name or description."""
    query_login: Reference[Self, str] = Reference(
        str,
        default=(
            "SELECT name, secret, description, type FROM accounts WHERE "
            "name = $1 AND active = true"
        ),
    )
    """Query to obtain the account details by login e-mail address."""
    query_recipient: Reference[Self, str] = Reference(
        str,
        default=(
            "SELECT name, secret, description, type FROM accounts WHERE "
            "name = $1 AND active = true"
        ),
    )
    """Query to obtain the account details by recipient e-mail address or alias."""
    query_member_of: NullReference[Self, str] = NullReference(
        str, default="SELECT member_of FROM group_members WHERE name = $1"
    )
    """Query to obtain the groups an account is member of."""
    query_email_aliases: NullReference[Self, str] = NullReference(
        str, default="SELECT address FROM emails WHERE name = $1"
    )
    """Query to obtain the e-mail aliases of an account."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this directory belongs to.

    Enterprise feature.
    """


class HurricaneCredential(DataType):
    zone: Reference[Self, str] = Reference(str)
    """DNS zone (origin) the credential applies to."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """DDNS key for the zone."""


class DnsServerHurricane(DataType):
    """Hurricane Electric."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Hurricane"]] = Reference(
        Literal["Hurricane"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    credentials: DictReference[Self, str, HurricaneCredential] = DictReference(
        str, HurricaneCredential, default=...
    )
    """Per-zone Hurricane Electric DDNS keys."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class JokerAuthApiKey(DataType):
    """API Key."""

    data_type: Reference[Self, Literal["ApiKey"]] = Reference(
        Literal["ApiKey"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Joker DMAPI API key."""


class JokerAuthUsernamePassword(DataType):
    """Username and Password."""

    data_type: Reference[Self, Literal["UsernamePassword"]] = Reference(
        Literal["UsernamePassword"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """Joker DMAPI account username."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Joker DMAPI account password."""


class DnsServerJoker(DataType):
    """Joker."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Joker"]] = Reference(
        Literal["Joker"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of this DNS server."""
    auth: Reference[Self, JokerAuth] = Reference(JokerAuth, default=...)
    """Joker authentication method."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Request timeout for the DNS server.

    In milliseconds.
    """
    ttl: Reference[Self, int] = Reference(int, default=300000)
    """
    The TTL for new DNS record.

    In milliseconds.
    """
    poll_interval: Reference[Self, int] = Reference(int, default=15000)
    """
    How often to check for DNS records to propagate.

    In milliseconds.
    """
    propagation_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    How long to wait for DNS records to propagate.

    In milliseconds.
    """
    propagation_delay: NullReference[Self, int] = NullReference(int, default=None)
    """
    Initial delay before first propagation check (useful for slow providers).

    In milliseconds.
    """
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DNS server belongs to.

    Enterprise feature.
    """


class BrandText(DataType):
    display_name: NullReference[Self, str] = NullReference(str, default=None)
    """
    Display name.

    Enterprise feature.
    """
    footer_text: NullReference[Self, str] = NullReference(str, default=None)
    """Footer text."""
    cookie_notice: NullReference[Self, str] = NullReference(str, default=None)
    """Cookie notice."""


class PublicLinkText(DataType):
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Address of the page in this language."""
    text: NullReference[Self, str] = NullReference(str, default=None)
    """Text shown on the public about page."""


class PublicLink(DataType):
    kind: Reference[Self, PublicLinkKind | str] = Reference(
        PublicLinkKind | str, default=PublicLinkKind.OTHER
    )
    """What the link points to; decides its default label and where it is shown."""
    label: NullReference[Self, str] = NullReference(str, default=None)
    """Label shown to visitors. When empty, the default label of the kind is used."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """
    Address of the page. Use mailto: for contact addresses. A link needs an address, a
    text or both.
    """
    text: NullReference[Self, str] = NullReference(str, default=None)
    """Text shown on the public about page instead of, or in addition to, the link."""
    translations: DictReference[Self, Locale | str, PublicLinkText] = DictReference(
        Locale | str, PublicLinkText, default=...
    )
    """
    Label, address and text in other languages, chosen like the brand translations;
    empty fields use the values above.
    """


class RedisStore(DataType):
    """Redis."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Redis"]] = Reference(
        Literal["Redis"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str, default="redis://127.0.0.1")
    """URL of the Redis server."""
    connect_timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum time to wait for a new connection to the Redis server to be established.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the Redis server."""
    pool_max_connections: Reference[Self, int] = Reference(int, default=10)
    """Maximum number of connections to the store."""
    pool_timeout_create: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for creating a new connection.

    In milliseconds.
    """
    pool_timeout_wait: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for waiting for a connection from the pool.

    In milliseconds.
    """
    pool_timeout_recycle: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for recycling a connection.

    In milliseconds.
    """


class RedisClusterStore(DataType):
    """Redis Cluster."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["RedisCluster"]] = Reference(
        Literal["RedisCluster"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    urls: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """URL(s) of the Redis server(s)."""
    connect_timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum time to wait for a new connection to the Redis server to be established.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the Redis server."""
    protocol_version: Reference[Self, RedisProtocol | str] = Reference(
        RedisProtocol | str, default=RedisProtocol.RESP2
    )
    """Protocol Version."""
    auth_username: NullReference[Self, str] = NullReference(str, default=None)
    """Username to connect to the store."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the store."""
    max_retry_wait: NullReference[Self, int] = NullReference(int, default=None)
    """
    Maximum time to wait between retries.

    In milliseconds.
    """
    min_retry_wait: NullReference[Self, int] = NullReference(int, default=None)
    """
    Minimum time to wait between retries.

    In milliseconds.
    """
    max_retries: NullReference[Self, int] = NullReference(int, default=None)
    """Number of retries to connect to the Redis cluster."""
    read_from_replicas: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to read from replicas."""
    pool_max_connections: Reference[Self, int] = Reference(int, default=10)
    """Maximum number of connections to the store."""
    pool_timeout_create: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for creating a new connection.

    In milliseconds.
    """
    pool_timeout_wait: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for waiting for a connection from the pool.

    In milliseconds.
    """
    pool_timeout_recycle: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for recycling a connection.

    In milliseconds.
    """


class RedisSentinelStore(DataType):
    """Redis Sentinel."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["RedisSentinel"]] = Reference(
        Literal["RedisSentinel"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    urls: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Address(es) of the Sentinel node(s)."""
    service_name: Reference[Self, str] = Reference(str, default="mymaster")
    """Name of the monitored master (service) to query via the Sentinels."""
    connect_timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum time to wait for a new connection to the Redis server to be established.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the Redis server."""
    protocol_version: Reference[Self, RedisProtocol | str] = Reference(
        RedisProtocol | str, default=RedisProtocol.RESP2
    )
    """Protocol Version."""
    auth_username: NullReference[Self, str] = NullReference(str, default=None)
    """Username to connect to the data nodes."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the data nodes."""
    sentinel_username: NullReference[Self, str] = NullReference(str, default=None)
    """Username to connect to the Sentinel nodes."""
    sentinel_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Password to connect to the Sentinel nodes."""
    pool_max_connections: Reference[Self, int] = Reference(int, default=10)
    """Maximum number of connections to the store."""
    pool_timeout_create: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for creating a new connection.

    In milliseconds.
    """
    pool_timeout_wait: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for waiting for a connection from the pool.

    In milliseconds.
    """
    pool_timeout_recycle: NullReference[Self, int] = NullReference(int, default=30000)
    """
    Timeout for recycling a connection.

    In milliseconds.
    """


class KeepTlsDisabled(DataType):
    """Plaintext, authenticated with the cluster secret."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class KeepTlsRawPublicKeys(DataType):
    """Mutual TLS with raw public keys."""

    data_type: Reference[Self, Literal["RawPublicKeys"]] = Reference(
        Literal["RawPublicKeys"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key_path: Reference[Self, str] = Reference(str)
    """Path of this node's private key file, in PEM or DER format."""
    server_keys_path: Reference[Self, str] = Reference(str)
    """
    Path of the PEM file listing the public keys of the Stalwart Keep servers to accept.
    """


class KeepTlsAuthority(DataType):
    """Mutual TLS with certificates from a cluster CA."""

    data_type: Reference[Self, Literal["Authority"]] = Reference(
        Literal["Authority"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    ca_path: Reference[Self, str] = Reference(str)
    """Path of the cluster CA certificate file."""
    cert_path: Reference[Self, str] = Reference(str)
    """Path of this node's certificate chain file."""
    key_path: Reference[Self, str] = Reference(str)
    """Path of this node's private key file."""
    server_name: NullReference[Self, str] = NullReference(str, default=None)
    """
    Name the server certificates must carry. Leave empty to use the host of each server.
    """


class KeepStore(DataType):
    """Stalwart Keep."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Keep"]] = Reference(
        Literal["Keep"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    hosts: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Stalwart Keep servers to connect to, as host:port pairs. With cluster discovery
    these are the seeds from which the members are learned; without it only the first
    one is used.
    """
    cluster_discovery: Reference[Self, bool] = Reference(bool, default=...)
    """
    Learn the members of a Stalwart Keep cluster from the servers listed and place each
    key on the member that owns it. Requires the cluster secret.
    """
    secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """
    Cluster secret, as 32 hexadecimal digits. Required for cluster discovery and for
    connections without TLS. When set, each request is sent directly to the shard that
    owns its key.
    """
    tls: Reference[Self, KeepTls] = Reference(KeepTls, default=...)
    """How connections to Stalwart Keep are protected and authenticated."""
    connections: Reference[Self, int] = Reference(int, default=16)
    """Number of connections per server when no cluster secret is set."""
    shard_connections: Reference[Self, int] = Reference(int, default=2)
    """Number of connections per server shard when the cluster secret is set."""
    stream_mode: Reference[Self, KeepStreamMode | str] = Reference(
        KeepStreamMode | str, default=KeepStreamMode.EVERYWHERE
    )
    """Which servers carry cluster events when this store is the cluster coordinator."""
    connect_timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Maximum time to wait for the servers when the store is opened, and for a connection
    to be established.

    In milliseconds.
    """
    attempt_timeout: Reference[Self, int] = Reference(int, default=1000)
    """
    Maximum time to wait for the reply to one attempt of a request.

    In milliseconds.
    """
    deadline: Reference[Self, int] = Reference(int, default=5000)
    """
    Maximum time a request may take over all its attempts. Must not be shorter than the
    attempt timeout.

    In milliseconds.
    """


class DmarcExtension(DataType):
    name: Reference[Self, str] = Reference(str)
    """Extension identifier."""
    definition: Reference[Self, str] = Reference(str)
    """Extension content or value."""


class DmarcPolicyOverrideReason(DataType):
    override_type: Reference[Self, DmarcPolicyOverride | str] = Reference(
        DmarcPolicyOverride | str, default=...
    )
    """Type of policy override applied."""
    comment: NullReference[Self, str] = NullReference(str, default=None)
    """Additional explanation for the override."""


class DmarcDkimResult(DataType):
    domain: Reference[Self, str] = Reference(str)
    """Domain that signed the message."""
    selector: Reference[Self, str] = Reference(str)
    """DKIM selector used for signing."""
    result: Reference[Self, DkimAuthResult | str] = Reference(
        DkimAuthResult | str, default=...
    )
    """DKIM verification result."""
    human_result: NullReference[Self, str] = NullReference(str, default=None)
    """Human-readable explanation of the result."""


class DmarcSpfResult(DataType):
    domain: Reference[Self, str] = Reference(str)
    """Domain checked for SPF."""
    scope: Reference[Self, SpfDomainScope | str] = Reference(
        SpfDomainScope | str, default=...
    )
    """Which identity was checked."""
    result: Reference[Self, SpfAuthResult | str] = Reference(
        SpfAuthResult | str, default=...
    )
    """SPF verification result."""
    human_result: NullReference[Self, str] = NullReference(str, default=None)
    """Human-readable explanation of the result."""


class DmarcReportRecord(DataType):
    envelope_from: Reference[Self, str] = Reference(str)
    """Envelope sender domain (MAIL FROM)."""
    header_from: Reference[Self, str] = Reference(str)
    """Domain from the message From header."""
    source_ip: NullReference[Self, str] = NullReference(str, default=None)
    """IP address of the sending mail server."""
    count: Reference[Self, int] = Reference(int, default=0)
    """Number of messages from this source matching this result."""
    evaluated_disposition: Reference[Self, DmarcActionDisposition | str] = Reference(
        DmarcActionDisposition | str, default=...
    )
    """Action taken on the messages."""
    evaluated_dkim: Reference[Self, DmarcResult | str] = Reference(
        DmarcResult | str, default=...
    )
    """DMARC result based on DKIM authentication."""
    evaluated_spf: Reference[Self, DmarcResult | str] = Reference(
        DmarcResult | str, default=...
    )
    """DMARC result based on SPF authentication."""
    policy_override_reasons: DictReference[Self, str, DmarcPolicyOverrideReason] = (
        DictReference(str, DmarcPolicyOverrideReason, default=...)
    )
    """Reasons why the evaluated disposition differs from the published policy."""
    envelope_to: NullReference[Self, str] = NullReference(str, default=None)
    """Envelope recipient domain."""
    dkim_results: DictReference[Self, str, DmarcDkimResult] = DictReference(
        str, DmarcDkimResult, default=...
    )
    """DKIM authentication results for the messages."""
    spf_results: DictReference[Self, str, DmarcSpfResult] = DictReference(
        str, DmarcSpfResult, default=...
    )
    """SPF authentication results for the messages."""
    extensions: DictReference[Self, str, DmarcExtension] = DictReference(
        str, DmarcExtension, default=...
    )
    """Custom vendor-specific extensions to this record."""


class DmarcReport(DataType):
    org_name: Reference[Self, str] = Reference(str)
    """Name of the organization that generated the report."""
    email: Reference[Self, str] = Reference(str)
    """Contact email address of the reporting organization."""
    report_id: Reference[Self, str] = Reference(str)
    """Unique identifier for this report."""
    policy_domain: Reference[Self, str] = Reference(str)
    """Domain for which the DMARC policy is published."""
    version: Reference[Self, float] = Reference(float, default=1.0)
    """DMARC report format version."""
    extra_contact_info: NullReference[Self, str] = NullReference(str, default=None)
    """Additional contact information for the reporting organization."""
    generator: NullReference[Self, str] = NullReference(str, default=None)
    """Name and version of the software that generated the report."""
    date_range_start: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Start of the reporting period."""
    date_range_end: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """End of the reporting period."""
    policy_version: NullReference[Self, str] = NullReference(str, default=None)
    """Version of the published DMARC policy."""
    policy_adkim: Reference[Self, DmarcAlignment | str] = Reference(
        DmarcAlignment | str, default=...
    )
    """DKIM alignment mode specified in the policy."""
    policy_aspf: Reference[Self, DmarcAlignment | str] = Reference(
        DmarcAlignment | str, default=...
    )
    """SPF alignment mode specified in the policy."""
    policy_disposition: Reference[Self, DmarcDisposition | str] = Reference(
        DmarcDisposition | str, default=...
    )
    """Requested handling policy for failing messages."""
    policy_subdomain_disposition: Reference[Self, DmarcDisposition | str] = Reference(
        DmarcDisposition | str, default=...
    )
    """Requested handling policy for failing messages from subdomains."""
    policy_np: Reference[Self, DmarcDisposition | str] = Reference(
        DmarcDisposition | str, default=DmarcDisposition.UNSPECIFIED
    )
    """Requested handling policy for failing messages from non-existent subdomains."""
    policy_testing_mode: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the policy is in testing mode."""
    policy_discovery_method: Reference[Self, DmarcDiscovery | str] = Reference(
        DmarcDiscovery | str, default=DmarcDiscovery.UNSPECIFIED
    )
    """Method used to discover the DMARC policy record."""
    policy_failure_reporting_options: DictReference[
        Self, FailureReportingOption | str, bool
    ] = DictReference(FailureReportingOption | str, bool, default=...)
    """Conditions under which failure reports should be generated."""
    records: DictReference[Self, str, DmarcReportRecord] = DictReference(
        str, DmarcReportRecord, default=...
    )
    """Aggregated authentication results grouped by source."""
    errors: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Errors encountered during report generation."""
    extensions: DictReference[Self, str, DmarcExtension] = DictReference(
        str, DmarcExtension, default=...
    )
    """Custom vendor-specific extensions to the report."""


class ShardedInMemoryStore(DataType):
    """Sharded Store."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Sharded"]] = Reference(
        Literal["Sharded"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    stores: DictReference[Self, str, InMemoryStoreBase] = DictReference(
        str, InMemoryStoreBase, default=...
    )
    """Stores to use for sharding."""


class TlsFailureDetails(DataType):
    result_type: Reference[Self, TlsResultType | str] = Reference(
        TlsResultType | str, default=...
    )
    """Type of failure encountered."""
    failed_session_count: Reference[Self, int] = Reference(int, default=0)
    """Number of sessions that failed with this error."""
    failure_reason_code: NullReference[Self, str] = NullReference(str, default=None)
    """Error code or reason string for the failure."""
    additional_information: NullReference[Self, str] = NullReference(str, default=None)
    """Additional context about the failure."""
    sending_mta_ip: NullReference[Self, str] = NullReference(str, default=None)
    """IP address of the sending mail server."""
    receiving_mx_hostname: NullReference[Self, str] = NullReference(str, default=None)
    """Hostname of the receiving mail server."""
    receiving_mx_helo: NullReference[Self, str] = NullReference(str, default=None)
    """HELO/EHLO string of the receiving mail server."""
    receiving_ip: NullReference[Self, str] = NullReference(str, default=None)
    """IP address of the receiving mail server."""


class TlsReportPolicy(DataType):
    policy_domain: Reference[Self, str] = Reference(str)
    """Domain the policy applies to."""
    policy_type: Reference[Self, TlsPolicyType | str] = Reference(
        TlsPolicyType | str, default=...
    )
    """Type of TLS policy that was evaluated."""
    policy_strings: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Raw policy strings as retrieved."""
    mx_hosts: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """MX hostnames covered by the policy."""
    total_successful_sessions: Reference[Self, int] = Reference(int, default=0)
    """Number of sessions that successfully established TLS."""
    total_failed_sessions: Reference[Self, int] = Reference(int, default=0)
    """Number of sessions that failed TLS establishment."""
    failure_details: DictReference[Self, str, TlsFailureDetails] = DictReference(
        str, TlsFailureDetails, default=...
    )
    """Details of TLS failures encountered."""


class TlsReport(DataType):
    report_id: Reference[Self, str] = Reference(str)
    """Unique identifier for this report."""
    organization_name: NullReference[Self, str] = NullReference(str, default=None)
    """Name of the organization that generated the report."""
    contact_info: NullReference[Self, str] = NullReference(str, default=None)
    """Contact information for the reporting organization."""
    date_range_start: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Start of the reporting period."""
    date_range_end: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """End of the reporting period."""
    policies: DictReference[Self, str, TlsReportPolicy] = DictReference(
        str, TlsReportPolicy, default=...
    )
    """Policy evaluation results for each domain."""
