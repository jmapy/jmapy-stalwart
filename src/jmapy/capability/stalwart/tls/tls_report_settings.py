# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class TlsReportSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures TLS aggregate report generation."""

    __data_type_name__: ClassVar[str] = "x:TlsReportSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    from_name: Reference[Self, Expression] = Reference(Expression, default=...)
    """Name that will be used in the From header of the TLS aggregate report email."""
    from_address: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Email address that will be used in the From header of the TLS aggregate report
    email.
    """
    subject: Reference[Self, Expression] = Reference(Expression, default=...)
    """Subject name that will be used in the TLS aggregate report email."""
    dkim_sign_domain: Reference[Self, Expression] = Reference(Expression, default=...)
    """Which domain's DKIM signatures to use when signing the TLS aggregate report."""
    org_name: Reference[Self, Expression] = Reference(Expression, default=...)
    """Name of the organization to be included in the report."""
    contact_info: Reference[Self, Expression] = Reference(Expression, default=...)
    """Contact information to be included in the report."""
    max_report_size: Reference[Self, Expression] = Reference(Expression, default=...)
    """Maximum size of the TLS aggregate report in bytes."""
    send_frequency: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Frequency at which the TLS aggregate reports will be sent. The options are hourly,
    daily, weekly, or disable to disable reporting.
    """
