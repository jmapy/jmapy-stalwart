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
    QueryableData,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import TlsReport


class TlsInternalReport(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Stores an outbound TLS aggregate report pending delivery."""

    __data_type_name__: ClassVar[str] = "x:TlsInternalReport"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    domain: Reference[Self, str] = Reference(str)
    """Domain this report is associated with."""
    mail_rua: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Reporting email addresses from the TLS policy."""
    http_rua: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Reporting URIs from the TLS policy."""
    policy_identifiers: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Identifiers for the TLS policies that generated this report."""
    report: Reference[Self, TlsReport] = Reference(TlsReport, default=...)
    """TLS report content."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report was created."""
    deliver_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report is scheduled to be delivered."""
