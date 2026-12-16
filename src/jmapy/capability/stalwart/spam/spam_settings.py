# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class SpamSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures global spam filter thresholds, greylisting, and trust settings."""

    __data_type_name__: ClassVar[str] = "x:SpamSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    score_spam: Reference[Self, float] = Reference(float, default=5.0)
    """Mark as Spam messages with a score at or above this threshold."""
    score_discard: Reference[Self, float] = Reference(float, default=0.0)
    """
    Discard messages with a score at or above this threshold. Set to 0 or below to
    disable; rejection takes precedence.
    """
    score_reject: Reference[Self, float] = Reference(float, default=0.0)
    """
    Reject messages with a score at or above this threshold. Set to 0 or below to
    disable.
    """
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
    How long a sender and recipient pair is remembered after its first delivery attempt
    was deferred. Retries for the same pair within this period are accepted; once it
    expires, the pair is greylisted again. Only applies to unauthenticated sessions.
    Disabled when unset.

    In milliseconds.
    """
    spam_filter_rules_url: NullReference[Self, str] = NullReference(
        str,
        default="https://github.com/stalwartlabs/spam-filter/releases/latest/download/spam-filter-rules.json.gz",
    )
    """URL to download spam filter rules from."""
    max_body_text: Reference[Self, int] = Reference(int, default=262144)
    """
    Maximum amount of text analysed from each body text part, the rest is ignored.

    In bytes.
    """
    max_attachment_text: Reference[Self, int] = Reference(int, default=65536)
    """
    Maximum amount of text analysed from each non-body text part, such as text
    attachments.

    In bytes.
    """
    max_message_text: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum amount of text analysed per message across all parts.

    In bytes.
    """
    max_redirect_urls: Reference[Self, int] = Reference(int, default=10)
    """
    Maximum number of URL redirector requests sent per message; cached results do not
    count towards this limit.
    """
    redirect_timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Time after which a URL redirector request is considered failed.

    In milliseconds.
    """
    redirect_cache_ttl: Reference[Self, int] = Reference(int, default=86400000)
    """
    Time to cache the destination of a resolved URL redirect.

    In milliseconds.
    """
