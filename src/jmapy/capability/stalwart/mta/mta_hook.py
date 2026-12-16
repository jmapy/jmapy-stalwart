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
    QueryableData,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import Expression, HttpAuth
from jmapy.capability.stalwart.enums import MtaStage


class MtaHook(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an MTA hook endpoint for message processing."""

    __data_type_name__: ClassVar[str] = "x:MtaHook"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    url: Reference[Self, str] = Reference(str)
    """URL of the hook endpoint."""
    enable: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that determines whether to enable this hook."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether Stalwart should connect to a hook server that has an invalid TLS
    certificate.
    """
    stages: DictReference[Self, MtaStage | str, bool] = DictReference(
        MtaStage | str, bool, default=...
    )
    """Which SMTP stages to run this hook on."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""
    max_response_size: Reference[Self, int] = Reference(int, default=52428800)
    """
    Maximum size, in bytes, of a response that Stalwart will accept from this MTA Hook
    server.
    """
    timeout: Reference[Self, int] = Reference(int, default=30000)
    """
    Maximum amount of time that Stalwart will wait for a response from this hook server.

    In milliseconds.
    """
    temp_fail_on_error: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to respond with a temporary failure (typically a 4xx SMTP status code) when
    Stalwart encounters an error while communicating with this MTA Hook server.
    """
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
