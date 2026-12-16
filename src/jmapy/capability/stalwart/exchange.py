# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData


class EwsVersion(StrEnum):
    EXCHANGE2010_SP2 = "exchange2010Sp2"
    """Exchange 2010 SP2."""
    EXCHANGE2013 = "exchange2013"
    """Exchange 2013."""
    EXCHANGE2013_SP1 = "exchange2013Sp1"
    """Exchange 2013 SP1."""
    EXCHANGE2016 = "exchange2016"
    """Exchange 2016."""


class Exchange(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Exchange` object.

    Configures the Exchange protocols: Exchange Web Services (EWS), Exchange ActiveSync
    (EAS), MAPI over HTTP and Exchange Autodiscover.
    """

    __data_type_name__: ClassVar[str] = "x:Exchange"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    enable: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the Exchange protocol endpoints and Exchange Autodiscover are served."""
    ews_version: Reference[Self, EwsVersion | str] = Reference(
        EwsVersion | str, default=EwsVersion.EXCHANGE2016
    )
    """
    Exchange Web Services version advertised to clients in the server version
    information.
    """
    max_request_size: Reference[Self, int] = Reference(int, default=52428800)
    """
    Maximum size of an Exchange request that the server will accept.

    In bytes.
    """
    max_object_size: Reference[Self, int] = Reference(int, default=262144)
    """
    Maximum size of the Exchange-only properties stored for a single object, such as
    extended properties set by Outlook.

    In bytes.
    """
    max_devices: Reference[Self, int] = Reference(int, default=16)
    """Maximum number of Exchange ActiveSync devices an account may register."""
    max_heartbeat: Reference[Self, int] = Reference(int, default=3540000)
    """
    Longest time a client may wait for changes in a single request: the Exchange
    ActiveSync Ping and Sync heartbeat, the EWS streaming subscription connection and
    the MAPI over HTTP NotificationWait (which never waits longer than 5 minutes).

    In milliseconds.
    """
