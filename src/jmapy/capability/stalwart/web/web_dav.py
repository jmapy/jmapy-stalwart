# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData


class WebDav(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures WebDAV protocol settings including property limits and locking."""

    __data_type_name__: ClassVar[str] = "x:WebDav"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    max_request_size: Reference[Self, int] = Reference(int, default=26214400)
    """
    Determines the maximum XML size of a WebDAV request that the server will accept.

    In bytes.
    """
    max_results: Reference[Self, int] = Reference(int, default=2000)
    """Specifies the maximum number of results that a WebDAV query can return."""
    enable_assisted_discovery: Reference[Self, bool] = Reference(bool, default=True)
    """
    Enables assisted discovery of shared calendars and address books for clients that do
    not support multiple home sets. When enabled, a PROPFIND on the user's own calendar
    or address book home also lists the collections shared with the user by other
    accounts, and the home set properties contain only the user's own home. When
    disabled, the home set properties list the home of every account that shares
    collections with the user.
    """
    max_live_property_size: Reference[Self, int] = Reference(int, default=250)
    """
    Specifies the maximum size of a WebDAV live property value that the server will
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
