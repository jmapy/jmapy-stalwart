# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    NullReference,
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import HttpAuth
from jmapy.capability.stalwart.enums import EventPolicy, EventType, TracingLevel


class LogRotateFrequency(StrEnum):
    DAILY = "daily"
    """Daily."""
    HOURLY = "hourly"
    """Hourly."""
    MINUTELY = "minutely"
    """Minutely."""
    NEVER = "never"
    """Never."""


type TracerVariant = Annotated[
    Annotated[TracerLog, Tag("Log")]
    | Annotated[TracerStdout, Tag("Stdout")]
    | Annotated[TracerCommon, Tag("Journal")]
    | Annotated[TracerOtelHttp, Tag("OtelHttp")]
    | Annotated[TracerOtelGrpc, Tag("OtelGrpc")],
    BY_TYPE,
]
"""Tracer of any variant, by its `@type`."""


class TracerLog(DataType):
    """Log file."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Log"]] = Reference(
        Literal["Log"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: Reference[Self, str] = Reference(str)
    """Directory in which log files are written."""
    prefix: Reference[Self, str] = Reference(str, default="stalwart.log")
    """
    The prefix for the log file names. When rotation is enabled, the date is appended to
    it.
    """
    rotate: Reference[Self, LogRotateFrequency | str] = Reference(
        LogRotateFrequency | str, default=LogRotateFrequency.DAILY
    )
    """The frequency to rotate the log file."""
    ansi: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to use ANSI colors in logs."""
    multiline: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to write log entries as a single line or multiline."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the tracer."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, default=TracingLevel.INFO
    )
    """The logging level for this tracer."""
    lossy: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to drop log entries if there is backlog."""
    events_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, default=EventPolicy.EXCLUDE
    )
    """How to interpret the events list."""
    events: DictReference[Self, EventType | str, bool] = DictReference(
        EventType | str, bool, default=...
    )
    """List of events to include or exclude based on filter mode."""


class TracerStdout(DataType):
    """Console."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Stdout"]] = Reference(
        Literal["Stdout"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    buffered: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to buffer log entries before writing to console."""
    ansi: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to use ANSI colors in logs."""
    multiline: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to write log entries as a single line or multiline."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the tracer."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, default=TracingLevel.INFO
    )
    """The logging level for this tracer."""
    lossy: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to drop log entries if there is backlog."""
    events_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, default=EventPolicy.EXCLUDE
    )
    """How to interpret the events list."""
    events: DictReference[Self, EventType | str, bool] = DictReference(
        EventType | str, bool, default=...
    )
    """List of events to include or exclude based on filter mode."""


class TracerCommon(DataType):
    """Systemd Journal."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Journal"]] = Reference(
        Literal["Journal"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the tracer."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, default=TracingLevel.INFO
    )
    """The logging level for this tracer."""
    lossy: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to drop log entries if there is backlog."""
    events_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, default=EventPolicy.EXCLUDE
    )
    """How to interpret the events list."""
    events: DictReference[Self, EventType | str, bool] = DictReference(
        EventType | str, bool, default=...
    )
    """List of events to include or exclude based on filter mode."""


class TracerOtelHttp(DataType):
    """Open Telemetry (HTTP)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["OtelHttp"]] = Reference(
        Literal["OtelHttp"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: Reference[Self, str] = Reference(str)
    """Base URL of the OpenTelemetry collector; /v1/traces and /v1/logs are appended."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to allow invalid TLS certificates when connecting to the OpenTelemetry
    collector.
    """
    enable_log_exporter: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to export logs to OpenTelemetry."""
    enable_span_exporter: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to export spans to OpenTelemetry."""
    throttle: Reference[Self, int] = Reference(int, default=1000)
    """
    Maximum amount of time that events are held before they are sent to the
    OpenTelemetry endpoint.

    In milliseconds.
    """
    timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum amount of time that Stalwart will wait for a response from the OpenTelemetry
    endpoint.

    In milliseconds.
    """
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the tracer."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, default=TracingLevel.INFO
    )
    """The logging level for this tracer."""
    lossy: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to drop log entries if there is backlog."""
    events_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, default=EventPolicy.EXCLUDE
    )
    """How to interpret the events list."""
    events: DictReference[Self, EventType | str, bool] = DictReference(
        EventType | str, bool, default=...
    )
    """List of events to include or exclude based on filter mode."""


class TracerOtelGrpc(DataType):
    """Open Telemetry (gRPC)."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["OtelGrpc"]] = Reference(
        Literal["OtelGrpc"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """
    URL of the OpenTelemetry collector; when unset, the collector on localhost port 4317
    is used.
    """
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to allow invalid TLS certificates when connecting to the OpenTelemetry
    collector.
    """
    enable_log_exporter: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to export logs to OpenTelemetry."""
    enable_span_exporter: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to export spans to OpenTelemetry."""
    throttle: Reference[Self, int] = Reference(int, default=1000)
    """
    Maximum amount of time that events are held before they are sent to the
    OpenTelemetry endpoint.

    In milliseconds.
    """
    timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum amount of time that Stalwart will wait for a response from the OpenTelemetry
    endpoint.

    In milliseconds.
    """
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Enable or disable the tracer."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, default=TracingLevel.INFO
    )
    """The logging level for this tracer."""
    lossy: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to drop log entries if there is backlog."""
    events_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, default=EventPolicy.EXCLUDE
    )
    """How to interpret the events list."""
    events: DictReference[Self, EventType | str, bool] = DictReference(
        EventType | str, bool, default=...
    )
    """List of events to include or exclude based on filter mode."""


class Tracer(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a logging and tracing output method."""

    __data_type_name__: ClassVar[str] = "x:Tracer"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["Log", "Stdout", "Journal", "OtelHttp", "OtelGrpc"]
    ] = Reference(
        Literal["Log", "Stdout", "Journal", "OtelHttp", "OtelGrpc"],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    enable: Reference[Self, bool] = Reference(bool, init=False)
    """Enable or disable the tracer."""
    level: Reference[Self, TracingLevel | str] = Reference(
        TracingLevel | str, init=False
    )
    """The logging level for this tracer."""
    lossy: Reference[Self, bool] = Reference(bool, init=False)
    """Whether to drop log entries if there is backlog."""
    events_policy: Reference[Self, EventPolicy | str] = Reference(
        EventPolicy | str, init=False
    )
    """How to interpret the events list."""
    events: DictReference[Self, EventType | str, bool] = DictReference(
        EventType | str, bool, init=False
    )
    """List of events to include or exclude based on filter mode."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[TracerVariant]]:
        """
        Fetch Tracer objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[TracerVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, TracerVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy Tracer objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
