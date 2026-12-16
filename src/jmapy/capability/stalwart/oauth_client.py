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
from jmapy.orm.filtering import FilterCondition


class OAuthClient(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a registered OAuth client application."""

    __data_type_name__: ClassVar[str] = "x:OAuthClient"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    client_id: Reference[Self, str] = Reference(str)
    """Unique identifier of the OAuth client."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """Identifier for the tenant this OAuth client belongs to."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the OAuth client."""
    contacts: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Contact email addresses for the OAuth client."""
    secret: NullReference[Self, str] = NullReference(str, default=None)
    """Secret value of the OAuth client."""
    redirect_uris: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """List of redirect URIs for the OAuth client."""
    logo: NullReference[Self, str] = NullReference(str, default=None)
    """URL or base64-encoded image representing the OAuth client."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """Expiration date of the OAuth client."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the OAuth client."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
