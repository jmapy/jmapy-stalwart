# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE

type TaskRetryStrategy = Annotated[
    Annotated[TaskRetryStrategyBackoff, Tag("ExponentialBackoff")]
    | Annotated[TaskRetryStrategyFixed, Tag("FixedDelay")],
    BY_TYPE,
]


class TaskRetryStrategyBackoff(DataType):
    """Exponential backoff."""

    data_type: Reference[Self, Literal["ExponentialBackoff"]] = Reference(
        Literal["ExponentialBackoff"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    factor: Reference[Self, float] = Reference(float, default=2.0)
    """Backoff factor for calculating retry delays."""
    initial_delay: Reference[Self, int] = Reference(int, default=60000)
    """
    Initial delay before retrying a failed task.

    In milliseconds.
    """
    max_delay: Reference[Self, int] = Reference(int, default=21600000)
    """
    Maximum delay between retry attempts.

    In milliseconds.
    """
    jitter: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to apply jitter to the retry delay to avoid thundering herd problem."""


class TaskRetryStrategyFixed(DataType):
    """Fixed delay."""

    data_type: Reference[Self, Literal["FixedDelay"]] = Reference(
        Literal["FixedDelay"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    delay: Reference[Self, int] = Reference(int, default=300000)
    """
    Fixed delay before retrying a failed task.

    In milliseconds.
    """


class TaskManager(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures how background tasks are retried after transient failures."""

    __data_type_name__: ClassVar[str] = "x:TaskManager"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    alert_after: Reference[Self, int] = Reference(int, default=5)
    """
    Number of failed attempts after which a task is reported as stalled; stalled tasks
    keep retrying with the configured strategy.
    """
    strategy: Reference[Self, TaskRetryStrategy] = Reference(
        TaskRetryStrategy, default=...
    )
    """
    Strategy used to compute the delay before a task that failed with a transient error
    is retried.
    """
