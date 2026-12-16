# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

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


class MtaConnectionIpHost(DataType):
    source_ip: Reference[Self, str] = Reference(str)
    """
    Local IPv4 and IPv6 address to use when delivering emails to remote SMTP servers.
    """
    ehlo_hostname: NullReference[Self, str] = NullReference(str, default=None)
    """
    Overrides the EHLO hostname that will be used when connecting from this IP address.
    """


class MtaConnectionStrategy(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a connection strategy for outbound message delivery."""

    __data_type_name__: ClassVar[str] = "x:MtaConnectionStrategy"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """
    Short identifier for the strategy.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Short description of the connection strategy."""
    ehlo_hostname: NullReference[Self, str] = NullReference(str, default=None)
    """
    Overrides the EHLO hostname that will be used when connecting using this strategy.
    """
    connect_timeout: Reference[Self, int] = Reference(int, default=300000)
    """
    Maximum time to wait for the connection to be established.

    In milliseconds.
    """
    greeting_timeout: Reference[Self, int] = Reference(int, default=300000)
    """
    Maximum time to wait for the SMTP greeting message.

    In milliseconds.
    """
    ehlo_timeout: Reference[Self, int] = Reference(int, default=300000)
    """
    Maximum time to wait for the EHLO command response.

    In milliseconds.
    """
    mail_from_timeout: Reference[Self, int] = Reference(int, default=300000)
    """
    Maximum time to wait for the MAIL-FROM command response.

    In milliseconds.
    """
    rcpt_to_timeout: Reference[Self, int] = Reference(int, default=300000)
    """
    Maximum time to wait for the RCPT-TO command response.

    In milliseconds.
    """
    data_timeout: Reference[Self, int] = Reference(int, default=600000)
    """
    Maximum time to wait for the DATA command response.

    In milliseconds.
    """
    source_ips: DictReference[Self, str, MtaConnectionIpHost] = DictReference(
        str, MtaConnectionIpHost, default=...
    )
    """
    List of local IPv4 and IPv6 addresses to use when delivering emails to remote SMTP
    servers.
    """
