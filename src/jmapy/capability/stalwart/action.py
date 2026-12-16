# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    ListReference,
    NullReference,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.enums import DmarcDisposition


class SpamClassifyParameters(StrEnum):
    BIT7 = "bit7"
    """7-bit message content."""
    BIT8_MIME = "bit8Mime"
    """8-bit MIME message content."""
    BINARY_MIME = "binaryMime"
    """Binary MIME message content."""
    SMTP_UTF8 = "smtpUtf8"
    """UTF-8 message content."""


class SpamClassifyResult(StrEnum):
    SPAM = "spam"
    """Classify as spam."""
    HAM = "ham"
    """Classify as non-spam (ham)."""
    REJECT = "reject"
    """Reject message."""
    DISCARD = "discard"
    """Discard message."""


class SpamClassifyTagDisposition(StrEnum):
    SCORE = "score"
    """Assign the tag's score to the overall spam score."""
    REJECT = "reject"
    """Reject the message."""
    DISCARD = "discard"
    """Discard the message."""


type ActionVariant = Annotated[
    Annotated[ReloadSettingsResult, Tag("ReloadSettings")]
    | Annotated[ActionReloadTlsCertificates, Tag("ReloadTlsCertificates")]
    | Annotated[ActionReloadLookupStores, Tag("ReloadLookupStores")]
    | Annotated[ActionReloadBlockedIps, Tag("ReloadBlockedIps")]
    | Annotated[ActionUpdateApps, Tag("UpdateApps")]
    | Annotated[DmarcTroubleshoot, Tag("TroubleshootDmarc")]
    | Annotated[SpamClassify, Tag("ClassifySpam")]
    | Annotated[ActionInvalidateCaches, Tag("InvalidateCaches")]
    | Annotated[ActionInvalidateNegativeCaches, Tag("InvalidateNegativeCaches")]
    | Annotated[ActionPauseMtaQueue, Tag("PauseMtaQueue")]
    | Annotated[ActionResumeMtaQueue, Tag("ResumeMtaQueue")],
    BY_TYPE,
]
"""Action of any variant, by its `@type`."""


type DmarcTroubleshootAuthResult = Annotated[
    Annotated[DmarcTroubleshootAuthResultPass, Tag("Pass")]
    | Annotated[DmarcTroubleshootDetails, Tag("Fail")]
    | Annotated[DmarcTroubleshootDetails, Tag("SoftFail")]
    | Annotated[DmarcTroubleshootDetails, Tag("TempError")]
    | Annotated[DmarcTroubleshootDetails, Tag("PermError")]
    | Annotated[DmarcTroubleshootDetails, Tag("Neutral")]
    | Annotated[DmarcTroubleshootAuthResultNone, Tag("None")],
    BY_TYPE,
]


class ReloadSettingsResult(DataType):
    """Reload: Server settings."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ReloadSettings"]] = Reference(
        Literal["ReloadSettings"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    warnings: DictReference[Self, str, bool] = DictReference(str, bool, init=False)
    """
    Warnings reported while building the new configuration, such as licence problems.
    """


class ActionReloadTlsCertificates(DataType):
    """Reload: TLS certificates."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ReloadTlsCertificates"]] = Reference(
        Literal["ReloadTlsCertificates"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ActionReloadLookupStores(DataType):
    """Reload: Lookup stores."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ReloadLookupStores"]] = Reference(
        Literal["ReloadLookupStores"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ActionReloadBlockedIps(DataType):
    """Reload: Blocked IPs list."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ReloadBlockedIps"]] = Reference(
        Literal["ReloadBlockedIps"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ActionUpdateApps(DataType):
    """Application Management: Update applications."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["UpdateApps"]] = Reference(
        Literal["UpdateApps"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ActionInvalidateCaches(DataType):
    """Cache: Invalidate all caches."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["InvalidateCaches"]] = Reference(
        Literal["InvalidateCaches"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ActionInvalidateNegativeCaches(DataType):
    """Cache: Invalidate negative caches."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["InvalidateNegativeCaches"]] = Reference(
        Literal["InvalidateNegativeCaches"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ActionPauseMtaQueue(DataType):
    """MTA: Pause queue processing."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["PauseMtaQueue"]] = Reference(
        Literal["PauseMtaQueue"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class ActionResumeMtaQueue(DataType):
    """MTA: Resume queue processing."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ResumeMtaQueue"]] = Reference(
        Literal["ResumeMtaQueue"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class DmarcTroubleshootAuthResultPass(DataType):
    """Pass."""

    data_type: Reference[Self, Literal["Pass"]] = Reference(
        Literal["Pass"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class DmarcTroubleshootDetails(DataType):
    """Fail, SoftFail, TempError, PermError or Neutral."""

    data_type: Reference[
        Self, Literal["Fail", "SoftFail", "TempError", "PermError", "Neutral"]
    ] = Reference(
        Literal["Fail", "SoftFail", "TempError", "PermError", "Neutral"],
        attr_name="@type",
    )
    """The variant this is, its `@type`."""
    details: NullReference[Self, str] = NullReference(str, init=False)
    """Authentication result details."""


class DmarcTroubleshootAuthResultNone(DataType):
    """None."""

    data_type: Reference[Self, Literal["None"]] = Reference(
        Literal["None"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class DmarcTroubleshoot(DataType):
    """DMARC: Troubleshooting."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["TroubleshootDmarc"]] = Reference(
        Literal["TroubleshootDmarc"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    remote_ip: Reference[Self, str] = Reference(str)
    """Remote IP address of the SMTP client."""
    ehlo_domain: Reference[Self, str] = Reference(str)
    """EHLO domain provided by the SMTP client."""
    spf_ehlo_domain: Reference[Self, str] = Reference(str)
    """Domain used for SPF check based on EHLO domain."""
    spf_mail_from_domain: Reference[Self, str] = Reference(str)
    """Domain used for SPF check based on MAIL FROM address."""
    mail_from: NullReference[Self, str] = NullReference(str, default=None)
    """
    MAIL FROM address provided by the SMTP client, or null for the null reverse-path
    (MAIL FROM:<>).
    """
    rcpt_to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    RCPT TO addresses provided by the SMTP client, used for DKIM2 envelope verification.
    """
    message: NullReference[Self, str] = NullReference(str, default=None)
    """Body of the email message used for DMARC troubleshooting, if applicable."""
    spf_ehlo_result: Reference[Self, DmarcTroubleshootAuthResult] = Reference(
        DmarcTroubleshootAuthResult, init=False
    )
    """Result of the SPF check based on EHLO domain."""
    spf_mail_from_result: Reference[Self, DmarcTroubleshootAuthResult] = Reference(
        DmarcTroubleshootAuthResult, init=False
    )
    """Result of the SPF check based on MAIL FROM address."""
    ip_rev_result: Reference[Self, DmarcTroubleshootAuthResult] = Reference(
        DmarcTroubleshootAuthResult, init=False
    )
    """Result of the reverse DNS check for the remote IP address."""
    ip_rev_ptr: DictReference[Self, str, bool] = DictReference(str, bool, init=False)
    """PTR records returned by the reverse DNS lookup for the remote IP address."""
    dkim_results: DictReference[Self, str, DmarcTroubleshootAuthResult] = DictReference(
        str, DmarcTroubleshootAuthResult, init=False
    )
    """Results of the DKIM signature verification checks."""
    dkim_pass: Reference[Self, bool] = Reference(bool, init=False)
    """Whether the DKIM checks passed."""
    dkim_2_result: Reference[Self, DmarcTroubleshootAuthResult] = Reference(
        DmarcTroubleshootAuthResult, init=False
    )
    """Result of the DKIM2 signature chain verification."""
    dkim_2_pass: Reference[Self, bool] = Reference(bool, init=False)
    """Whether the DKIM2 checks passed."""
    arc_result: Reference[Self, DmarcTroubleshootAuthResult] = Reference(
        DmarcTroubleshootAuthResult, init=False
    )
    """Result of the ARC validation check."""
    dmarc_result: Reference[Self, DmarcTroubleshootAuthResult] = Reference(
        DmarcTroubleshootAuthResult, init=False
    )
    """Result of the DMARC check."""
    dmarc_pass: Reference[Self, bool] = Reference(bool, init=False)
    """Whether the DMARC check passed."""
    dmarc_policy: Reference[Self, DmarcDisposition | str] = Reference(
        DmarcDisposition | str, init=False
    )
    """DMARC policy applied to the email message."""
    elapsed: Reference[Self, int] = Reference(int, init=False)
    """
    Time taken to perform the DMARC troubleshooting.

    In milliseconds.
    """


class SpamClassifyTag(DataType):
    score: Reference[Self, float] = Reference(float, init=False)
    """Score associated with the tag."""
    disposition: Reference[Self, SpamClassifyTagDisposition | str] = Reference(
        SpamClassifyTagDisposition | str, init=False
    )
    """Disposition associated with the tag."""


class SpamClassify(DataType):
    """Spam Filter: Classify a message."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ClassifySpam"]] = Reference(
        Literal["ClassifySpam"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    message: Reference[Self, str] = Reference(str)
    """Raw email message to classify for spam."""
    remote_ip: Reference[Self, str] = Reference(str)
    """Remote IP address of the SMTP client."""
    ehlo_domain: Reference[Self, str] = Reference(str)
    """EHLO domain provided by the SMTP client."""
    authenticated_as: NullReference[Self, str] = NullReference(str, default=None)
    """Authentication identity of the SMTP client, if authenticated."""
    is_tls: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the SMTP connection is secured with TLS."""
    mail_from: NullReference[Self, str] = NullReference(str, default=None)
    """
    MAIL FROM address provided by the SMTP client, or null for the null reverse-path
    (MAIL FROM:<>).
    """
    mail_from_parameters: NullReference[Self, SpamClassifyParameters | str] = (
        NullReference(SpamClassifyParameters | str, default=None)
    )
    """Parameters related to the MAIL FROM address."""
    rcpt_to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of RCPT TO addresses provided by the SMTP client."""
    score: Reference[Self, float] = Reference(float, init=False)
    """Spam score for the classified message."""
    result: Reference[Self, SpamClassifyResult | str] = Reference(
        SpamClassifyResult | str, init=False
    )
    """Overall spam classification result for the message."""
    tags: DictReference[Self, str, SpamClassifyTag] = DictReference(
        str, SpamClassifyTag, init=False
    )
    """List of tags contributing to the spam classification of the message."""
    ai_gate: NullReference[Self, str] = NullReference(str, init=False)
    """
    Outcome of the AI classifier gate: "run" when the classifier was queried, otherwise
    the reason it was skipped.

    Enterprise feature.
    """
    ai_verdict: NullReference[Self, str] = NullReference(str, init=False)
    """
    Verdict of the AI classifier in the format of the X-Spam-AI header.

    Enterprise feature.
    """
    ai_facts: NullReference[Self, str] = NullReference(str, init=False)
    """
    Message facts sent to the AI classifier, as JSON.

    Enterprise feature.
    """


class Action(SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Action` object.

    Defines server management actions such as reloads, troubleshooting and cache
    operations.
    """

    __data_type_name__: ClassVar[str] = "x:Action"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "ReloadSettings",
            "ReloadTlsCertificates",
            "ReloadLookupStores",
            "ReloadBlockedIps",
            "UpdateApps",
            "TroubleshootDmarc",
            "ClassifySpam",
            "InvalidateCaches",
            "InvalidateNegativeCaches",
            "PauseMtaQueue",
            "ResumeMtaQueue",
        ],
    ] = Reference(
        Literal[
            "ReloadSettings",
            "ReloadTlsCertificates",
            "ReloadLookupStores",
            "ReloadBlockedIps",
            "UpdateApps",
            "TroubleshootDmarc",
            "ClassifySpam",
            "InvalidateCaches",
            "InvalidateNegativeCaches",
            "PauseMtaQueue",
            "ResumeMtaQueue",
        ],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, ActionVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy Action objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
