# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE


class ClusterTaskType(StrEnum):
    STORE_MAINTENANCE = "storeMaintenance"
    """Store Maintenance."""
    ACCOUNT_MAINTENANCE = "accountMaintenance"
    """Account Maintenance."""
    METRICS_CALCULATE = "metricsCalculate"
    """Calculate Metrics."""
    METRICS_PUSH = "metricsPush"
    """Push Metrics."""
    PUSH_NOTIFICATIONS = "pushNotifications"
    """Push Notifications."""
    SEARCH_INDEXING = "searchIndexing"
    """Search Indexing."""
    SPAM_CLASSIFIER_TRAINING = "spamClassifierTraining"
    """Spam Classifier Training."""
    OUTBOUND_MTA = "outboundMta"
    """Outbound Email MTA."""
    TASK_QUEUE_PROCESSING = "taskQueueProcessing"
    """Task Queue Processing."""
    TASK_SCHEDULER = "taskScheduler"
    """Task Scheduling."""


type ClusterTaskGroup = Annotated[
    Annotated[ClusterTaskGroupEnableAll, Tag("EnableAll")]
    | Annotated[ClusterTaskGroupDisableAll, Tag("DisableAll")]
    | Annotated[ClusterTaskGroupProperties, Tag("EnableSome")]
    | Annotated[ClusterTaskGroupProperties, Tag("DisableSome")],
    BY_TYPE,
]


type ClusterListenerGroup = Annotated[
    Annotated[ClusterListenerGroupEnableAll, Tag("EnableAll")]
    | Annotated[ClusterListenerGroupDisableAll, Tag("DisableAll")]
    | Annotated[ClusterListenerGroupProperties, Tag("EnableSome")]
    | Annotated[ClusterListenerGroupProperties, Tag("DisableSome")],
    BY_TYPE,
]


class ClusterTaskGroupEnableAll(DataType):
    """Enable all tasks."""

    data_type: Reference[Self, Literal["EnableAll"]] = Reference(
        Literal["EnableAll"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ClusterTaskGroupDisableAll(DataType):
    """Disable all tasks."""

    data_type: Reference[Self, Literal["DisableAll"]] = Reference(
        Literal["DisableAll"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ClusterTaskGroupProperties(DataType):
    """Enable some tasks or Disable some tasks."""

    data_type: Reference[Self, Literal["EnableSome", "DisableSome"]] = Reference(
        Literal["EnableSome", "DisableSome"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    task_types: DictReference[Self, ClusterTaskType | str, bool] = DictReference(
        ClusterTaskType | str, bool, default=...
    )
    """Tasks to enable or disable for this group."""


class ClusterListenerGroupEnableAll(DataType):
    """Enable all network listeners."""

    data_type: Reference[Self, Literal["EnableAll"]] = Reference(
        Literal["EnableAll"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ClusterListenerGroupDisableAll(DataType):
    """Disable all network listeners."""

    data_type: Reference[Self, Literal["DisableAll"]] = Reference(
        Literal["DisableAll"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ClusterListenerGroupProperties(DataType):
    """Enable some network listeners or Disable some network listeners."""

    data_type: Reference[Self, Literal["EnableSome", "DisableSome"]] = Reference(
        Literal["EnableSome", "DisableSome"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    listener_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """List of network listeners to enable or disable for this group."""


class ClusterRole(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a cluster node role with enabled tasks and listeners."""

    __data_type_name__: ClassVar[str] = "x:ClusterRole"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """
    Unique identifier for the role.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description of the role."""
    tasks: Reference[Self, ClusterTaskGroup] = Reference(ClusterTaskGroup, default=...)
    """Which tasks are enabled for this cluster role."""
    listeners: Reference[Self, ClusterListenerGroup] = Reference(
        ClusterListenerGroup, default=...
    )
    """Which network listeners are enabled for this cluster role."""
