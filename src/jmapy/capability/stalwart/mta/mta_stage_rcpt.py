# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaStageRcpt(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures RCPT TO stage processing and recipient validation."""

    __data_type_name__: ClassVar[str] = "x:MtaStageRcpt"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    allow_relaying: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether to allow relaying for non-local domains."""
    max_recipients: Reference[Self, Expression] = Reference(Expression, default=...)
    """Maximum number of recipients per message."""
    rewrite: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression to rewrite the recipient address."""
    script: Reference[Self, Expression] = Reference(Expression, default=...)
    """Which Sieve script to run after the client sends a RCPT command."""
    max_failures: Reference[Self, Expression] = Reference(Expression, default=...)
    """Maximum number of recipient errors before the session is disconnected."""
    wait_on_fail: Reference[Self, Expression] = Reference(Expression, default=...)
    """Amount of time to wait after a recipient error."""
