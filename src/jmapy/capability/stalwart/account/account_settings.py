# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.common import EncryptionAtRest
from jmapy.capability.stalwart.enums import Locale, TimeZone


class AccountSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures default account settings for locale and encryption."""

    __data_type_name__: ClassVar[str] = "x:AccountSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the account."""
    locale: Reference[Self, Locale | str] = Reference(
        Locale | str, default=Locale.EN_US
    )
    """Preferred locale for the account."""
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """Preferred time zone for the account."""
    encryption_at_rest: Reference[Self, EncryptionAtRest] = Reference(
        EncryptionAtRest, default=...
    )
    """Encryption-at-rest settings for the account."""
