# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from collections.abc import Iterable
from typing import Annotated, Any, ClassVar, Literal, Self, override

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    GetResponse,
    GettableData,
    ListReference,
    QueryableData,
    Reference,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.enums import MetricType

type MetricVariant = Annotated[
    Annotated[MetricCount, Tag("Counter")]
    | Annotated[MetricCount, Tag("Gauge")]
    | Annotated[MetricSum, Tag("Histogram")],
    BY_TYPE,
]
"""Metric of any variant, by its `@type`."""


class MetricCount(DataType):
    """Counter metric or Gauge metric."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Counter", "Gauge"]] = Reference(
        Literal["Counter", "Gauge"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    count: Reference[Self, int] = Reference(int, default=0)
    """Count associated with the metric."""
    metric: Reference[Self, MetricType | str] = Reference(MetricType | str, default=...)
    """Metric event type."""
    node_id: Reference[Self, int] = Reference(int, default=0)
    """Id of the cluster node that recorded the data point."""
    timestamp: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Timestamp of the metric entry."""


class MetricSum(DataType):
    """Histogram metric."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Histogram"]] = Reference(
        Literal["Histogram"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    count: Reference[Self, int] = Reference(int, default=0)
    """
    Number of observations recorded since the previous data point from the same node.
    """
    sum: Reference[Self, int] = Reference(int, default=0)
    """
    Sum of the observations recorded since the previous data point from the same node.
    """
    metric: Reference[Self, MetricType | str] = Reference(MetricType | str, default=...)
    """Metric event type."""
    node_id: Reference[Self, int] = Reference(int, default=0)
    """Id of the cluster node that recorded the data point."""
    timestamp: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Timestamp of the metric entry."""


class Metric(GettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Stores a collected server metric data point.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:Metric"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Counter", "Gauge", "Histogram"]] = Reference(
        Literal["Counter", "Gauge", "Histogram"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    count: Reference[Self, int] = Reference(int, init=False)
    """Count associated with the metric."""
    metric: Reference[Self, MetricType | str] = Reference(MetricType | str, init=False)
    """Metric event type."""
    node_id: Reference[Self, int] = Reference(int, init=False)
    """Id of the cluster node that recorded the data point."""
    timestamp: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Timestamp of the metric entry."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[MetricVariant]]:
        """
        Fetch Metric objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[MetricVariant],
        )
