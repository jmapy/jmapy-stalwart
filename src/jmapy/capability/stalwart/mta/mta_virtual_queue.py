# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)


class MtaVirtualQueue(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a virtual queue for organizing outbound message delivery."""

    __data_type_name__: ClassVar[str] = "x:MtaVirtualQueue"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """
    Unique identifier for the queue, max 8 characters.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """
    A short description of the queue, which can be used to identify it in the list of
    queues.
    """
    threads_per_node: Reference[Self, int] = Reference(int, default=25)
    """Maximum number of threads to use for delivery on each node in the cluster."""
