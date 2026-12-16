# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class SpamSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures global spam filter thresholds, greylisting, and trust settings."""

    __data_type_name__: ClassVar[str] = "x:SpamSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    score_spam: Reference[Self, float] = Reference(float, default=5.0)
    """Mark as Spam messages with a score above this threshold."""
    score_discard: Reference[Self, float] = Reference(float, default=0.0)
    """Discard messages with a score above this threshold."""
    score_reject: Reference[Self, float] = Reference(float, default=0.0)
    """Reject messages with a score above this threshold."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable the spam filter."""
    trust_contacts: Reference[Self, bool] = Reference(bool, default=True)
    """
    Never classify messages as spam if they are sent from addresses present in the
    user's address book.
    """
    trust_replies: Reference[Self, bool] = Reference(bool, default=True)
    """
    Never classify messages as spam if they are replies to messages sent by the
    recipient.
    """
    greylist_for: NullReference[Self, int] = NullReference(int, default=None)
    """
    Time to keep an IP address in the grey list. The grey list is used to delay messages
    from unknown senders.

    In milliseconds.
    """
    spam_filter_rules_url: NullReference[Self, str] = NullReference(
        str,
        default="https://github.com/stalwartlabs/spam-filter/releases/latest/download/spam-filter-rules.json.gz",
    )
    """URL to download spam filter rules from."""
