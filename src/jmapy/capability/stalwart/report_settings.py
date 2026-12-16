# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import Expression


class ReportSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures inbound report analysis and outbound report settings."""

    __data_type_name__: ClassVar[str] = "x:ReportSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    inbound_report_addresses: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    List of addresses (which may include wildcards) from which reports will be
    intercepted and analyzed.
    """
    inbound_report_forwarding: Reference[Self, bool] = Reference(bool, default=True)
    """Whether reports should be forwarded to their final recipient after analysis."""
    max_inbound_report_size: Reference[Self, int] = Reference(int, default=26214400)
    """
    Maximum size of inbound reports to be intercepted and analyzed, in bytes. Reports
    larger than this size will be ignored.
    """
    max_inbound_report_entries: Reference[Self, int] = Reference(int, default=100000)
    """
    Maximum number of entries in an inbound report: records, extensions and results in a
    DMARC report, or policies, failure details, policy strings and MX hosts in a TLS
    report. Reports with more entries are rejected.
    """
    outbound_report_domain: NullReference[Self, str] = NullReference(str, default=None)
    """
    Domain name used by default in the sender address and organization name of DSNs and
    outbound reports, available in expressions as `system('report_domain')`. If left
    empty, the default domain is used.
    """
    outbound_report_submitter: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Report submitter address or leave empty to use the default hostname."""
