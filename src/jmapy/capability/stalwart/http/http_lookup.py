# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import HttpAuth

type HttpLookupFormat = Annotated[
    Annotated[HttpLookupCsv, Tag("Csv")] | Annotated[HttpLookupFormatList, Tag("List")],
    BY_TYPE,
]


class HttpLookupCsv(DataType):
    """CSV."""

    data_type: Reference[Self, Literal["Csv"]] = Reference(
        Literal["Csv"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    index_key: Reference[Self, int] = Reference(int, default=0)
    """The position of the key field in the HTTP List."""
    index_value: NullReference[Self, int] = NullReference(int, default=None)
    """The position of the value field in the HTTP List."""
    separator: Reference[Self, str] = Reference(str, default=",")
    """The separator character used to parse the HTTP list."""
    skip_first: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to skip the first line of the list."""


class HttpLookupFormatList(DataType):
    """List."""

    data_type: Reference[Self, Literal["List"]] = Reference(
        Literal["List"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class HttpLookup(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an HTTP-based lookup list."""

    __data_type_name__: ClassVar[str] = "x:HttpLookup"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    namespace: Reference[Self, str] = Reference(str)
    """
    Unique identifier for this store when used in lookups.

    It can't be changed once the object is created.
    """
    url: Reference[Self, str] = Reference(str)
    """URL of the list."""
    format: Reference[Self, HttpLookupFormat] = Reference(HttpLookupFormat, default=...)
    """Format of the list."""
    is_gzipped: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to use gzip compression when downloading the list."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this HTTP list."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    retry: Reference[Self, int] = Reference(int, default=3600000)
    """
    How long to wait before retrying to download the list in case of failure.

    In milliseconds.
    """
    refresh_interval: Reference[Self, int] = Reference(int, default=43200000)
    """
    How often to refresh the list.

    In milliseconds.
    """
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Timeout for HTTP requests.

    In milliseconds.
    """
    max_size: Reference[Self, int] = Reference(int, default=104857600)
    """
    Maximum size of the downloaded list and of each of its lines. A download exceeding
    this size is rejected and the previously loaded list is kept; lines exceeding it are
    skipped.

    In bytes.
    """
    max_entries: Reference[Self, int] = Reference(int, default=100000)
    """
    Maximum number of entries allowed in the list. The list is truncated if it exceeds
    this limit.
    """
    max_entry_size: Reference[Self, int] = Reference(int, default=512)
    """
    Maximum length of an entry in the list.

    In bytes.
    """
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""
