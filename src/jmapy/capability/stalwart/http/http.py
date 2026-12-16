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
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import Expression, Rate


class Http(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Http` object.

    Configures HTTP server settings including rate limiting, CORS, and security headers.
    """

    __data_type_name__: ClassVar[str] = "x:Http"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    response_headers: DictReference[Self, str, str] = DictReference(
        str, str, default=...
    )
    """Additional headers to include in HTTP responses."""
    redirect_root: NullReference[Self, str] = NullReference(str, default="/account")
    """
    The URL to redirect users to when they access the root path of the HTTP server. If
    not set, the server will return a 404 Not Found response.
    """
    use_x_forwarded: Reference[Self, bool] = Reference(bool, default=...)
    """
    Specifies whether to use the Forwarded or X-Forwarded-For header to determine the
    client's IP address.
    """
    allowed_endpoints: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    An expression that determines whether access to an endpoint is allowed. The
    expression should an HTTP status code (200, 403, etc.).
    """
    enable_hsts: Reference[Self, bool] = Reference(bool, default=...)
    """
    Specifies whether to enable HTTP Strict Transport Security for the HTTP server.
    """
    rate_limit_anonymous: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """Specifies the request rate limit for unauthenticated users."""
    rate_limit_authenticated: NullReference[Self, Rate] = NullReference(
        Rate, default=None
    )
    """Specifies the request rate limit for authenticated users."""
    use_permissive_cors: Reference[Self, bool] = Reference(bool, default=...)
    """Specifies whether to allow all origins in the CORS policy for the HTTP server."""
