# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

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

from jmapy.capability.stalwart.enums import PublicKeyCapability, PublicKeyKind


class PublicKeyWarning(StrEnum):
    WEAK_RSA = "weakRsa"
    """RSA key shorter than 3072 bits."""
    NO_KNOWN_DECRYPTOR = "noKnownDecryptor"
    """No common mail client can decrypt messages for this key type."""
    POST_QUANTUM_ONLY = "postQuantumOnly"
    """Only post-quantum keys, some clients cannot decrypt."""
    EXPIRES_SOON = "expiresSoon"
    """Expires within 14 days."""
    ADDRESS_MISMATCH = "addressMismatch"
    """None of the key's addresses belong to this account."""
    UNUSABLE = "unusable"
    """The key cannot be used for encryption."""


class PublicKey(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a public key for email encryption (OpenPGP or S/MIME)."""

    __data_type_name__: ClassVar[str] = "x:PublicKey"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier for the account this public key belongs to.

    It can't be changed once the object is created.
    """
    key: Reference[Self, str] = Reference(str)
    """OpenPGP key or S/MIME certificate, armored, PEM, or binary encoded as base64."""
    description: Reference[Self, str] = Reference(str)
    """Description of the public key."""
    strict_key_wrap_encoding: Reference[Self, bool] = Reference(bool, default=...)
    """
    Use the RFC 5753 key wrap encoding for elliptic-curve S/MIME certificates; required
    by gpgsm and KMail, may not be readable by Microsoft Outlook.
    """
    authenticated_encryption: Reference[Self, bool] = Reference(bool, default=...)
    """
    All mail clients holding the private key can read AES-GCM with RSA-OAEP. Applies to
    S/MIME RSA and elliptic-curve keys. Apple Mail and Thunderbird ESR cannot read it.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the public key."""
    kind: NullReference[Self, PublicKeyKind | str] = NullReference(
        PublicKeyKind | str, init=False
    )
    """Type of key, taken from the key itself."""
    key_type: NullReference[Self, str] = NullReference(str, init=False)
    """Type of key and its encryption algorithms, taken from the key itself."""
    fingerprints: DictReference[Self, str, bool] = DictReference(str, bool, init=False)
    """Fingerprints of the keys or certificates used for encryption."""
    capabilities: DictReference[Self, PublicKeyCapability | str, bool] = DictReference(
        PublicKeyCapability | str, bool, init=False
    )
    """Encryption features supported by the key."""
    warnings: DictReference[Self, PublicKeyWarning | str, bool] = DictReference(
        PublicKeyWarning | str, bool, init=False
    )
    """Issues detected in the key that may affect security or compatibility."""
    email_addresses: DictReference[Self, str, bool] = DictReference(
        str, bool, init=False
    )
    """Email addresses bound to the key, taken from the key itself."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Expiration date of the key, taken from the key itself."""
