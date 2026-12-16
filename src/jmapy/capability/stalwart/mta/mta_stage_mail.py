# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaStageMail(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures MAIL FROM stage processing and sender validation."""

    __data_type_name__: ClassVar[str] = "x:MtaStageMail"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    rewrite: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression to rewrite the sender address."""
    is_sender_allowed: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns true when the sender is allowed to send."""
    script: Reference[Self, Expression] = Reference(Expression, default=...)
    """Which Sieve script to run after the client sends a MAIL command."""
