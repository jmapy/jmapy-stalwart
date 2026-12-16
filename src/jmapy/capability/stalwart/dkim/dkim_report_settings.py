# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class DkimReportSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures DKIM authentication failure report generation."""

    __data_type_name__: ClassVar[str] = "x:DkimReportSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    from_name: Reference[Self, Expression] = Reference(Expression, default=...)
    """Name that will be used in the From header of the DKIM report email."""
    from_address: Reference[Self, Expression] = Reference(Expression, default=...)
    """Email address that will be used in the From header of the DKIM report email."""
    subject: Reference[Self, Expression] = Reference(Expression, default=...)
    """Subject name that will be used in the DKIM report email."""
    dkim_sign_domain: Reference[Self, Expression] = Reference(Expression, default=...)
    """Which domain's DKIM signatures to use when signing the DKIM report."""
    send_frequency: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Rate at which DKIM reports will be sent to a given email address. When this rate is
    exceeded, no further DKIM failure reports will be sent to that address.
    """
