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
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import (
    FoundationDbStore,
    MySqlStore,
    PostgreSqlStore,
    SecretKeyEnvironmentVariable,
    SecretKeyFile,
    SecretKeyOptional,
)

type BlobStoreVariant = Annotated[
    Annotated[BlobStoreDefault, Tag("Default")]
    | Annotated[ShardedBlobStore, Tag("Sharded")]
    | Annotated[S3Store, Tag("S3")]
    | Annotated[AzureStore, Tag("Azure")]
    | Annotated[FileSystemStore, Tag("FileSystem")]
    | Annotated[FoundationDbStore, Tag("FoundationDb")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")],
    BY_TYPE,
]
"""BlobStore of any variant, by its `@type`."""


type BlobStoreBase = Annotated[
    Annotated[S3Store, Tag("S3")]
    | Annotated[AzureStore, Tag("Azure")]
    | Annotated[FileSystemStore, Tag("FileSystem")]
    | Annotated[FoundationDbStore, Tag("FoundationDb")]
    | Annotated[PostgreSqlStore, Tag("PostgreSql")]
    | Annotated[MySqlStore, Tag("MySql")],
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


class BlobStoreDefault(DataType):
    """Use data store."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Default"]] = Reference(
        Literal["Default"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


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
    access_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """The access key for the Azure Storage Account."""
    sas_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """SAS Token, when not using accessKey based authentication."""
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Connection timeout to the database.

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


class FileSystemStore(DataType):
    """Filesystem."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["FileSystem"]] = Reference(
        Literal["FileSystem"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: Reference[Self, str] = Reference(str)
    """Where to store the data in the server's filesystem."""
    depth: Reference[Self, int] = Reference(int, default=2)
    """Maximum depth of nested directories."""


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
    custom_endpoint: Reference[Self, str] = Reference(str)
    """Endpoint URL."""
    custom_region: Reference[Self, str] = Reference(str)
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
    """S3-compatible."""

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
    Connection timeout to the S3 service.

    In milliseconds.
    """
    verify_after_write: Reference[Self, bool] = Reference(bool, default=True)
    """
    After each successful write, verify the object is readable on the backend. Defends
    against the rare case where an S3-compatible backend returns success but does not
    actually persist the data. Adds one extra request per write.
    """
    access_key: Reference[Self, PublicStringOptional] = Reference(
        PublicStringOptional, default=...
    )
    """Identifies the S3 account."""
    secret_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """The secret key for the S3 account."""
    security_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Security token for temporary credentials."""
    session_token: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """Temporary session token for the S3 account."""
    profile: NullReference[Self, str] = NullReference(str, default=None)
    """
    Used when retrieving credentials from a shared credentials file. If specified, the
    server will use the access key ID, secret access key, and session token (if
    available) associated with the given profile.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Allow invalid TLS certificates when connecting to the S3 service."""


class ShardedBlobStore(DataType):
    """Sharded Blob Store."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Sharded"]] = Reference(
        Literal["Sharded"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    stores: DictReference[Self, str, BlobStoreBase] = DictReference(
        str, BlobStoreBase, default=...
    )
    """Stores to use for sharding."""


class BlobStore(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the blob storage backend for messages and files."""

    __data_type_name__: ClassVar[str] = "x:BlobStore"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "Default",
            "Sharded",
            "S3",
            "Azure",
            "FileSystem",
            "FoundationDb",
            "PostgreSql",
            "MySql",
        ],
    ] = Reference(
        Literal[
            "Default",
            "Sharded",
            "S3",
            "Azure",
            "FileSystem",
            "FoundationDb",
            "PostgreSql",
            "MySql",
        ],
        attr_name="@type",
        init=False,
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
    ) -> MethodChain[GetResponse[BlobStoreVariant]]:
        """
        Fetch BlobStore objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[BlobStoreVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, BlobStoreVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy BlobStore objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
