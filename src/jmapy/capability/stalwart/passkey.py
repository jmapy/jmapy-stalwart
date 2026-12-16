# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)


class PasskeyRegistration(DataType):
    client_data_json: Reference[Self, str] = Reference(str)
    """Client data JSON returned by the authenticator, base64url encoded."""
    attestation_object: Reference[Self, str] = Reference(str)
    """Attestation object returned by the authenticator, base64url encoded."""


class Passkey(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Passkey for passwordless sign-in to the account."""

    __data_type_name__: ClassVar[str] = "x:Passkey"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    description: Reference[Self, str] = Reference(str)
    """Name of the passkey."""
    registration: NullReference[Self, PasskeyRegistration] = NullReference(
        PasskeyRegistration, default=None
    )
    """
    WebAuthn registration response produced by the authenticator, only accepted on
    creation.

    It can't be changed once the object is created.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the passkey."""
