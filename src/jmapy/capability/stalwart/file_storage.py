# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class FileStorage(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures file storage limits."""

    __data_type_name__: ClassVar[str] = "x:FileStorage"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    max_size: Reference[Self, int] = Reference(int, default=26214400)
    """
    Specifies the maximum size of a file that can be uploaded to the server.

    In bytes.
    """
    max_files: NullReference[Self, int] = NullReference(int, default=None)
    """The default maximum number of files a user can create."""
    max_folders: NullReference[Self, int] = NullReference(int, default=None)
    """The default maximum number of file folders a user can create."""
