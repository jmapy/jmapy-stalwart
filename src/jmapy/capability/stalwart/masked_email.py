# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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


class MaskedEmail(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines a masked email address for privacy protection.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:MaskedEmail"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier for the account this masked email address belongs to.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the masked email address."""
    enabled: Reference[Self, bool] = Reference(bool, default=True)
    """Whether this masked email address is enabled."""
    expires_at: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """
    Expiration date of the email address.

    It can't be changed once the object is created.
    """
    for_domain: NullReference[Self, str] = NullReference(str, default=None)
    """
    The domain name of the site this address was created for, e.g.
    "https://example.com". This is intended to be added automatically by password
    managers.
    """
    url: NullReference[Self, str] = NullReference(str, default=None)
    """
    A URL pointing back to the integrator's use of this email address, e.g. a custom-uri
    to open "ACME Password Manager" at the appropriate entry.
    """
    created_by: NullReference[Self, str] = NullReference(str, default=None)
    """
    The name of the client that created this email address. This will be set by the
    server automatically based on the credentials used to authenticate the request, e.g.
    "ACME Password Manager".
    """
    email_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """
    This is only used on create and otherwise ignored; if supplied, the server-assigned
    email will start with the given prefix. The string MUST be <= 64 characters in
    length and MUST only contain characters a-z, 0-9 and _ (underscore).

    It can't be changed once the object is created.
    """
    email_domain: NullReference[Self, str] = NullReference(str, default=None)
    """
    This is only used on create and otherwise ignored; if supplied, the server-assigned
    email will end with the given domain.

    It can't be changed once the object is created.
    """
    email: Reference[Self, str] = Reference(str, init=False)
    """The masked email address."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """The date-time the email address was created."""
