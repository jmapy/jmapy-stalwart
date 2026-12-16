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
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import SecretText


class Dkim2Flag(StrEnum):
    FEEDBACK = "feedback"
    """Request feedback about how the message is handled during delivery."""


class Dkim2HashAlgorithm(StrEnum):
    SHA256 = "sha256"
    """SHA-256."""
    SHA512 = "sha512"
    """SHA-512."""


class DkimCanonicalization(StrEnum):
    RELAXED_RELAXED = "relaxed/relaxed"
    """Relaxed/Relaxed."""
    SIMPLE_SIMPLE = "simple/simple"
    """Simple/Simple."""
    RELAXED_SIMPLE = "relaxed/simple"
    """Relaxed/Simple."""
    SIMPLE_RELAXED = "simple/relaxed"
    """Simple/Relaxed."""


class DkimHash(StrEnum):
    SHA256 = "sha256"
    """SHA-256."""
    SHA1 = "sha1"
    """SHA-1."""


class DkimRotationStage(StrEnum):
    ACTIVE = "active"
    """DKIM key is published in DNS and used for signing."""
    PENDING = "pending"
    """DKIM key is scheduled for DNS publication and not yet active."""
    RETIRING = "retiring"
    """DKIM key has been superseded by a new key but still published in DNS."""
    RETIRED = "retired"
    """DKIM key has been removed from DNS and is pending deletion."""


type DkimSignatureVariant = Annotated[
    Annotated[Dkim1Signature, Tag("Dkim1Ed25519Sha256")]
    | Annotated[Dkim1Signature, Tag("Dkim1RsaSha256")]
    | Annotated[Dkim2Signature, Tag("Dkim2Ed25519Sha256")]
    | Annotated[Dkim2Signature, Tag("Dkim2RsaSha256")]
    | Annotated[Dkim2Signature, Tag("Dkim2MlDsa44")],
    BY_TYPE,
]
"""DkimSignature of any variant, by its `@type`."""


class Dkim1Signature(DataType):
    """DKIM1 (Ed25519 SHA-256) or DKIM1 (RSA SHA-256)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Dkim1Ed25519Sha256", "Dkim1RsaSha256"]] = (
        Reference(Literal["Dkim1Ed25519Sha256", "Dkim1RsaSha256"], attr_name="@type")
    )
    """The variant this is, its `@type`."""
    selector: Reference[Self, str] = Reference(str)
    """Selector used to locate the DKIM public key in DNS."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """Identifier for the domain this DKIM signature is associated with."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DKIM signature belongs to.

    Enterprise feature.
    """
    headers: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of message headers to include in the DKIM signature."""
    canonicalization: Reference[Self, DkimCanonicalization | str] = Reference(
        DkimCanonicalization | str, default=DkimCanonicalization.RELAXED_RELAXED
    )
    """Canonicalization algorithm applied to the headers and body before signing."""
    expire: NullReference[Self, int] = NullReference(int, default=None)
    """
    Time after which this DKIM signature expires and should no longer be considered
    valid.

    In milliseconds.
    """
    report: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to request failure reports when signature verification fails on the
    recipient side.
    """
    auid: NullReference[Self, str] = NullReference(str, default=None)
    """Agent or user identifier included in the DKIM signature header."""
    third_party: NullReference[Self, str] = NullReference(str, default=None)
    """
    Authorized third-party signature value, used when signing on behalf of another
    domain.
    """
    third_party_hash: NullReference[Self, DkimHash | str] = NullReference(
        DkimHash | str, default=None
    )
    """
    Hashing algorithm used to verify the authorized third-party signature DNS record.
    """
    private_key: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """PEM-encoded private key used to sign outgoing messages."""
    stage: Reference[Self, DkimRotationStage | str] = Reference(
        DkimRotationStage | str, default=DkimRotationStage.ACTIVE
    )
    """Current stage of the DKIM key in its rotation lifecycle."""
    next_transition_at: NullReference[Self, UTCDate] = NullReference(
        UTCDate, default=None
    )
    """
    Date when this key will transition to the next rotation stage, or null if no
    transition is scheduled.
    """
    public_key: Reference[Self, str] = Reference(str, init=False)
    """
    Base64-encoded public key published in the p= tag of the DNS record, derived from
    the private key.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the DKIM signature."""


class Dkim2Signature(DataType):
    """DKIM2 (Ed25519 SHA-256), DKIM2 (RSA SHA-256) or DKIM2 (ML-DSA-44)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["Dkim2Ed25519Sha256", "Dkim2RsaSha256", "Dkim2MlDsa44"]
    ] = Reference(
        Literal["Dkim2Ed25519Sha256", "Dkim2RsaSha256", "Dkim2MlDsa44"],
        attr_name="@type",
    )
    """The variant this is, its `@type`."""
    selector: Reference[Self, str] = Reference(str)
    """Selector used to locate the DKIM public key in DNS."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """Identifier for the domain this DKIM signature is associated with."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this DKIM signature belongs to.

    Enterprise feature.
    """
    flags: DictReference[Self, Dkim2Flag | str, bool] = DictReference(
        Dkim2Flag | str, bool, default=...
    )
    """
    Flags added to the signature, such as a request for feedback about how the message
    is handled.
    """
    instance_hashes: DictReference[Self, Dkim2HashAlgorithm | str, bool] = (
        DictReference(Dkim2HashAlgorithm | str, bool, default=...)
    )
    """
    Hash algorithms used for the header and body hashes of the Message-Instance header
    fields added when signing.
    """
    private_key: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """PEM-encoded private key used to sign outgoing messages."""
    stage: Reference[Self, DkimRotationStage | str] = Reference(
        DkimRotationStage | str, default=DkimRotationStage.ACTIVE
    )
    """Current stage of the DKIM key in its rotation lifecycle."""
    next_transition_at: NullReference[Self, UTCDate] = NullReference(
        UTCDate, default=None
    )
    """
    Date when this key will transition to the next rotation stage, or null if no
    transition is scheduled.
    """
    public_key: Reference[Self, str] = Reference(str, init=False)
    """
    Base64-encoded public key published in the p= tag of the DNS record, derived from
    the private key.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the DKIM signature."""


class DkimSignature(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a DKIM signature used to sign outgoing email messages."""

    __data_type_name__: ClassVar[str] = "x:DkimSignature"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "Dkim1Ed25519Sha256",
            "Dkim1RsaSha256",
            "Dkim2Ed25519Sha256",
            "Dkim2RsaSha256",
            "Dkim2MlDsa44",
        ],
    ] = Reference(
        Literal[
            "Dkim1Ed25519Sha256",
            "Dkim1RsaSha256",
            "Dkim2Ed25519Sha256",
            "Dkim2RsaSha256",
            "Dkim2MlDsa44",
        ],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    selector: Reference[Self, str] = Reference(str, init=False)
    """Selector used to locate the DKIM public key in DNS."""
    domain_id: Reference[Self, ID] = Reference(ID, init=False)
    """Identifier for the domain this DKIM signature is associated with."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """
    Identifier for the tenant this DKIM signature belongs to.

    Enterprise feature.
    """
    private_key: Reference[Self, SecretText] = Reference(SecretText, init=False)
    """PEM-encoded private key used to sign outgoing messages."""
    public_key: Reference[Self, str] = Reference(str, init=False)
    """
    Base64-encoded public key published in the p= tag of the DNS record, derived from
    the private key.
    """
    stage: Reference[Self, DkimRotationStage | str] = Reference(
        DkimRotationStage | str, init=False
    )
    """Current stage of the DKIM key in its rotation lifecycle."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the DKIM signature."""
    next_transition_at: NullReference[Self, UTCDate] = NullReference(
        UTCDate, init=False
    )
    """
    Date when this key will transition to the next rotation stage, or null if no
    transition is scheduled.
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
    ) -> MethodChain[GetResponse[DkimSignatureVariant]]:
        """
        Fetch DkimSignature objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[DkimSignatureVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, DkimSignatureVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy DkimSignature objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
