# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from collections.abc import Iterable, Mapping
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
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
    """Value associated with the metric."""
    sum: Reference[Self, int] = Reference(int, default=0)
    """Sum associated with the metric."""
    metric: Reference[Self, MetricType | str] = Reference(MetricType | str, default=...)
    """Metric event type."""
    timestamp: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Timestamp of the metric entry."""


class Metric(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Stores a collected server metric data point."""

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

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, MetricVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy Metric objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
