# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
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

from jmapy.capability.stalwart.common import EmailAlias


class MailingList(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a mailing list that distributes messages to a group of recipients."""

    __data_type_name__: ClassVar[str] = "x:MailingList"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Name of the mailing list, typically an email address local part."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier for the domain this mailing list belongs to. This is used to determine
    the email address of the mailing list, which is formed as name@domain.
    """
    recipients: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of email addresses that are members of the mailing list."""
    aliases: DictReference[Self, str, EmailAlias] = DictReference(
        str, EmailAlias, default=...
    )
    """List of email aliases for the mailing list."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the mailing list."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this mailing list belongs to.

    Enterprise feature.
    """
    email_address: Reference[Self, str] = Reference(str, init=False)
    """The email address of the mailing list, formed as name@domain."""

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
