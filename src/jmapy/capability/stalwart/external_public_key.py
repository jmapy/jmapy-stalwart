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
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.enums import PublicKeyCapability, PublicKeyKind


class ExternalPublicKeyStatus(StrEnum):
    ACTIVE = "active"
    """Active."""
    DISABLED = "disabled"
    """Disabled."""
    PENDING_APPROVAL = "pendingApproval"
    """Pending approval (the current key stays in use)."""
    REJECTED = "rejected"
    """Reject the replacement key."""


class KeyDiscoverySource(StrEnum):
    DNSSEC = "dnssec"
    """DNS (OPENPGPKEY and SMIMEA, DNSSEC required)."""
    WKD = "wkd"
    """Web Key Directory."""
    VKS = "vks"
    """keys.openpgp.org."""
    HKP = "hkp"
    """Keyservers (HKP)."""


class KeyTrust(StrEnum):
    MANUAL = "manual"
    """Manual."""
    VERIFIED = "verified"
    """Verified (CA chain or DNSSEC)."""
    DISCOVERED = "discovered"
    """Fetched from WKD or keys.openpgp.org."""
    HARVESTED = "harvested"
    """Harvested from authenticated mail without a CA chain."""
    UNVERIFIED = "unverified"
    """Unverified."""


class SmimeCipher(StrEnum):
    AES128_CBC = "aes128Cbc"
    """AES-128-CBC."""
    AES192_CBC = "aes192Cbc"
    """AES-192-CBC."""
    AES256_CBC = "aes256Cbc"
    """AES-256-CBC."""
    AES128_GCM = "aes128Gcm"
    """AES-128-GCM."""
    AES192_GCM = "aes192Gcm"
    """AES-192-GCM."""
    AES256_GCM = "aes256Gcm"
    """AES-256-GCM."""
    CHA_CHA20_POLY1305 = "chaCha20Poly1305"
    """ChaCha20-Poly1305."""


type KeySource = Annotated[
    Annotated[KeySourceManual, Tag("Manual")]
    | Annotated[KeySourceAutomatic, Tag("Automatic")]
    | Annotated[KeySourceHarvestedSmime, Tag("HarvestedSmime")]
    | Annotated[KeySourceHarvestedPgp, Tag("HarvestedPgp")]
    | Annotated[KeySourceAutocrypt, Tag("Autocrypt")],
    BY_TYPE,
]


class KeySourceManual(DataType):
    """Enter the key manually."""

    data_type: Reference[Self, Literal["Manual"]] = Reference(
        Literal["Manual"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class KeySourceAutomatic(DataType):
    """Keep the key up to date from a discovery method."""

    data_type: Reference[Self, Literal["Automatic"]] = Reference(
        Literal["Automatic"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    method: Reference[Self, KeyDiscoverySource | str] = Reference(
        KeyDiscoverySource | str, default=...
    )
    """Where the key is fetched from."""


class KeySourceHarvestedSmime(DataType):
    """Learned from an S/MIME signature."""

    data_type: Reference[Self, Literal["HarvestedSmime"]] = Reference(
        Literal["HarvestedSmime"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class KeySourceHarvestedPgp(DataType):
    """Learned from an OpenPGP signature."""

    data_type: Reference[Self, Literal["HarvestedPgp"]] = Reference(
        Literal["HarvestedPgp"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class KeySourceAutocrypt(DataType):
    """Learned from an Autocrypt header."""

    data_type: Reference[Self, Literal["Autocrypt"]] = Reference(
        Literal["Autocrypt"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ExternalPublicKey(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:ExternalPublicKey` object.

    Public key of a remote recipient used by the encryption gateway, entered manually,
    kept up to date from a discovery method or learned from received mail.
    """

    __data_type_name__: ClassVar[str] = "x:ExternalPublicKey"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    email_address: Reference[Self, str] = Reference(str)
    """Address the key is used for."""
    source: Reference[Self, KeySource] = Reference(KeySource, default=...)
    """Where the key comes from; it cannot be changed once the key is created."""
    key: NullReference[Self, str] = NullReference(str, default=None)
    """
    OpenPGP key or S/MIME certificate, armored, PEM, or binary encoded as base64; an
    S/MIME certificate may be followed by its intermediate certificates.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the key."""
    status: Reference[Self, ExternalPublicKeyStatus | str] = Reference(
        ExternalPublicKeyStatus | str, default=ExternalPublicKeyStatus.ACTIVE
    )
    """Whether the key is used."""
    pinned: Reference[Self, bool] = Reference(bool, default=...)
    """Never replace this key automatically."""
    authenticated_encryption: Reference[Self, bool] = Reference(bool, default=...)
    """
    All mail clients holding the private key can read AES-GCM with RSA-OAEP. Applies to
    S/MIME RSA and elliptic-curve keys. Apple Mail and Thunderbird ESR cannot read it.
    """
    kind: NullReference[Self, PublicKeyKind | str] = NullReference(
        PublicKeyKind | str, init=False
    )
    """Type of key, taken from the key itself."""
    key_type: NullReference[Self, str] = NullReference(str, init=False)
    """Type of key and its encryption algorithms, taken from the key itself."""
    fingerprint: NullReference[Self, str] = NullReference(str, init=False)
    """Fingerprint of the key or certificate used for encryption."""
    capabilities: DictReference[Self, PublicKeyCapability | str, bool] = DictReference(
        PublicKeyCapability | str, bool, init=False
    )
    """Encryption features supported by the key."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """
    When the key stops being used: its own expiration date or, for keys from DNSSEC, the
    end of the DNS TTL.
    """
    trust: Reference[Self, KeyTrust | str] = Reference(KeyTrust | str, init=False)
    """Trust level derived from the source and certificate validation."""
    next_key: NullReference[Self, str] = NullReference(str, init=False)
    """Replacement key waiting for approval, or for the current key to expire."""
    next_key_type: NullReference[Self, str] = NullReference(str, init=False)
    """Type of the replacement key and its encryption algorithms."""
    next_fingerprint: NullReference[Self, str] = NullReference(str, init=False)
    """Fingerprint of the replacement key."""
    next_capabilities: DictReference[Self, PublicKeyCapability | str, bool] = (
        DictReference(PublicKeyCapability | str, bool, init=False)
    )
    """Encryption features supported by the replacement key."""
    next_expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Expiration date of the replacement key."""
    smime_ciphers: DictReference[Self, SmimeCipher | str, bool] = DictReference(
        SmimeCipher | str, bool, init=False
    )
    """
    Content encryption algorithms advertised by the recipient in signed S/MIME messages.
    """
    smime_oaep: Reference[Self, bool] = Reference(bool, init=False)
    """
    Whether the recipient advertised support for RSA-OAEP in signed S/MIME messages.
    """
    smime_signed_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Signing time of the message the S/MIME capabilities were learned from."""
    first_seen: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """When the key was first stored."""
    last_seen: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """When the key was last seen in a discovery result or received message."""
    last_checked: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the key was last confirmed by its discovery method or certificate check."""
    next_check_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """When the key is next fetched or checked."""
    blocked_fingerprints: DictReference[Self, str, bool] = DictReference(
        str, bool, init=False
    )
    """Fingerprints of keys that were revoked or rejected and are not accepted again."""
