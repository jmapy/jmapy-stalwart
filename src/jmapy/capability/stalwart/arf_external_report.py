# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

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


class ArfAuthFailureType(StrEnum):
    ADSP = "adsp"
    """DKIM ADSP policy failure."""
    BODY_HASH = "bodyHash"
    """DKIM body hash verification failed."""
    REVOKED = "revoked"
    """DKIM key has been revoked."""
    SIGNATURE = "signature"
    """DKIM signature verification failed."""
    SPF = "spf"
    """SPF authentication failed."""
    DMARC = "dmarc"
    """DMARC authentication failed."""
    UNSPECIFIED = "unspecified"
    """Authentication failure type not specified."""


class ArfDeliveryResult(StrEnum):
    DELIVERED = "delivered"
    """Message was delivered to recipient."""
    SPAM = "spam"
    """Message was delivered to spam folder."""
    POLICY = "policy"
    """Message was handled according to policy."""
    REJECT = "reject"
    """Message was rejected."""
    OTHER = "other"
    """Other delivery result."""
    UNSPECIFIED = "unspecified"
    """Delivery result not specified."""


class ArfFeedbackType(StrEnum):
    ABUSE = "abuse"
    """Message was reported as abusive or unwanted."""
    AUTH_FAILURE = "authFailure"
    """Message failed authentication checks."""
    FRAUD = "fraud"
    """Message was reported as fraudulent."""
    NOT_SPAM = "notSpam"
    """Message was incorrectly classified as spam."""
    VIRUS = "virus"
    """Message contained a virus."""
    OTHER = "other"
    """Other feedback type."""


class ArfIdentityAlignment(StrEnum):
    NONE = "none"
    """No identity alignment."""
    SPF = "spf"
    """SPF identity aligned."""
    DKIM = "dkim"
    """DKIM identity aligned."""
    DKIM_SPF = "dkimSpf"
    """Both DKIM and SPF identities aligned."""
    UNSPECIFIED = "unspecified"
    """Identity alignment not specified."""


class ArfFeedbackReport(DataType):
    version: Reference[Self, int] = Reference(int, default=1)
    """ARF format version."""
    feedback_type: Reference[Self, ArfFeedbackType | str] = Reference(
        ArfFeedbackType | str, default=...
    )
    """Type of feedback being reported."""
    delivery_result: Reference[Self, ArfDeliveryResult | str] = Reference(
        ArfDeliveryResult | str, default=...
    )
    """What happened to the original message."""
    incidents: Reference[Self, int] = Reference(int, default=0)
    """Number of incidents represented by this report."""
    arrival_date: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """When the original message arrived."""
    source_ip: NullReference[Self, str] = NullReference(str, default=None)
    """IP address of the original message source."""
    source_port: NullReference[Self, int] = NullReference(int, default=None)
    """Port of the original message source."""
    reporting_mta: NullReference[Self, str] = NullReference(str, default=None)
    """Hostname of the MTA generating this report."""
    user_agent: NullReference[Self, str] = NullReference(str, default=None)
    """Software that generated this report."""
    original_envelope_id: NullReference[Self, str] = NullReference(str, default=None)
    """Original SMTP envelope ID (ENVID)."""
    original_mail_from: NullReference[Self, str] = NullReference(str, default=None)
    """Original envelope sender address (MAIL FROM)."""
    original_rcpt_to: NullReference[Self, str] = NullReference(str, default=None)
    """Original envelope recipient address (RCPT TO)."""
    reported_domains: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Domains being reported."""
    reported_uris: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """URIs being reported."""
    authentication_results: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Authentication-Results header values from the original message."""
    auth_failure: Reference[Self, ArfAuthFailureType | str] = Reference(
        ArfAuthFailureType | str, default=...
    )
    """Type of authentication failure (for auth-failure reports)."""
    identity_alignment: Reference[Self, ArfIdentityAlignment | str] = Reference(
        ArfIdentityAlignment | str, default=...
    )
    """Which identities were aligned."""
    dkim_domain: NullReference[Self, str] = NullReference(str, default=None)
    """Domain from the DKIM signature."""
    dkim_selector: NullReference[Self, str] = NullReference(str, default=None)
    """Selector from the DKIM signature."""
    dkim_identity: NullReference[Self, str] = NullReference(str, default=None)
    """Identity from the DKIM signature (i= tag)."""
    dkim_adsp_dns: NullReference[Self, str] = NullReference(str, default=None)
    """DKIM ADSP DNS record content."""
    dkim_selector_dns: NullReference[Self, str] = NullReference(str, default=None)
    """DKIM selector DNS record content."""
    dkim_canonicalized_header: NullReference[Self, str] = NullReference(
        str, default=None
    )
    """Message headers after DKIM canonicalization."""
    dkim_canonicalized_body: NullReference[Self, str] = NullReference(str, default=None)
    """Message body after DKIM canonicalization."""
    spf_dns: NullReference[Self, str] = NullReference(str, default=None)
    """SPF DNS record content."""
    headers: NullReference[Self, str] = NullReference(str, default=None)
    """Original message headers that triggered the report."""
    message: NullReference[Self, str] = NullReference(str, default=None)
    """Original message content that triggered the report."""


class ArfExternalReport(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Stores an ARF feedback report received from an external source."""

    __data_type_name__: ClassVar[str] = "x:ArfExternalReport"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    from_: Reference[Self, str] = Reference(str)
    """Email address of the report sender."""
    subject: Reference[Self, str] = Reference(str)
    """Subject line of the report email."""
    report: Reference[Self, ArfFeedbackReport] = Reference(
        ArfFeedbackReport, default=...
    )
    """Parsed ARF feedback report content."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this report belongs to.

    Enterprise feature.
    """
    to: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """List of recipient email addresses."""
    received_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report email was received."""
    expires_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """When the report is scheduled to be deleted."""
