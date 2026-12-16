# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData


class Sharing(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures sharing settings for calendars, address books, and files."""

    __data_type_name__: ClassVar[str] = "x:Sharing"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    max_shares: Reference[Self, int] = Reference(int, default=10)
    """
    Specifies the maximum number of sharees that can be added to a single shared item
    (calendar, address book or file).
    """
    allow_directory_queries: Reference[Self, bool] = Reference(bool, default=...)
    """Whether authenticated users can query the directory via WebDAV and JMAP."""
    list_mailing_lists: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether JMAP principal queries also return mailing lists, so users can find them in
    directory searches. Requires directory queries to be allowed.
    """
