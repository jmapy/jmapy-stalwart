# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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
    """OpenPGP or S/MIME public key data."""
    description: Reference[Self, str] = Reference(str)
    """Description of the public key."""
    email_addresses: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Email addresses associated with the public key."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """Expiration date of the public key."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the public key."""
