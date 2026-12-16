# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from jmapy.orm.filtering import FilterCondition

from jmapy.capability.stalwart.common import DmarcReport


class DmarcExternalReport(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Stores a DMARC aggregate report received from an external source."""

    __data_type_name__: ClassVar[str] = "x:DmarcExternalReport"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    from_: Reference[Self, str] = Reference(str)
    """Email address of the report sender."""
    subject: Reference[Self, str] = Reference(str)
    """Subject line of the report email."""
    report: Reference[Self, DmarcReport] = Reference(DmarcReport, default=...)
    """DMARC report content."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this report belongs to.

    Enterprise feature.
    """
    to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of recipient email addresses."""
    received_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report email was received."""
    expires_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report is scheduled to be deleted."""

    @classmethod
    def filter_domain(cls, value: str) -> FilterCondition:
        """Filter by domain name (`domain`)."""
        return FilterCondition("domain", value)

    @classmethod
    def filter_total_failed_sessions(cls, value: int) -> FilterCondition:
        """Filter by failed sessions (`totalFailedSessions`)."""
        return FilterCondition("totalFailedSessions", value)

    @classmethod
    def filter_total_successful_sessions(cls, value: int) -> FilterCondition:
        """Filter by successful sessions (`totalSuccessfulSessions`)."""
        return FilterCondition("totalSuccessfulSessions", value)
