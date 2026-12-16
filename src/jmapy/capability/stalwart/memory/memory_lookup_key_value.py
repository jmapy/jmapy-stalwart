# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData


class MemoryLookupKeyValue(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an in-memory lookup key-value pair."""

    __data_type_name__: ClassVar[str] = "x:MemoryLookupKeyValue"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    namespace: Reference[Self, str] = Reference(str)
    """The namespace of the key."""
    key: Reference[Self, str] = Reference(str)
    """The key name."""
    value: Reference[Self, str] = Reference(str)
    """The key value."""
    is_glob_pattern: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the key is a glob pattern."""
