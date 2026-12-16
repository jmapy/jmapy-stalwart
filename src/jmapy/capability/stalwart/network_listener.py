# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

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


class NetworkListenerProtocol(StrEnum):
    SMTP = "smtp"
    """SMTP."""
    LMTP = "lmtp"
    """LMTP."""
    HTTP = "http"
    """HTTP."""
    IMAP = "imap"
    """IMAP4."""
    POP3 = "pop3"
    """POP3."""
    MANAGE_SIEVE = "manageSieve"
    """ManageSieve."""


class TlsCipherSuite(StrEnum):
    TLS13_AES_256_GCM_SHA384 = "tls13-aes-256-gcm-sha384"
    """TLS1.3 AES256 GCM SHA384."""
    TLS13_AES_128_GCM_SHA256 = "tls13-aes-128-gcm-sha256"
    """TLS1.3 AES128 GCM SHA256."""
    TLS13_CHACHA20_POLY1305_SHA256 = "tls13-chacha20-poly1305-sha256"
    """TLS1.3 CHACHA20 POLY1305 SHA256."""
    TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384 = "tls-ecdhe-ecdsa-with-aes-256-gcm-sha384"
    """ECDHE ECDSA AES256 GCM SHA384."""
    TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256 = "tls-ecdhe-ecdsa-with-aes-128-gcm-sha256"
    """ECDHE ECDSA AES128 GCM SHA256."""
    TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256 = (
        "tls-ecdhe-ecdsa-with-chacha20-poly1305-sha256"
    )
    """ECDHE ECDSA CHACHA20 POLY1305 SHA256."""
    TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384 = "tls-ecdhe-rsa-with-aes-256-gcm-sha384"
    """ECDHE RSA AES256 GCM SHA384."""
    TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256 = "tls-ecdhe-rsa-with-aes-128-gcm-sha256"
    """ECDHE RSA AES128 GCM SHA256."""
    TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305_SHA256 = (
        "tls-ecdhe-rsa-with-chacha20-poly1305-sha256"
    )
    """ECDHE RSA CHACHA20 POLY1305 SHA256."""


class TlsVersion(StrEnum):
    TLS12 = "tls12"
    """TLS version 1.2."""
    TLS13 = "tls13"
    """TLS version 1.3."""


class NetworkListener(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a network listener for accepting incoming connections."""

    __data_type_name__: ClassVar[str] = "x:NetworkListener"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """
    Unique identifier for the listener.

    It can't be changed once the object is created.
    """
    protocol: Reference[Self, NetworkListenerProtocol | str] = Reference(
        NetworkListenerProtocol | str, default=NetworkListenerProtocol.SMTP
    )
    """The protocol used by the listener."""
    bind: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """The addresses the listener will bind to."""
    max_connections: NullReference[Self, int] = NullReference(int, default=None)
    """
    The maximum number of concurrent connections this listener accepts, shared by all
    its bind addresses. If not set, the default from System Settings applies.
    """
    use_tls: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable TLS for this listener."""
    implicit_tls: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to use implicit TLS."""
    tls_disable_protocols: DictReference[Self, TlsVersion | str, bool] = DictReference(
        TlsVersion | str, bool, default=...
    )
    """Which TLS protocols to disable."""
    tls_disable_cipher_suites: DictReference[Self, TlsCipherSuite | str, bool] = (
        DictReference(TlsCipherSuite | str, bool, default=...)
    )
    """Which cipher suites to disable."""
    tls_timeout: NullReference[Self, int] = NullReference(int, default=60000)
    """
    TLS handshake timeout.

    In milliseconds.
    """
    tls_ignore_client_order: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to ignore the client's cipher order."""
    override_proxy_trusted_networks: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Enable proxy protocol for connections from these networks."""
    socket_backlog: NullReference[Self, int] = NullReference(int, default=1024)
    """
    The maximum number of incoming connections that can be pending in the backlog queue.
    """
    socket_ttl: NullReference[Self, int] = NullReference(int, default=None)
    """
    Time-to-live (TTL) value for the socket, which determines how many hops a packet can
    make before it is discarded.
    """
    socket_tos_v4: NullReference[Self, int] = NullReference(int, default=None)
    """
    The type of service (TOS) value for the socket, which determines the priority of the
    traffic sent through the socket.
    """
    socket_send_buffer_size: NullReference[Self, int] = NullReference(int, default=None)
    """The size of the buffer used for sending data."""
    socket_receive_buffer_size: NullReference[Self, int] = NullReference(
        int, default=None
    )
    """The size of the buffer used for receiving data."""
    socket_no_delay: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the Nagle algorithm should be disabled for the socket."""
    socket_reuse_address: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether the socket can be bound to an address that is already in use by another
    socket.
    """
    socket_reuse_port: Reference[Self, bool] = Reference(bool, default=True)
    """Whether multiple sockets can be bound to the same address and port."""
