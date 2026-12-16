# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.enums import CompressionAlgo


class FileStorage(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures file storage limits, compression and encryption."""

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
    compression_algorithm: Reference[Self, CompressionAlgo | str] = Reference(
        CompressionAlgo | str, default=CompressionAlgo.LZ4
    )
    """Algorithm to use to compress file data."""
    blob_encryption_key: NullReference[Self, ID] = NullReference(ID, default=None)
    """Key used to encrypt new file blobs; when empty, they are stored unencrypted."""
