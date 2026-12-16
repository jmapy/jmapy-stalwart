# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaExtensions(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures SMTP protocol extensions offered to clients."""

    __data_type_name__: ClassVar[str] = "x:MtaExtensions"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    pipelining: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Enables SMTP pipelining (RFC 2920), which enables multiple commands to be sent in a
    single request to speed up communication between the client and server.
    """
    chunking: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Enables chunking (RFC 1830), an extension that allows large messages to be
    transferred in chunks which may reduce the load on the network and server.
    """
    require_tls: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Enables require TLS (RFC 8689), an extension that allows clients to require TLS
    encryption for the SMTP session.
    """
    no_soliciting: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Specifies the text to include in the NOSOLICITING (RFC 3865) message, which
    indicates that the server does not accept unsolicited commercial email (UCE or
    spam).
    """
    dsn: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Enables delivery status notifications (RFC 3461), which allows the sender to request
    a delivery status notification (DSN) from the recipient's mail server.
    """
    expn: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Specifies whether to enable the EXPN command, which allows the sender to request the
    membership of a mailing list. It is recommended to disable this command to prevent
    spammers from harvesting email addresses.
    """
    vrfy: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Specifies whether to enable the VRFY command, which allows the sender to verify the
    existence of a mailbox. It is recommended to disable this command to prevent
    spammers from harvesting email addresses.
    """
    future_release: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Specifies the maximum time that a message can be held for delivery using the
    FUTURERELEASE (RFC 4865) extension.
    """
    deliver_by: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Specifies the maximum delivery time for a message using the DELIVERBY (RFC 2852)
    extension, which allows the sender to request a specific delivery time for a
    message.
    """
    mt_priority: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Specifies the priority assignment policy to advertise on the MT-PRIORITY (RFC 6710)
    extension, which allows the sender to specify a priority for a message. Available
    policies are mixer, stanag4406 and nsep, or false to disable this extension.
    """
