# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class VCardVersion(StrEnum):
    V4 = "v4"
    """vCard 4.0."""
    V3 = "v3"
    """vCard 3.0."""


class AddressBook(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures address book and contact storage settings."""

    __data_type_name__: ClassVar[str] = "x:AddressBook"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    max_v_card_size: Reference[Self, int] = Reference(int, default=524288)
    """
    Specifies the maximum size of a vCard file that can be uploaded to the server.

    In bytes.
    """
    v_card_version: Reference[Self, VCardVersion | str] = Reference(
        VCardVersion | str, default=VCardVersion.V4
    )
    """
    vCard version used when serializing contact cards for clients that do not request a
    specific version.
    """
    max_media_size: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum total size of the media (photos, logos, sounds and keys) embedded in a
    single contact card.

    In bytes.
    """
    max_address_books_per_card: Reference[Self, int] = Reference(int, default=10)
    """Maximum number of address books a single contact card can belong to."""
    default_href_name: NullReference[Self, str] = NullReference(str, default="default")
    """Specifies the default href name for a contact when it is created."""
    default_display_name: NullReference[Self, str] = NullReference(
        str, default="Stalwart Address Book ({account})"
    )
    """
    Specifies the display name of the default address book created for a new account;
    {account} is replaced with the account name.
    """
    max_address_books: NullReference[Self, int] = NullReference(int, default=250)
    """The default maximum number of address books a user can create."""
    max_contacts: NullReference[Self, int] = NullReference(int, default=None)
    """The default maximum number of contact cards a user can create."""
