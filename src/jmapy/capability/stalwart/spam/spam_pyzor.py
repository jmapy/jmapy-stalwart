# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData


class SpamPyzor(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the Pyzor collaborative spam detection service."""

    __data_type_name__: ClassVar[str] = "x:SpamPyzor"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    host: Reference[Self, str] = Reference(str, default="public.pyzor.org")
    """The hostname of the Pyzor server."""
    port: Reference[Self, int] = Reference(int, default=24441)
    """The port to connect to the Pyzor server."""
    timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    The timeout for the Pyzor server. If the server does not respond within this time,
    the check is considered failed.

    In milliseconds.
    """
    enable: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to enable the Pyzor classifier. Pyzor is a collaborative, networked system
    to detect and report spam. Disabled by default.
    """
    block_count: Reference[Self, int] = Reference(int, default=5)
    """The number of times the hash appears in the Pyzor blocklist."""
    allow_count: Reference[Self, int] = Reference(int, default=10)
    """The number of times the hash appears in the Pyzor allowlist."""
    ratio: Reference[Self, float] = Reference(float, default=0.2)
    """
    The ratio of the number of times the hash appears in the Pyzor allowlist to the
    blocklist.
    """
