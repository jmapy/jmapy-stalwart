# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class MtaStageData(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures message processing rules for the SMTP DATA stage."""

    __data_type_name__: ClassVar[str] = "x:MtaStageData"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    enable_spam_filter: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether to enable the spam filter for incoming messages."""
    script: Reference[Self, Expression] = Reference(Expression, default=...)
    """Which Sieve script to run after the client sends a DATA command."""
    max_messages: Reference[Self, Expression] = Reference(Expression, default=...)
    """Maximum number of messages that can be submitted per SMTP session."""
    max_message_size: Reference[Self, Expression] = Reference(Expression, default=...)
    """Maximum size of a message in bytes."""
    max_received_headers: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Maximum limit on the number of Received headers, which helps to prevent message
    loops.
    """
    add_received_header: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Whether to add a Received header to the message."""
    add_received_spf_header: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Whether to add a Received-SPF header to the message."""
    add_auth_results_header: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Whether to add an Authentication-Results header to the message."""
    add_message_id_header: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Whether to add a Message-Id header to the message."""
    add_date_header: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether to add a Date header to the message."""
    add_return_path_header: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Whether to add a Return-Path header to relayed messages received over SMTP; messages
    delivered to a local mailbox always receive one with the envelope sender.
    """
    add_delivered_to_header: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to add a Delivered-To header to the message."""
    dkim_sign_domain: Reference[Self, Expression] = Reference(Expression, default=...)
    """Domain to use for DKIM signing."""
