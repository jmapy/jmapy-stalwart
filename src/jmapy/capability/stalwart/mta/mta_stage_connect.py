# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaStageConnect(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures SMTP connection greeting and hostname settings."""

    __data_type_name__: ClassVar[str] = "x:MtaStageConnect"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    hostname: Reference[Self, Expression] = Reference(Expression, default=...)
    """The SMTP server hostname."""
    smtp_greeting: Reference[Self, Expression] = Reference(Expression, default=...)
    """The greeting message sent by the SMTP/LMTP server."""
    script: Reference[Self, Expression] = Reference(Expression, default=...)
    """Which Sieve script to run when a client connects."""
