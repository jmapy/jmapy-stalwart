# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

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
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the application is enabled and should be served by the server."""
    url_prefix: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    The URL prefixes to serve the application on. For example, if set to "/admin", the
    application will be accessible at http://server/admin.
    """
    oauth_client_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    Client identifier used when the domain is served by an external identity provider
    that does not support OAuth Client ID Metadata Documents. It must match a client
    registered with that provider. When the provider supports them, the application's
    metadata document URL is used instead.
    """
    oauth_scopes: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Additional OAuth scopes the application requests when signing in, appended to the
    ones it requests by default. Used with an external identity provider that releases a
    claim, such as the one named in the OIDC directory's username claim, only with a
    scope of its own.
    """
    auto_update_interval: Reference[Self, int] = Reference(int, default=7776000000)
    """
    How long a downloaded application bundle is kept in the blob store. Once it expires,
    the bundle is downloaded again the next time the application is loaded.

    In milliseconds.
    """
    unpack_directory: NullReference[Self, str] = NullReference(str, default=None)
    """
    The local path to unpack the application bundle to. If left empty, the application
    will be unpacked to /tmp.
    """
