# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import HttpAuth, SecretKeyOptional
from jmapy.capability.stalwart.enums import EventPolicy, MetricType

type MetricsOtel = Annotated[
    Annotated[MetricsOtelDisabled, Tag("Disabled")]
    | Annotated[MetricsOtelHttp, Tag("Http")]
    | Annotated[MetricsOtelGrpc, Tag("Grpc")],
    BY_TYPE,
]


type MetricsPrometheus = Annotated[
    Annotated[MetricsPrometheusDisabled, Tag("Disabled")]
    | Annotated[MetricsPrometheusProperties, Tag("Enabled")],
    BY_TYPE,
]


class MetricsOtelDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MetricsOtelHttp(DataType):
    """HTTP."""

    data_type: Reference[Self, Literal["Http"]] = Reference(
        Literal["Http"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Base URL of the OpenTelemetry collector; /v1/metrics is appended."""
    interval: Reference[Self, int] = Reference(int, default=60000)
    """
    How often metrics are exported to the OpenTelemetry collector.

    In milliseconds.
    """
    timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum amount of time that Stalwart will wait for a response from the OpenTelemetry
    collector.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""


class MetricsOtelGrpc(DataType):
    """gRPC."""

    data_type: Reference[Self, Literal["Grpc"]] = Reference(
        Literal["Grpc"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """
    URL of the OpenTelemetry collector; when unset, the collector on localhost port 4317
    is used.
    """
    interval: Reference[Self, int] = Reference(int, default=60000)
    """
    How often metrics are exported to the OpenTelemetry collector.

    In milliseconds.
    """
    timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum amount of time that Stalwart will wait for a response from the OpenTelemetry
    collector.

    In milliseconds.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow invalid SSL certificates."""
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""


class MetricsPrometheusDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MetricsPrometheusProperties(DataType):
    """Enabled."""

    data_type: Reference[Self, Literal["Enabled"]] = Reference(
        Literal["Enabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    auth_username: NullReference[Self, str] = NullReference(str, default=None)
    """The Prometheus endpoint's username for Basic authentication."""
    auth_secret: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """The Prometheus endpoint's secret for Basic authentication."""


class Metrics(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures metrics collection and export via OpenTelemetry and Prometheus."""

    __data_type_name__: ClassVar[str] = "x:Metrics"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    metrics: DictReference[Self, MetricType | str, bool] = DictReference(
        MetricType | str, bool, default=...
    )
    """List of metrics to include or exclude based on filter mode."""
    metrics_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, default=EventPolicy.EXCLUDE
    )
    """How to interpret the metrics list."""
    service_name: Reference[Self, str] = Reference(str, default="stalwart")
    """
    Service name reported to OpenTelemetry collectors by the metrics exporter and the
    OpenTelemetry tracers.
    """
    service_namespace: NullReference[Self, str] = NullReference(str, default=None)
    """
    Optional service namespace reported to OpenTelemetry collectors by the metrics
    exporter and the OpenTelemetry tracers.
    """
    resource_attributes: DictReference[Self, str, str] = DictReference(
        str, str, default=...
    )
    """
    Additional resource attributes reported to OpenTelemetry collectors by the metrics
    exporter and the OpenTelemetry tracers.
    """
    open_telemetry: Reference[Self, MetricsOtel] = Reference(MetricsOtel, default=...)
    """OpenTelemetry metrics configuration."""
    prometheus: Reference[Self, MetricsPrometheus] = Reference(
        MetricsPrometheus, default=...
    )
    """Prometheus metrics endpoint configuration."""
