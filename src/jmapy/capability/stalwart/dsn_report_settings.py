# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class DsnReportSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures Delivery Status Notification (DSN) report generation."""

    __data_type_name__: ClassVar[str] = "x:DsnReportSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    from_name: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Name that will be used in the From header of Delivery Status Notifications (DSN)
    reports.
    """
    from_address: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Email address that will be used in the From header of Delivery Status Notifications
    (DSN) reports.
    """
    dkim_sign_domain: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Which domain's DKIM signatures to use when signing the Delivery Status
    Notifications.
    """
