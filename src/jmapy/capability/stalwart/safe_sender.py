# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData


class SafeSender(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """A trusted sender whose mail is not moved to the Junk folder."""

    __data_type_name__: ClassVar[str] = "x:SafeSender"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    address: Reference[Self, str] = Reference(str)
    """
    Email address, or a domain written as @example.org, which also covers its
    subdomains.

    It can't be changed once the object is created.
    """
