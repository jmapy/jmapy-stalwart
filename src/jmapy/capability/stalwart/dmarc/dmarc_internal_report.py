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

from jmapy.capability.stalwart.common import DmarcReport


class DmarcInternalReport(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Stores an outbound DMARC aggregate report pending delivery."""

    __data_type_name__: ClassVar[str] = "x:DmarcInternalReport"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    domain: Reference[Self, str] = Reference(str)
    """Domain this report is associated with."""
    rua: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Reporting email addresses from the DMARC policy."""
    policy_identifier: Reference[Self, int] = Reference(int, default=0)
    """Identifier for the DMARC policy that generated this report."""
    report: Reference[Self, DmarcReport] = Reference(DmarcReport, default=...)
    """DMARC report content."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report was created."""
    deliver_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report is scheduled to be delivered."""
