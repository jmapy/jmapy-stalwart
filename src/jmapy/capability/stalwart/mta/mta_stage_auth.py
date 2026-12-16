# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaStageAuth(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures SMTP authentication requirements and error handling."""

    __data_type_name__: ClassVar[str] = "x:MtaStageAuth"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    require: Reference[Self, Expression] = Reference(Expression, default=...)
    """Specifies whether authentication is necessary to send email messages."""
    must_match_sender: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Specifies whether the authenticated user or any of their associated e-mail addresses
    must match the sender of the email message.
    """
    sasl_mechanisms: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    A list of SASL authentication mechanisms offered to clients, or an empty list to
    disable authentication. Stalwart supports PLAIN, LOGIN, OAUTHBEARER and XOAUTH2.
    OAUTHBEARER and XOAUTH2 are never offered on connections without TLS, whatever this
    expression returns.
    """
    max_failures: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Maximum number of authentication errors allowed before the session is disconnected.
    """
    wait_on_fail: Reference[Self, Expression] = Reference(Expression, default=...)
    """Time interval to wait after an authentication failure."""
