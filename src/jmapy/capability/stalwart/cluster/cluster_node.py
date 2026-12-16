# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData


class ClusterNodeStatus(StrEnum):
    ACTIVE = "active"
    """Active."""
    STALE = "stale"
    """Stale."""
    INACTIVE = "inactive"
    """Inactive."""


class ClusterNode(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Represents a node in the cluster."""

    __data_type_name__: ClassVar[str] = "x:ClusterNode"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    hostname: Reference[Self, str] = Reference(str)
    """Hostname of the node."""
    node_id: Reference[Self, int] = Reference(int, default=1)
    """Unique identifier for the node in the cluster."""
    last_renewal: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp of the last lease renewal from this node, used to determine if the node is
    still active in the cluster.
    """
    status: Reference[Self, ClusterNodeStatus | str] = Reference(
        ClusterNodeStatus | str, default=...
    )
    """Current status of the node in the cluster."""
