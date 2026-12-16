# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import Rate


class HttpForm(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the contact form submission endpoint."""

    __data_type_name__: ClassVar[str] = "x:HttpForm"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    deliver_to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of local e-mail addresses to deliver the contact form to."""
    enable: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to enable contact form submissions."""
    field_email: NullReference[Self, str] = NullReference(str, default=None)
    """
    The name of the field in the contact form that contains the e-mail address of the
    sender.
    """
    field_name: NullReference[Self, str] = NullReference(str, default=None)
    """
    The name of the field in the contact form that contains the name of the sender.
    """
    field_subject: NullReference[Self, str] = NullReference(str, default=None)
    """
    The name of the field in the contact form that contains the subject of the message.
    """
    field_honey_pot: NullReference[Self, str] = NullReference(str, default=None)
    """
    The name of the field in the contact form that is used as a honey pot to catch spam
    bots.
    """
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    Maximum number of contact form submissions that can be made in a timeframe by a
    given IP address.
    """
    max_size: Reference[Self, int] = Reference(int, default=102400)
    """Maximum size of the contact form submission in bytes."""
    validate_domain: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to validate the domain of the sender's email address."""
    default_from_address: Reference[Self, str] = Reference(
        str, default="postmaster@localhost"
    )
    """The default e-mail address to use when the sender does not provide one."""
    default_name: Reference[Self, str] = Reference(str, default="Anonymous")
    """The default name to use when the sender does not provide one."""
    default_subject: Reference[Self, str] = Reference(
        str, default="Contact form submission"
    )
    """The default subject to use when the sender does not provide one."""
