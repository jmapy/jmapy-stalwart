# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaOutboundStrategy(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures outbound message delivery routing, scheduling, and TLS strategies."""

    __data_type_name__: ClassVar[str] = "x:MtaOutboundStrategy"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    route: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    An expression that returns the route name to use when delivering queued messages.
    """
    schedule: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    An expression that returns the scheduling strategy to use when queueing messages.
    """
    connection: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    An expression that returns the connection strategy to use when delivering messages
    to remote SMTP servers.
    """
    tls: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    An expression that returns the TLS strategy to use when delivering messages to
    remote SMTP servers.
    """
