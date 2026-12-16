# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class WebDav(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures WebDAV protocol settings including property limits and locking."""

    __data_type_name__: ClassVar[str] = "x:WebDav"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    request_max_size: Reference[Self, int] = Reference(int, default=26214400)
    """
    Determines the maximum XML size of a WebDAV request that the server will accept.

    In bytes.
    """
    max_results: Reference[Self, int] = Reference(int, default=2000)
    """Specifies the maximum number of results that a WebDAV query can return."""
    enable_assisted_discovery: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enables assisted discovery of WebDAV shared collections by modifying PROPFIND
    requests to the root collection. Requests with depth 1 are automatically changed to
    depth 2, which may cause compatibility issues with some clients that expect the
    original behavior.
    """
    live_property_max_size: Reference[Self, int] = Reference(int, default=250)
    """
    Specifies the maximum size of a WebDAV live property value that the server will
    accept.

    In bytes.
    """
    dead_property_max_size: NullReference[Self, int] = NullReference(int, default=1024)
    """
    Specifies the maximum size of a WebDAV dead property value that the server will
    accept.

    In bytes.
    """
    max_lock_timeout: Reference[Self, int] = Reference(int, default=3600000)
    """
    Specifies the maximum duration for which a lock can be held on a resource.

    In milliseconds.
    """
    max_locks: Reference[Self, int] = Reference(int, default=10)
    """Specifies the maximum number of locks that a user can create on a resource."""
