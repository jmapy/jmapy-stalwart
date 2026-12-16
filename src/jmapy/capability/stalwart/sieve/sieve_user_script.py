# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)


class SieveUserScript(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a global Sieve script available for user imports."""

    __data_type_name__: ClassVar[str] = "x:SieveUserScript"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Name of the script."""
    contents: Reference[Self, str] = Reference(str)
    """Content of the script."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the script."""
    is_active: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the script is active."""
