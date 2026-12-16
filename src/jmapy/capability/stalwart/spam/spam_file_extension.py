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
    QueryableData,
    Reference,
    SettableData,
)


class SpamFileExtension(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a file extension classification rule for spam filtering."""

    __data_type_name__: ClassVar[str] = "x:SpamFileExtension"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    extension: Reference[Self, str] = Reference(str)
    """
    The file name extension.

    It can't be changed once the object is created.
    """
    is_bad: Reference[Self, bool] = Reference(bool, default=...)
    """Whether this file extension is considered bad."""
    is_archive: Reference[Self, bool] = Reference(bool, default=...)
    """Whether this file extension is considered an archive."""
    is_nz: Reference[Self, bool] = Reference(bool, default=...)
    """Whether this file extension is considered a NZ file."""
    content_types: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """The MIME types associated with this file extension."""
