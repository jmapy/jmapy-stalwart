# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaInboundSession(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures inbound SMTP session timeouts and transfer limits."""

    __data_type_name__: ClassVar[str] = "x:MtaInboundSession"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    idle_timeout: Reference[Self, Expression] = Reference(Expression, default=...)
    """How long to wait for a client to send a command before timing out."""
    transfer_limit: Reference[Self, Expression] = Reference(Expression, default=...)
    """The maximum number of bytes that can be transferred per session."""
    max_duration: Reference[Self, Expression] = Reference(Expression, default=...)
    """The maximum duration of a session."""
