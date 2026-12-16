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

from jmapy.capability.stalwart.enums import OAuthScope


class OAuthClientKind(StrEnum):
    REGISTERED = "registered"
    """Registered by an administrator."""
    DYNAMIC = "dynamic"
    """Registered dynamically (unverified)."""
    METADATA_DOCUMENT = "metadataDocument"
    """Client ID Metadata Document (unverified)."""
    FIRST_PARTY = "firstParty"
    """Web application of this server."""


class OAuthGrant(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Authorization granted by an account to an OAuth application.

    Deleting it signs the application out.
    """

    __data_type_name__: ClassVar[str] = "x:OAuthGrant"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier for the account that granted the authorization.

    It can't be changed once the object is created.
    """
    client_name: NullReference[Self, str] = NullReference(str, init=False)
    """Name of the application, as provided by the client or its administrator."""
    client_id: Reference[Self, str] = Reference(str, init=False)
    """Identifier of the OAuth client that received the authorization."""
    client_kind: Reference[Self, OAuthClientKind | str] = Reference(
        OAuthClientKind | str, init=False
    )
    """
    How the application was registered. Dynamically registered applications and Client
    ID Metadata Documents are not verified by an administrator.
    """
    scopes: DictReference[Self, OAuthScope | str, bool] = DictReference(
        OAuthScope | str, bool, init=False
    )
    """
    Services the application was given access to. First-party applications have full
    access to the account.
    """
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Date the authorization was granted."""
    last_used_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Date the application last renewed its access."""
    remote_ip: NullReference[Self, str] = NullReference(str, init=False)
    """IP address from which the authorization was granted."""
    client_hash: Reference[Self, str] = Reference(str, init=False)
    """
    BLAKE3 hash of the client identifier, used to find the authorizations of a client.
    """
    generation: Reference[Self, int] = Reference(int, init=False)
    """Refresh token generation, used to detect reuse of superseded refresh tokens."""
    pending: Reference[Self, bool] = Reference(bool, init=False)
    """Whether the latest refresh token has not yet been used by the application."""
