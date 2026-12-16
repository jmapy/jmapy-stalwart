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

from jmapy.capability.stalwart.common import CredentialPermissions


class AppPassword(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """App password credential for programmatic access."""

    __data_type_name__: ClassVar[str] = "x:AppPassword"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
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
