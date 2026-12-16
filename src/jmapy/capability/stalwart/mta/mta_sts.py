# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, DictReference, GettableData, Reference, SettableData


class PolicyEnforcement(StrEnum):
    ENFORCE = "enforce"
    """Enforce."""
    TESTING = "testing"
    """Testing."""
    DISABLE = "disable"
    """Disabled."""


class MtaSts(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the MTA-STS policy for the server."""

    __data_type_name__: ClassVar[str] = "x:MtaSts"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    mode: Reference[Self, PolicyEnforcement | str] = Reference(
        PolicyEnforcement | str, default=PolicyEnforcement.TESTING
    )
    """Whether to enforce, test, or disable the MTA-STS policy."""
    max_age: Reference[Self, int] = Reference(int, default=604800000)
    """
    Maximum time to cache the MTA-STS policy.

    In milliseconds.
    """
    mx_hosts: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Override the allowed MX hosts for the MTA-STS policy domain. If empty, the MX hosts
    are determined from the system settings.
    """
