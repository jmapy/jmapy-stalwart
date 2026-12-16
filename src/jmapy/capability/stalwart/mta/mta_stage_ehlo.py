# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaStageEhlo(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures EHLO command requirements and validation."""

    __data_type_name__: ClassVar[str] = "x:MtaStageEhlo"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    require: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Whether the remote client must send an EHLO command before starting an SMTP
    transaction.
    """
    reject_non_fqdn: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Whether to reject EHLO commands that do not include a fully-qualified domain name as
    a parameter.
    """
    script: Reference[Self, Expression] = Reference(Expression, default=...)
    """Which Sieve script to run after the client sends an EHLO command."""
