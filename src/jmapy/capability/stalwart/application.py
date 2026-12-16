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
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)


class Application(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a web application served by the server."""

    __data_type_name__: ClassVar[str] = "x:Application"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    resource_url: Reference[Self, str] = Reference(str)
    """Override the URL to download application updates from."""
    description: Reference[Self, str] = Reference(str)
    """A short description of the web application."""
    enabled: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the application is enabled and should be served by the server."""
    url_prefix: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    The URL prefixes to serve the application on. For example, if set to "/admin", the
    application will be accessible at http://server/admin.
    """
    oauth_client_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    The OAuth client identifier that this application uses to start the authorization
    flow. Only required when the domain is served by an external identity provider, in
    which case it must match a client registered with that provider.
    """
    auto_update_frequency: Reference[Self, int] = Reference(int, default=7776000000)
    """
    Frequency to check for application updates.

    In milliseconds.
    """
    unpack_directory: NullReference[Self, str] = NullReference(str, default=None)
    """
    The local path to unpack the application bundle to. If left empty, the application
    will be unpacked to /tmp.
    """
