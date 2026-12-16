# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    QueryableData,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import PublicText, SecretText


class Certificate(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a TLS certificate and its associated private key."""

    __data_type_name__: ClassVar[str] = "x:Certificate"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    certificate: Reference[Self, PublicText] = Reference(PublicText, default=...)
    """TLS certificate in PEM format."""
    private_key: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """Private key in PEM format."""
    subject_alternative_names: DictReference[Self, str, bool] = DictReference(
        str, bool, init=False
    )
    """Subject Alternative Names (SAN) for the certificate."""
    not_valid_after: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Expiration date of the certificate."""
    not_valid_before: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Issuance date of the certificate."""
    issuer: Reference[Self, str] = Reference(str, init=False)
    """Certificate issuer."""
