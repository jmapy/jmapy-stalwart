# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, DictReference, GettableData, QueryableData, Reference
from jmapy.orm.filtering import FilterCondition
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.enums import EventType


class Key(StrEnum):
    ACCOUNT_NAME = "accountName"
    """Account name."""
    ACCOUNT_ID = "accountId"
    """Account ID."""
    BLOB_ID = "blobId"
    """Blob ID."""
    CAUSED_BY = "causedBy"
    """Caused by."""
    CHANGE_ID = "changeId"
    """Change ID."""
    CODE = "code"
    """Status code."""
    COLLECTION = "collection"
    """Collection."""
    CONTENTS = "contents"
    """Contents."""
    DETAILS = "details"
    """Details."""
    DKIM_FAIL = "dkimFail"
    """DKIM failures."""
    DKIM_NONE = "dkimNone"
    """DKIM none."""
    DKIM_PASS = "dkimPass"
    """DKIM passes."""
    DMARC_NONE = "dmarcNone"
    """DMARC none."""
    DMARC_PASS = "dmarcPass"
    """DMARC passes."""
    DMARC_QUARANTINE = "dmarcQuarantine"
    """DMARC quarantined."""
    DMARC_REJECT = "dmarcReject"
    """DMARC rejected."""
    DOCUMENT_ID = "documentId"
    """Document ID."""
    DOMAIN = "domain"
    """Domain."""
    DUE = "due"
    """Due date."""
    ELAPSED = "elapsed"
    """Elapsed time."""
    EXPIRES = "expires"
    """Expiration."""
    FROM = "from"
    """From address."""
    HOSTNAME = "hostname"
    """Hostname."""
    ID = "id"
    """ID."""
    KEY = "key"
    """Key."""
    LIMIT = "limit"
    """Limit."""
    LISTENER_ID = "listenerId"
    """Listener ID."""
    LOCAL_IP = "localIp"
    """Local IP."""
    LOCAL_PORT = "localPort"
    """Local port."""
    MAILBOX_NAME = "mailboxName"
    """Mailbox name."""
    MAILBOX_ID = "mailboxId"
    """Mailbox ID."""
    MESSAGE_ID = "messageId"
    """Message-ID."""
    NEXT_DSN = "nextDsn"
    """Next DSN."""
    NEXT_RETRY = "nextRetry"
    """Next retry."""
    PATH = "path"
    """Path."""
    POLICY = "policy"
    """Policy."""
    QUEUE_ID = "queueId"
    """Queue ID."""
    RANGE_FROM = "rangeFrom"
    """Range start."""
    RANGE_TO = "rangeTo"
    """Range end."""
    REASON = "reason"
    """Reason."""
    REMOTE_IP = "remoteIp"
    """Remote IP."""
    REMOTE_PORT = "remotePort"
    """Remote port."""
    REPORT_ID = "reportId"
    """Report ID."""
    RESULT = "result"
    """Result."""
    SIZE = "size"
    """Size."""
    SOURCE = "source"
    """Source."""
    SPAN_ID = "spanId"
    """Span ID."""
    SPF_FAIL = "spfFail"
    """SPF failures."""
    SPF_NONE = "spfNone"
    """SPF none."""
    SPF_PASS = "spfPass"
    """SPF passes."""
    STRICT = "strict"
    """Strict mode."""
    TLS = "tls"
    """TLS enabled."""
    TO = "to"
    """To address."""
    TOTAL = "total"
    """Total."""
    TOTAL_FAILURES = "totalFailures"
    """Total failures."""
    TOTAL_SUCCESSES = "totalSuccesses"
    """Total successes."""
    TYPE = "type"
    """Type."""
    UID = "uid"
    """IMAP UID."""
    UID_NEXT = "uidNext"
    """IMAP UID next."""
    UID_VALIDITY = "uidValidity"
    """IMAP UID validity."""
    URL = "url"
    """URL."""
    VALID_FROM = "validFrom"
    """Valid from."""
    VALID_TO = "validTo"
    """Valid to."""
    VALUE = "value"
    """Value."""
    VERSION = "version"
    """Version."""
    QUEUE_NAME = "queueName"
    """Queue name."""
    NAME = "name"
    """Name."""
    OBJECT_TYPE = "objectType"
    """Object type."""
    PROPERTY = "property"
    """Property."""
    NODE_ID = "nodeId"
    """Node ID."""
    REMOTE_NODE_ID = "remoteNodeId"
    """Remote node ID."""
    TASK_ID = "taskId"
    """Task ID."""
    PARTITION = "partition"
    """Partition."""
    INDEX = "index"
    """Index."""
    ATTEMPT = "attempt"
    """Attempt."""
    USED = "used"
    """Used."""
    PERIOD = "period"
    """Period."""
    RETRY_AFTER = "retryAfter"
    """Retry after."""
    COMMAND = "command"
    """Command."""
    TAG = "tag"
    """Protocol tag."""
    ADDRESS = "address"
    """Address."""
    IP = "ip"
    """IP address."""
    HEADERS = "headers"
    """Headers."""
    QUERY = "query"
    """Query."""
    CIPHER = "cipher"
    """Cipher suite."""
    RESOURCE_UID = "resourceUid"
    """Resource UID."""
    SCRIPT = "script"
    """Script."""
    MODEL = "model"
    """Model."""
    INPUT_TOKENS = "inputTokens"
    """Input tokens."""
    OUTPUT_TOKENS = "outputTokens"
    """Output tokens."""
    CACHED_TOKENS = "cachedTokens"
    """Cached tokens."""
    FINISH_REASON = "finishReason"
    """Finish reason."""
    CATEGORY = "category"
    """Category."""
    PROBABILITY = "probability"
    """Probability."""
    CONFIDENCE = "confidence"
    """Confidence."""
    TIER = "tier"
    """Tier."""
    FINGERPRINT = "fingerprint"
    """Fingerprint."""
    SUBJECT = "subject"
    """Subject."""


type TraceValue = Annotated[
    Annotated[TraceValueString, Tag("String")]
    | Annotated[TraceValueUnsignedInt, Tag("UnsignedInt")]
    | Annotated[TraceValueInteger, Tag("Integer")]
    | Annotated[TraceValueBoolean, Tag("Boolean")]
    | Annotated[TraceValueFloat, Tag("Float")]
    | Annotated[TraceValueUTCDateTime, Tag("UTCDateTime")]
    | Annotated[TraceValueDuration, Tag("Duration")]
    | Annotated[TraceValueIpAddr, Tag("IpAddr")]
    | Annotated[TraceValueList, Tag("List")]
    | Annotated[TraceValueEvent, Tag("Event")]
    | Annotated[TraceValueNull, Tag("Null")],
    BY_TYPE,
]


class TraceValueString(DataType):
    """String value."""

    data_type: Reference[Self, Literal["String"]] = Reference(
        Literal["String"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, str] = Reference(str)
    """String value."""


class TraceValueUnsignedInt(DataType):
    """Unsigned integer value."""

    data_type: Reference[Self, Literal["UnsignedInt"]] = Reference(
        Literal["UnsignedInt"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, int] = Reference(int, default=0)
    """Unsigned integer value."""


class TraceValueInteger(DataType):
    """Integer value."""

    data_type: Reference[Self, Literal["Integer"]] = Reference(
        Literal["Integer"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, int] = Reference(int, default=0)
    """Integer value."""


class TraceValueBoolean(DataType):
    """Boolean value."""

    data_type: Reference[Self, Literal["Boolean"]] = Reference(
        Literal["Boolean"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, bool] = Reference(bool, default=...)
    """Boolean value."""


class TraceValueFloat(DataType):
    """Float value."""

    data_type: Reference[Self, Literal["Float"]] = Reference(
        Literal["Float"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, float] = Reference(float, default=0.0)
    """Float value."""


class TraceValueUTCDateTime(DataType):
    """UTC date and time value."""

    data_type: Reference[Self, Literal["UTCDateTime"]] = Reference(
        Literal["UTCDateTime"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """UTC date and time value."""


class TraceValueDuration(DataType):
    """Duration value in milliseconds."""

    data_type: Reference[Self, Literal["Duration"]] = Reference(
        Literal["Duration"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, int] = Reference(int, default=0)
    """Duration value in milliseconds."""


class TraceValueIpAddr(DataType):
    """IP address value."""

    data_type: Reference[Self, Literal["IpAddr"]] = Reference(
        Literal["IpAddr"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: Reference[Self, str] = Reference(str)
    """IP address value."""


class TraceValueNull(DataType):
    """Null value."""

    data_type: Reference[Self, Literal["Null"]] = Reference(
        Literal["Null"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class TraceKeyValue(DataType):
    key: Reference[Self, Key | str] = Reference(Key | str, default=...)
    """Key name."""
    value: Reference[Self, TraceValue] = Reference(TraceValue, default=...)
    """Key value."""


class TraceEvent(DataType):
    event: Reference[Self, EventType | str] = Reference(EventType | str, default=...)
    """Event type."""
    timestamp: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Timestamp when the event occurred."""
    key_values: DictReference[Self, str, TraceKeyValue] = DictReference(
        str, TraceKeyValue, default=...
    )
    """List of key-value pairs associated with the trace entry."""


class Trace(GettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Stores a message delivery trace with associated events.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:Trace"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    events: DictReference[Self, str, TraceEvent] = DictReference(
        str, TraceEvent, default=...
    )
    """List of events associated with the trace entry."""
    timestamp: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Timestamp of the trace entry."""
    from_: Reference[Self, str] = Reference(str, init=False)
    """Sender address."""
    to: Reference[Self, str] = Reference(str, init=False)
    """Recipient addresses."""
    size: Reference[Self, int] = Reference(int, init=False)
    """
    Size of the message.

    In bytes.
    """

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)

    @classmethod
    def filter_queue_id(cls, value: str) -> FilterCondition:
        """Filter by queue id (`queueId`)."""
        return FilterCondition("queueId", value)


class TraceValueList(DataType):
    """Value list."""

    data_type: Reference[Self, Literal["List"]] = Reference(
        Literal["List"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    value: DictReference[Self, str, TraceValue] = DictReference(
        str, TraceValue, default=...
    )
    """Value list."""


class TraceValueEvent(DataType):
    """Nested event value."""

    data_type: Reference[Self, Literal["Event"]] = Reference(
        Literal["Event"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    event: Reference[Self, EventType | str] = Reference(EventType | str, default=...)
    """Event type."""
    value: DictReference[Self, str, TraceKeyValue] = DictReference(
        str, TraceKeyValue, default=...
    )
    """List of key-value pairs associated with the trace entry."""
