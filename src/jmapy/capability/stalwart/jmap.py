# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.common import SecretTextOptional


class Jmap(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures JMAP protocol limits for requests, uploads, and push notifications."""

    __data_type_name__: ClassVar[str] = "x:Jmap"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    event_source_throttle: Reference[Self, int] = Reference(int, default=1000)
    """
    Specifies the minimum time between two event source notifications.

    In milliseconds.
    """
    max_changes_results: Reference[Self, int] = Reference(int, default=5000)
    """
    Determines the maximum number of change objects that a Changes method can return.
    """
    max_concurrent_requests: NullReference[Self, int] = NullReference(int, default=4)
    """
    Maximum number of authenticated HTTP requests an account can have in progress at the
    same time, counted together across JMAP (including WebSocket and EventSource),
    WebDAV, CalDAV, CardDAV, Exchange, SCIM, OAuth and the management API. Accounts with
    the unlimitedRequests permission are exempt. The value is also advertised to JMAP
    clients in the session capabilities.
    """
    max_concurrent_uploads: NullReference[Self, int] = NullReference(int, default=4)
    """Restricts the number of concurrent file uploads a user can perform."""
    max_get_results: Reference[Self, int] = Reference(int, default=500)
    """
    Determines the maximum number of objects that can be fetched in a single method
    call.
    """
    max_method_calls: Reference[Self, int] = Reference(int, default=16)
    """
    Limits the maximum number of method calls that can be included in a single request.
    """
    max_push_attempts: Reference[Self, int] = Reference(int, default=3)
    """Maximum number of push attempts before a notification is discarded."""
    max_push_size: Reference[Self, int] = Reference(int, default=4096)
    """
    Maximum size in bytes for a Web Push notification payload; EmailPush objects are
    truncated to fit within this limit.
    """
    max_query_results: Reference[Self, int] = Reference(int, default=5000)
    """Sets the maximum number of results that a Query method can return."""
    max_request_size: Reference[Self, int] = Reference(int, default=10000000)
    """
    Defines the maximum size of a single request, in bytes, that the server will accept.
    """
    max_set_objects: Reference[Self, int] = Reference(int, default=500)
    """
    Establishes the maximum number of objects that can be modified in a single method
    call.
    """
    max_signature_size: Reference[Self, int] = Reference(int, default=102400)
    """Maximum size in bytes of the text and HTML signatures of a JMAP Identity."""
    max_snippet_results: Reference[Self, int] = Reference(int, default=100)
    """Maximum number of search snippets to return in a single request."""
    max_subscriptions: NullReference[Self, int] = NullReference(int, default=15)
    """The default maximum number of push subscriptions a user can create."""
    max_upload_count: Reference[Self, int] = Reference(int, default=1000)
    """
    Specifies the maximum number of files that a user can upload within a certain
    period.
    """
    max_upload_size: Reference[Self, int] = Reference(int, default=50000000)
    """
    Defines the maximum file size for file uploads to the server.

    In bytes.
    """
    parse_limit_contact: Reference[Self, int] = Reference(int, default=10)
    """
    Limits the maximum number of vCard items that can be parsed in a single request.
    """
    parse_limit_email: Reference[Self, int] = Reference(int, default=10)
    """
    Limits the maximum number of e-mail message that can be parsed in a single request.
    """
    parse_limit_event: Reference[Self, int] = Reference(int, default=10)
    """
    Limits the maximum number of iCalendar items that can be parsed in a single request.
    """
    push_attempt_wait: Reference[Self, int] = Reference(int, default=60000)
    """
    Time to wait between push attempts.

    In milliseconds.
    """
    push_request_timeout: Reference[Self, int] = Reference(int, default=10000)
    """
    Time before a connection with a push service URL times out.

    In milliseconds.
    """
    push_retry_wait: Reference[Self, int] = Reference(int, default=1000)
    """
    Time to wait between retry attempts.

    In milliseconds.
    """
    push_shards_total: Reference[Self, int] = Reference(int, default=1)
    """Total number of shards for push notification processing across multiple nodes."""
    push_throttle: Reference[Self, int] = Reference(int, default=1000)
    """
    Time to wait before sending a new request to the push service.

    In milliseconds.
    """
    push_verify_timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    Time to wait for the push service to verify a subscription.

    In milliseconds.
    """
    upload_quota: Reference[Self, int] = Reference(int, default=50000000)
    """
    Defines the total size of files that a user can upload within a certain period.
    """
    upload_ttl: Reference[Self, int] = Reference(int, default=3600000)
    """
    Specifies the Time-To-Live (TTL) for each uploaded file, after which the file is
    deleted from temporary storage. Set a long duration to effectively keep uploads
    until they are referenced.

    In milliseconds.
    """
    web_push_contact: NullReference[Self, str] = NullReference(str, default=None)
    """
    Optional contact URI (a mailto: or https: address) included as the sub claim of
    VAPID tokens so that push services can reach the server operator. Leave empty to
    omit the claim.
    """
    web_push_key: Reference[Self, SecretTextOptional] = Reference(
        SecretTextOptional, default=...
    )
    """
    ECDSA P-256 private key (PKCS#8 PEM) used to sign VAPID (RFC 8292) authentication
    tokens for Web Push.
    """
    websocket_heartbeat: Reference[Self, int] = Reference(int, default=60000)
    """
    Time to wait before sending a new heartbeat to the WebSocket client.

    In milliseconds.
    """
    websocket_throttle: Reference[Self, int] = Reference(int, default=1000)
    """
    Amount of time to wait before sending a batch of notifications to a WS client.

    In milliseconds.
    """
    websocket_timeout: Reference[Self, int] = Reference(int, default=600000)
    """
    Time before an inactive WebSocket connection times out.

    In milliseconds.
    """
