# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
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

from jmapy.capability.stalwart.common import Expression
from jmapy.capability.stalwart.enums import MtaStage


class MilterVersion(StrEnum):
    V2 = "v2"
    """Version 2."""
    V6 = "v6"
    """Version 6."""


class MtaMilter(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a Milter filter endpoint for message processing."""

    __data_type_name__: ClassVar[str] = "x:MtaMilter"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    hostname: Reference[Self, str] = Reference(str)
    """Hostname or IP address of the server where the Milter filter is running."""
    port: Reference[Self, int] = Reference(int, default=11332)
    """Network port on the Milter filter host server."""
    enable: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that determines whether to enable this milter."""
    use_tls: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to use Transport Layer Security (TLS) for the connection between Stalwart
    and the Milter filter.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether Stalwart should connect to a Milter filter server that has an invalid TLS
    certificate.
    """
    stages: DictReference[Self, MtaStage | str, bool] = DictReference(
        MtaStage | str, bool, default=...
    )
    """Which SMTP stages to run the milter on."""
    max_response_size: Reference[Self, int] = Reference(int, default=52428800)
    """
    Maximum size, in bytes, of a response that Stalwart will accept from this Milter
    server.
    """
    protocol_version: Reference[Self, MilterVersion | str] = Reference(
        MilterVersion | str, default=MilterVersion.V6
    )
    """
    Version of the Milter protocol that Stalwart should use when communicating with the
    Milter server.
    """
    temp_fail_on_error: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to respond with a temporary failure (typically a 4xx SMTP status code) when
    Stalwart encounters an error while communicating with this Milter server.
    """
    flags_action: NullReference[Self, int] = NullReference(int, default=None)
    """
    Optional flags to set on the Milter connection. See the Milter protocol
    documentation for details on available flags.
    """
    flags_protocol: NullReference[Self, int] = NullReference(int, default=None)
    """
    Optional protocol flags to set on the Milter connection. See the Milter protocol
    documentation for details on available protocol flags.
    """
    timeout_connect: Reference[Self, int] = Reference(int, default=30000)
    """
    Maximum amount of time that Stalwart will wait to establish a connection with this
    Milter server.

    In milliseconds.
    """
    timeout_command: Reference[Self, int] = Reference(int, default=30000)
    """
    How long Stalwart will wait to send a command to the Milter server.

    In milliseconds.
    """
    timeout_data: Reference[Self, int] = Reference(int, default=60000)
    """
    Maximum amount of time Stalwart will wait for a response from the Milter server.

    In milliseconds.
    """
