# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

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

from jmapy.capability.stalwart.common import Expression


class MtaQueueQuotaKey(StrEnum):
    SENDER = "sender"
    """Sender."""
    SENDER_DOMAIN = "senderDomain"
    """Sender Domain."""
    RCPT = "rcpt"
    """Recipient."""
    RCPT_DOMAIN = "rcptDomain"
    """Recipient Domain."""


class MtaQueueQuota(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a quota rule for message queues."""

    __data_type_name__: ClassVar[str] = "x:MtaQueueQuota"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """
    Short description for the quota.

    It can't be changed once the object is created.
    """
    key: DictReference[Self, MtaQueueQuotaKey | str, bool] = DictReference(
        MtaQueueQuotaKey | str, bool, default=...
    )
    """
    Optional list of context variables that determine where this quota should be
    applied.
    """
    messages: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of messages in the queue that this quota will allow."""
    size: NullReference[Self, int] = NullReference(int, default=None)
    """
    Maximum total size of messages in the queue that this quota will allow.

    In bytes.
    """
    match_: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Enable the imposition of concurrency and rate limits only when a specific condition
    is met.
    """
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this quota."""
