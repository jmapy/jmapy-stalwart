# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.common import SecretKeyOptional


class Enterprise(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures enterprise licensing and branding settings."""

    __data_type_name__: ClassVar[str] = "x:Enterprise"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    license_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """
    Upgrade to the enterprise version of Stalwart by entering your license key here.
    Obtain your license at https://license.stalw.art/buy.
    """
    api_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """
    API key for license retrieval and automatic renewals. Obtain your API key at
    https://license.stalw.art.
    """
    logo: NullReference[Self, str] = NullReference(str, default=None)
    """
    URL or base64-encoded image used as the default logo in the Webadmin interface.

    Enterprise feature.
    """
