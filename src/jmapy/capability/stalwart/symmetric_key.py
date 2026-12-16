# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData

from jmapy.capability.stalwart.common import SecretKey


class SymmetricCipher(StrEnum):
    AES256_GCM = "aes256Gcm"
    """AES-256-GCM."""
    CHACHA20_POLY1305 = "chacha20Poly1305"
    """ChaCha20-Poly1305."""


class SymmetricKey(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines a symmetric key used to encrypt blobs at rest.

    Blobs encrypted with a key cannot be read without it, so keys can only be deleted by
    the recovery administrator.
    """

    __data_type_name__: ClassVar[str] = "x:SymmetricKey"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    description: Reference[Self, str] = Reference(str)
    """Description of the key."""
    cipher: Reference[Self, SymmetricCipher | str] = Reference(
        SymmetricCipher | str, default=SymmetricCipher.AES256_GCM
    )
    """
    Encryption algorithm, which cannot be changed after the key is created.

    It can't be changed once the object is created.
    """
    key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """
    Base64-encoded 256-bit key (for example, generated with `openssl rand -base64 32`),
    which cannot be changed after the key is created.

    It can't be changed once the object is created.
    """
    fingerprint: Reference[Self, str] = Reference(str, init=False)
    """
    Fingerprint of the key, used to detect a changed key file or environment variable.
    """
