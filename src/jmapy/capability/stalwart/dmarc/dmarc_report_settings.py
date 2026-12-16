# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class DmarcReportSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures DMARC aggregate and failure report generation."""

    __data_type_name__: ClassVar[str] = "x:DmarcReportSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    failure_from_name: Reference[Self, Expression] = Reference(Expression, default=...)
    """Name that will be used in the From header of the DMARC report email."""
    failure_from_address: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Email address that will be used in the From header of the DMARC authentication
    failure report email.
    """
    failure_subject: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Subject name that will be used in the DMARC authentication failure report email.
    """
    failure_dkim_sign_domain: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Which domain's DKIM signatures to use when signing the DMARC authentication failure
    report.
    """
    failure_send_frequency: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Rate at which DMARC reports will be sent to a given email address. When this rate is
    exceeded, no further DMARC failure reports will be sent to that address.
    """
    aggregate_from_name: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Name that will be used in the From header of the DMARC aggregate report email."""
    aggregate_from_address: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Email address that will be used in the From header of the DMARC aggregate report
    email.
    """
    aggregate_subject: Reference[Self, Expression] = Reference(Expression, default=...)
    """Subject name that will be used in the DMARC aggregate report email."""
    aggregate_dkim_sign_domain: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Which domain's DKIM signatures to use when signing the DMARC aggregate report."""
    aggregate_org_name: Reference[Self, Expression] = Reference(Expression, default=...)
    """Name of the organization to be included in the report."""
    aggregate_contact_info: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Contact information to be included in the report."""
    aggregate_max_report_size: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Maximum size of the DMARC aggregate report in bytes."""
    aggregate_send_frequency: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Frequency at which the DMARC aggregate reports will be sent. The options are hourly,
    daily, weekly, or disable to disable reporting.
    """
