# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import WorkingHoursSlot
from jmapy.capability.stalwart.enums import TimeZone


class MailRuleAddressOperator(StrEnum):
    IS = "is"
    """Is exactly the address."""
    CONTAINS = "contains"
    """Contains."""
    DOMAIN = "domain"
    """Is in the domain."""
    MATCHES = "matches"
    """Matches a wildcard pattern."""


class MailRuleImportanceLevel(StrEnum):
    LOW = "low"
    """Low."""
    NORMAL = "normal"
    """Normal."""
    HIGH = "high"
    """High."""


class MailRuleMessageKind(StrEnum):
    MEETING_REQUEST = "meetingRequest"
    """Meeting request."""
    MEETING_RESPONSE = "meetingResponse"
    """Meeting response."""
    MEETING_CANCELLATION = "meetingCancellation"
    """Meeting cancellation."""
    NON_DELIVERY_REPORT = "nonDeliveryReport"
    """Non-delivery report."""
    READ_RECEIPT = "readReceipt"
    """Read receipt."""
    AUTOMATIC_REPLY = "automaticReply"
    """Automatic reply."""
    SIGNED = "signed"
    """Signed."""
    ENCRYPTED = "encrypted"
    """Encrypted."""
    AUTOMATIC_FORWARD = "automaticForward"
    """Automatically forwarded."""
    VOICEMAIL = "voicemail"
    """Voicemail."""


class MailRuleSensitivityLevel(StrEnum):
    NORMAL = "normal"
    """Normal."""
    PERSONAL = "personal"
    """Personal."""
    PRIVATE = "private"
    """Private."""
    CONFIDENTIAL = "confidential"
    """Confidential."""


class MailRuleSentToMePlacement(StrEnum):
    TO = "to"
    """In To."""
    CC = "cc"
    """In Cc."""
    TO_OR_CC = "toOrCc"
    """In To or Cc."""
    NOT_TO = "notTo"
    """Not in To."""
    ONLY_TO = "onlyTo"
    """The account is the only recipient."""


class MailRuleTextOperator(StrEnum):
    CONTAINS = "contains"
    """Contains."""
    IS = "is"
    """Is exactly."""
    MATCHES = "matches"
    """Matches a wildcard pattern."""


type MailRuleCondition = Annotated[
    Annotated[MailRuleAddressTest, Tag("From")]
    | Annotated[MailRuleAddressTest, Tag("To")]
    | Annotated[MailRuleAddressTest, Tag("Cc")]
    | Annotated[MailRuleAddressTest, Tag("ToOrCc")]
    | Annotated[MailRuleSentToMe, Tag("SentToMe")]
    | Annotated[MailRuleTextTest, Tag("Subject")]
    | Annotated[MailRuleTextTest, Tag("Body")]
    | Annotated[MailRuleHeaderTest, Tag("Header")]
    | Annotated[MailRuleSize, Tag("SizeOver")]
    | Annotated[MailRuleSize, Tag("SizeUnder")]
    | Annotated[MailRuleConditionHasAttachment, Tag("HasAttachment")]
    | Annotated[MailRuleImportance, Tag("Importance")]
    | Annotated[MailRuleSensitivity, Tag("Sensitivity")]
    | Annotated[MailRuleMessageType, Tag("MessageType")]
    | Annotated[MailRuleHeaderName, Tag("HeaderExists")]
    | Annotated[MailRuleTextTest, Tag("AttachmentName")]
    | Annotated[MailRuleTextTest, Tag("AttachmentType")]
    | Annotated[MailRuleConditionMailingList, Tag("MailingList")]
    | Annotated[MailRuleAddressTest, Tag("RecipientAddress")]
    | Annotated[MailRuleTextTest, Tag("RecipientDetail")]
    | Annotated[MailRuleSpamScore, Tag("SpamScore")]
    | Annotated[MailRuleTextTest, Tag("SubjectOrBody")]
    | Annotated[MailRuleDate, Tag("ReceivedAfter")]
    | Annotated[MailRuleDate, Tag("ReceivedBefore")]
    | Annotated[MailRuleSchedule, Tag("Schedule")]
    | Annotated[MailRuleConditionPrivateEvent, Tag("PrivateEvent")]
    | Annotated[MailRuleKeywordTest, Tag("Keyword")]
    | Annotated[MailRuleConditionAnyKeyword, Tag("AnyKeyword")]
    | Annotated[MailRuleConditionFlagged, Tag("Flagged")]
    | Annotated[MailRuleConditionIsAway, Tag("IsAway")],
    BY_TYPE,
]


class MailRuleAddressTest(DataType):
    """
    A `MailRuleAddressTest`.

    Sender address (From), To address, Cc address, To or Cc address or Delivered to
    address (envelope recipient).
    """

    data_type: Reference[
        Self, Literal["From", "To", "Cc", "ToOrCc", "RecipientAddress"]
    ] = Reference(
        Literal["From", "To", "Cc", "ToOrCc", "RecipientAddress"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    operator: Reference[Self, MailRuleAddressOperator | str] = Reference(
        MailRuleAddressOperator | str, default=MailRuleAddressOperator.IS
    )
    """How the addresses are compared."""
    values: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Values compared with the addresses; the test matches when any value matches."""


class MailRuleSentToMe(DataType):
    """Addressed to the account itself."""

    data_type: Reference[Self, Literal["SentToMe"]] = Reference(
        Literal["SentToMe"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    placement: Reference[Self, MailRuleSentToMePlacement | str] = Reference(
        MailRuleSentToMePlacement | str, default=MailRuleSentToMePlacement.TO_OR_CC
    )
    """Where the account's address appears."""


class MailRuleTextTest(DataType):
    """
    A `MailRuleTextTest`.

    Subject, Body text, Attachment file name, Attachment media type, Plus-address detail
    of the envelope recipient or Subject or body text.
    """

    data_type: Reference[
        Self,
        Literal[
            "Subject",
            "Body",
            "AttachmentName",
            "AttachmentType",
            "RecipientDetail",
            "SubjectOrBody",
        ],
    ] = Reference(
        Literal[
            "Subject",
            "Body",
            "AttachmentName",
            "AttachmentType",
            "RecipientDetail",
            "SubjectOrBody",
        ],
        attr_name="@type",
    )
    """The variant this is, its `@type`."""
    operator: Reference[Self, MailRuleTextOperator | str] = Reference(
        MailRuleTextOperator | str, default=MailRuleTextOperator.CONTAINS
    )
    """How the text is compared."""
    values: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Values compared with the text; the test matches when any value matches."""


class MailRuleHeaderTest(DataType):
    """Any header."""

    data_type: Reference[Self, Literal["Header"]] = Reference(
        Literal["Header"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    header: Reference[Self, str] = Reference(str)
    """Header name."""
    operator: Reference[Self, MailRuleTextOperator | str] = Reference(
        MailRuleTextOperator | str, default=MailRuleTextOperator.CONTAINS
    )
    """How the header is compared."""
    values: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Values compared with the header; the test matches when any value matches."""


class MailRuleSize(DataType):
    """Larger than a size or Smaller than a size."""

    data_type: Reference[Self, Literal["SizeOver", "SizeUnder"]] = Reference(
        Literal["SizeOver", "SizeUnder"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    kilobytes: Reference[Self, int] = Reference(int, default=100)
    """Size in kilobytes."""


class MailRuleConditionHasAttachment(DataType):
    """Has attachments."""

    data_type: Reference[Self, Literal["HasAttachment"]] = Reference(
        Literal["HasAttachment"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MailRuleImportance(DataType):
    """Importance."""

    data_type: Reference[Self, Literal["Importance"]] = Reference(
        Literal["Importance"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    level: Reference[Self, MailRuleImportanceLevel | str] = Reference(
        MailRuleImportanceLevel | str, default=MailRuleImportanceLevel.HIGH
    )
    """Importance level."""


class MailRuleSensitivity(DataType):
    """Sensitivity."""

    data_type: Reference[Self, Literal["Sensitivity"]] = Reference(
        Literal["Sensitivity"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    level: Reference[Self, MailRuleSensitivityLevel | str] = Reference(
        MailRuleSensitivityLevel | str, default=MailRuleSensitivityLevel.CONFIDENTIAL
    )
    """Sensitivity level."""


class MailRuleMessageType(DataType):
    """Message type."""

    data_type: Reference[Self, Literal["MessageType"]] = Reference(
        Literal["MessageType"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    kind: Reference[Self, MailRuleMessageKind | str] = Reference(
        MailRuleMessageKind | str, default=MailRuleMessageKind.MEETING_REQUEST
    )
    """Message type."""


class MailRuleHeaderName(DataType):
    """Header is present."""

    data_type: Reference[Self, Literal["HeaderExists"]] = Reference(
        Literal["HeaderExists"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    header: Reference[Self, str] = Reference(str)
    """Header name."""


class MailRuleConditionMailingList(DataType):
    """Sent by a mailing list."""

    data_type: Reference[Self, Literal["MailingList"]] = Reference(
        Literal["MailingList"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MailRuleSpamScore(DataType):
    """Spam score at or above a threshold (50 or more is spam)."""

    data_type: Reference[Self, Literal["SpamScore"]] = Reference(
        Literal["SpamScore"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    percent: Reference[Self, int] = Reference(int, default=50)
    """Spam score on a scale of 0 to 100; the test matches at or above it."""


class MailRuleDate(DataType):
    """Received on or after a date or Received on or before a date."""

    data_type: Reference[Self, Literal["ReceivedAfter", "ReceivedBefore"]] = Reference(
        Literal["ReceivedAfter", "ReceivedBefore"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    date: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Date and time, in UTC."""


class MailRuleSchedule(DataType):
    """Received within weekly time slots."""

    data_type: Reference[Self, Literal["Schedule"]] = Reference(
        Literal["Schedule"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    slots: DictReference[Self, str, WorkingHoursSlot] = DictReference(
        str, WorkingHoursSlot, default=...
    )
    """
    Days and times of the week; an end earlier than the start spans midnight into the
    next day.
    """
    time_zone: NullReference[Self, TimeZone | str] = NullReference(
        TimeZone | str, default=None
    )
    """
    Time zone of the slots. When empty, the account time zone at the time the rules were
    last saved is used.
    """


class MailRuleConditionPrivateEvent(DataType):
    """Calendar event is private."""

    data_type: Reference[Self, Literal["PrivateEvent"]] = Reference(
        Literal["PrivateEvent"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MailRuleKeywordTest(DataType):
    """Has any of the keywords."""

    data_type: Reference[Self, Literal["Keyword"]] = Reference(
        Literal["Keyword"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    keywords: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Keywords (IMAP flags) set by an earlier rule or listed in the Keywords header; the
    test matches when any of them is present.
    """


class MailRuleConditionAnyKeyword(DataType):
    """Has any keyword."""

    data_type: Reference[Self, Literal["AnyKeyword"]] = Reference(
        Literal["AnyKeyword"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MailRuleConditionFlagged(DataType):
    """Is flagged."""

    data_type: Reference[Self, Literal["Flagged"]] = Reference(
        Literal["Flagged"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MailRuleConditionIsAway(DataType):
    """The vacation response is in effect."""

    data_type: Reference[Self, Literal["IsAway"]] = Reference(
        Literal["IsAway"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class MailRuleConditions(DataType):
    match_all: DictReference[Self, str, MailRuleCondition] = DictReference(
        str, MailRuleCondition, default=...
    )
    """Tests that must all match."""
    match_any: DictReference[Self, str, MailRuleCondition] = DictReference(
        str, MailRuleCondition, default=...
    )
    """Tests of which at least one must match; ignored when empty."""
    match_none: DictReference[Self, str, MailRuleCondition] = DictReference(
        str, MailRuleCondition, default=...
    )
    """Tests of which none may match."""


class MailRuleRedirect(DataType):
    addresses: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Addresses the message is redirected to."""
    keep_copy: Reference[Self, bool] = Reference(bool, default=True)
    """Whether a copy is also delivered to the account."""


class MailRuleReply(DataType):
    text_body: Reference[Self, str] = Reference(str)
    """Plain text body of the reply."""
    subject: NullReference[Self, str] = NullReference(str, default=None)
    """Subject of the reply; when empty, the original subject with a prefix is used."""
    html_body: NullReference[Self, str] = NullReference(str, default=None)
    """HTML body of the reply."""
    days: Reference[Self, int] = Reference(int, default=7)
    """
    Minimum number of days between two replies to the same sender; 0 replies to every
    message.
    """


class MailRuleReject(DataType):
    reason: Reference[Self, str] = Reference(str)
    """Text returned to the sender."""


class MailRuleActions(DataType):
    add_keywords: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Keywords added to the message; $seen marks it as read, $flagged flags it and
    $notjunk keeps it out of Junk.
    """
    remove_keywords: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    Keywords removed from the message, before addKeywords is applied; $flagged clears
    the flag.
    """
    clear_keywords: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the keywords added by earlier rules are removed first."""
    set_importance: NullReference[Self, MailRuleImportanceLevel | str] = NullReference(
        MailRuleImportanceLevel | str, default=None
    )
    """Importance the message is given."""
    redirect: NullReference[Self, MailRuleRedirect] = NullReference(
        MailRuleRedirect, default=None
    )
    """Other addresses the message is redirected to."""
    reply: NullReference[Self, MailRuleReply] = NullReference(
        MailRuleReply, default=None
    )
    """Template the sender is answered with."""
    copy_to: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """
    Mailboxes the message is copied to; the rule keeps working when a mailbox is
    renamed.
    """
    move_to: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """
    Mailboxes the message is moved to; moving to Junk also marks it as spam. The rule
    keeps working when a mailbox is renamed.
    """
    discard: Reference[Self, bool] = Reference(bool, default=...)
    """Whether the message is deleted permanently."""
    reject: NullReference[Self, MailRuleReject] = NullReference(
        MailRuleReject, default=None
    )
    """
    Rejection returned to the sender when their return path is verified, otherwise the
    message is discarded silently; only alone, and it always stops processing.
    """
    stop_processing: Reference[Self, bool] = Reference(bool, default=...)
    """Whether later rules are skipped after this rule matches."""


class MailRule(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:MailRule` object.

    A rule applied to mail delivered to the account: when a message matches its
    conditions, the rule's actions run.
    """

    __data_type_name__: ClassVar[str] = "x:MailRule"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Name of the rule."""
    is_enabled: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the rule runs when mail is delivered."""
    position: Reference[Self, int] = Reference(int, default=0)
    """Order in which the rule runs; lower runs first."""
    conditions: Reference[Self, MailRuleConditions] = Reference(
        MailRuleConditions, default=...
    )
    """
    Which messages the rule applies to; a rule without conditions applies to every
    message.
    """
    actions: Reference[Self, MailRuleActions] = Reference(MailRuleActions, default=...)
    """
    What happens to a matching message; at least one action is required. The order is
    fixed: keywords are cleared, removed and added, the importance is set, then the
    message is redirected, replied to, copied, moved, discarded or rejected, and
    processing stops last.
    """
