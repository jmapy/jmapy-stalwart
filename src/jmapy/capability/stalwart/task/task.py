# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    NullReference,
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.enums import DnsRecordType


class AccountType(StrEnum):
    USER = "User"
    """User account."""
    GROUP = "Group"
    """Group account."""
    RESOURCE = "Resource"
    """Resource account."""


class ArchivedItemType(StrEnum):
    EMAIL = "Email"
    """Archived Email message."""
    FILE_NODE = "FileNode"
    """Archived File."""
    CALENDAR_EVENT = "CalendarEvent"
    """Archived Calendar Event."""
    CONTACT_CARD = "ContactCard"
    """Archived Contact Card."""
    SIEVE_SCRIPT = "SieveScript"
    """Archived Sieve Script."""


class SharedObjectType(StrEnum):
    MAILBOX = "mailbox"
    """Mailbox."""
    CALENDAR = "calendar"
    """Calendar."""
    ADDRESS_BOOK = "addressBook"
    """Address Book."""
    FILE_NODE = "fileNode"
    """File Node."""


class TaskAccountMaintenanceType(StrEnum):
    PURGE = "purge"
    """Purge expired data from the account."""
    REINDEX = "reindex"
    """Reindex the account's data for search."""
    RECALCULATE_IMAP_UID = "recalculateImapUid"
    """Recalculate IMAP UIDs for the account's email messages."""
    RECALCULATE_QUOTA = "recalculateQuota"
    """Recalculate storage quota usage for the account."""
    REBUILD_SHARES = "rebuildShares"
    """Rebuild the sharing index of the items the account has shared."""


class TaskBlobRecodeCompression(StrEnum):
    KEEP = "keep"
    """Leave as is."""
    DISABLE = "disable"
    """Disable compression."""
    LZ4 = "lz4"
    """LZ4."""
    ZSTD = "zstd"
    """Zstandard."""


class TaskBookingTimeoutKind(StrEnum):
    VERIFICATION = "verification"
    """Email confirmation."""
    APPROVAL = "approval"
    """Host approval."""
    RESCHEDULE = "reschedule"
    """New time after a host reschedule request."""


class TaskPollAction(StrEnum):
    REMINDER = "reminder"
    """Remind participants who have not voted."""
    DIGEST = "digest"
    """Send the organizer digest."""
    DEADLINE = "deadline"
    """Close voting at the deadline."""
    AUTO_CLOSE = "autoClose"
    """Close voting when every proposed time has passed."""
    ARCHIVE = "archive"
    """Archive after the meeting."""
    PENDING_VOTE_EXPIRY = "pendingVoteExpiry"
    """Discard votes whose email was not confirmed in time."""
    REMOVE_HOLDS = "removeHolds"
    """Remove tentative holds once the poll is closed or finalized."""
    VOTE_NOTICE = "voteNotice"
    """Tell the organizer about a vote once the voter stops changing it."""


class TaskSpamFilterMaintenanceType(StrEnum):
    TRAIN = "train"
    """Train the spam classifier with the latest samples."""
    RETRAIN = "retrain"
    """Retrain the spam classifier with all available samples."""
    ABORT = "abort"
    """Abort the ongoing training process of the spam classifier."""
    RESET = "reset"
    """Delete the spam classifier's model and reset it to the default state."""
    UPDATE_RULES = "updateRules"
    """Download and update the spam filter rules from the configured source."""


class TaskStoreMaintenanceType(StrEnum):
    REINDEX_ACCOUNTS = "reindexAccounts"
    """Reindex all accounts' data for search."""
    REINDEX_TELEMETRY = "reindexTelemetry"
    """Reindex all telemetry data for search."""
    PURGE_ACCOUNTS = "purgeAccounts"
    """Purge expired data from all accounts."""
    PURGE_DATA = "purgeData"
    """Purge data store."""
    PURGE_BLOB = "purgeBlob"
    """Purge blob store."""
    RESET_RATE_LIMITERS = "resetRateLimiters"
    """Reset all rate limiters."""
    RESET_USER_QUOTAS = "resetUserQuotas"
    """Reset all user quotas."""
    RESET_TENANT_QUOTAS = "resetTenantQuotas"
    """Reset all tenant quotas."""
    RESET_BLOB_QUOTAS = "resetBlobQuotas"
    """Reset all blob quotas."""
    REMOVE_AUTH_TOKENS = "removeAuthTokens"
    """Delete all temporary ACME and OAuth tokens."""
    REMOVE_LOCK_QUEUE_MESSAGE = "removeLockQueueMessage"
    """Delete all MTA queue message locks."""
    REMOVE_LOCK_TASK = "removeLockTask"
    """Delete all task manager locks."""
    REMOVE_LOCK_DAV = "removeLockDav"
    """Delete all DAV locks."""
    REMOVE_GREYLIST = "removeGreylist"
    """Delete all spam filter grey list entries."""
    BACKUP = "backup"
    """Back up the data store."""
    REPAIR_BLOB_MIRROR = "repairBlobMirror"
    """Repair the mirrored blob store."""


class TaskTenantMaintenanceType(StrEnum):
    RECALCULATE_QUOTA = "recalculateQuota"
    """Recalculate storage quota usage for the tenant."""


type TaskVariant = Annotated[
    Annotated[TaskCalendarAlarmEmail, Tag("CalendarAlarmEmail")]
    | Annotated[TaskCalendarAlarmNotification, Tag("CalendarAlarmNotification")]
    | Annotated[TaskCalendarItipMessage, Tag("CalendarItipMessage")]
    | Annotated[TaskMergeThreads, Tag("MergeThreads")]
    | Annotated[TaskDmarcReport, Tag("DmarcReport")]
    | Annotated[TaskTlsReport, Tag("TlsReport")]
    | Annotated[TaskRestoreArchivedItem, Tag("RestoreArchivedItem")]
    | Annotated[TaskDestroyAccount, Tag("DestroyAccount")]
    | Annotated[TaskAccountMaintenance, Tag("AccountMaintenance")]
    | Annotated[TaskTenantMaintenance, Tag("TenantMaintenance")]
    | Annotated[TaskStoreMaintenance, Tag("StoreMaintenance")]
    | Annotated[TaskSpamFilterMaintenance, Tag("SpamFilterMaintenance")]
    | Annotated[TaskDomainManagement, Tag("AcmeRenewal")]
    | Annotated[TaskDomainManagement, Tag("DkimManagement")]
    | Annotated[TaskDnsManagement, Tag("DnsManagement")]
    | Annotated[TaskShareRevokeCleanup, Tag("ShareRevokeCleanup")]
    | Annotated[TaskReportWindow, Tag("DmarcReportWindow")]
    | Annotated[TaskReportWindow, Tag("TlsReportWindow")]
    | Annotated[TaskExternalPublicKeyMaintenance, Tag("ExternalPublicKeyMaintenance")]
    | Annotated[TaskBlobRecode, Tag("BlobRecode")]
    | Annotated[TaskBookingMessage, Tag("BookingMessage")]
    | Annotated[TaskBookingTimeout, Tag("BookingTimeout")]
    | Annotated[TaskPollMessage, Tag("PollMessage")],
    BY_TYPE,
]
"""Task of any variant, by its `@type`."""


type TaskStatus = Annotated[
    Annotated[TaskStatusPending, Tag("Pending")]
    | Annotated[TaskStatusRetry, Tag("Retry")]
    | Annotated[TaskStatusFailed, Tag("Failed")]
    | Annotated[TaskStatusRetry, Tag("Stalled")],
    BY_TYPE,
]


type TaskBlobRecodeEncryption = Annotated[
    Annotated[TaskBlobRecodeEncryptionKeep, Tag("Keep")]
    | Annotated[TaskBlobRecodeEncryptionDisable, Tag("Disable")]
    | Annotated[TaskBlobRecodeKey, Tag("Encrypt")],
    BY_TYPE,
]


class TaskStatusPending(DataType):
    """Pending task awaiting execution."""

    data_type: Reference[Self, Literal["Pending"]] = Reference(
        Literal["Pending"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    due: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Due date and time for the task."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Date and time when the task was created."""


class TaskStatusRetry(DataType):
    """
    A `TaskStatusRetry`.

    Task scheduled for retry after a transient failure or Task still retrying after
    repeated transient failures.
    """

    data_type: Reference[Self, Literal["Retry", "Stalled"]] = Reference(
        Literal["Retry", "Stalled"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    failure_reason: Reference[Self, str] = Reference(str)
    """Reason for the last failure."""
    due: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Date and time of the next attempt."""
    attempt_number: Reference[Self, int] = Reference(int, default=1)
    """Number of failed attempts so far."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Date and time when the task was created."""
    first_failed_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Date and time of the first failed attempt."""


class TaskStatusFailed(DataType):
    """Task that failed permanently and needs operator action."""

    data_type: Reference[Self, Literal["Failed"]] = Reference(
        Literal["Failed"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    failure_reason: Reference[Self, str] = Reference(str)
    """Reason for task failure."""
    failed_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """Date and time when the task failed."""
    failed_attempt_number: Reference[Self, int] = Reference(int, default=0)
    """Number of attempts made before the task failed."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Date and time when the task was created."""


class TaskCalendarAlarmEmail(DataType):
    """Calendar alarm e-mail."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["CalendarAlarmEmail"]] = Reference(
        Literal["CalendarAlarmEmail"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account associated with this task.

    It can't be changed once the object is created.
    """
    document_id: Reference[Self, str] = Reference(str)
    """
    Identifier of the document associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    alarm_id: Reference[Self, int] = Reference(int, init=False)
    """Identifier of the calendar alarm associated with this task."""
    event_id: Reference[Self, int] = Reference(int, init=False)
    """Identifier of the calendar event associated with this task."""
    event_start: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Start date and time of the calendar event."""
    event_end: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """End date and time of the calendar event."""
    event_start_tz: Reference[Self, int] = Reference(int, init=False)
    """Timezone identifier for the start date and time."""
    event_end_tz: Reference[Self, int] = Reference(int, init=False)
    """Timezone identifier for the end date and time."""
    target_account_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """Account that receives the alarm when it is not the owner of the event."""
    recurrence_id: NullReference[Self, int] = NullReference(int, init=False)
    """Recurrence identifier for the alarm, if applicable."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskCalendarAlarmNotification(DataType):
    """Calendar alarm notification."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["CalendarAlarmNotification"]] = Reference(
        Literal["CalendarAlarmNotification"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account associated with this task.

    It can't be changed once the object is created.
    """
    document_id: Reference[Self, str] = Reference(str)
    """
    Identifier of the document associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    alarm_id: Reference[Self, int] = Reference(int, init=False)
    """Identifier of the calendar alarm associated with this task."""
    event_id: Reference[Self, int] = Reference(int, init=False)
    """Identifier of the calendar event associated with this task."""
    recurrence_id: NullReference[Self, int] = NullReference(int, init=False)
    """Recurrence identifier for the alarm, if applicable."""
    target_account_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """Account that receives the alarm when it is not the owner of the event."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskMergeThreads(DataType):
    """Merge email threads."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["MergeThreads"]] = Reference(
        Literal["MergeThreads"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """Identifier of the account associated with this task."""
    thread_name: Reference[Self, str] = Reference(str, init=False)
    """Name of the thread to be merged."""
    message_ids: DictReference[Self, str, bool] = DictReference(str, bool, init=False)
    """Message-IDs of the email messages to be merged into the thread."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskDmarcReport(DataType):
    """Send DMARC report to remote server."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["DmarcReport"]] = Reference(
        Literal["DmarcReport"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    report_id: Reference[Self, ID] = Reference(ID, init=False)
    """Identifier for the DMARC aggregate report associated with this task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskTlsReport(DataType):
    """Send TLS report to remote server."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["TlsReport"]] = Reference(
        Literal["TlsReport"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    report_id: Reference[Self, ID] = Reference(ID, init=False)
    """Identifier for the TLS aggregate report associated with this task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskRestoreArchivedItem(DataType):
    """Restore archived item."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["RestoreArchivedItem"]] = Reference(
        Literal["RestoreArchivedItem"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    blob_id: Reference[Self, ID] = Reference(ID, init=False)
    """Identifier of the archived blob to be restored."""
    archived_item_type: Reference[Self, ArchivedItemType | str] = Reference(
        ArchivedItemType | str, init=False
    )
    """Type of the archived item associated with the blob."""
    name: NullReference[Self, str] = NullReference(str, init=False)
    """Name under which the archived file or Sieve script is restored."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """Identifier of the account to which the archived item belongs."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Timestamp when the item was originally created."""
    archived_until: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """
    Timestamp until which the archived item will be deleted permanently if not restored.
    """
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskDestroyAccount(DataType):
    """Destroy account and all associated data."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["DestroyAccount"]] = Reference(
        Literal["DestroyAccount"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_name: Reference[Self, str] = Reference(str)
    """Name of the account to be destroyed."""
    account_domain_id: Reference[Self, ID] = Reference(ID)
    """Domain identifier of the account to be destroyed, if applicable."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """Identifier of the account to be destroyed."""
    account_type: Reference[Self, AccountType | str] = Reference(
        AccountType | str, init=False
    )
    """Type of the deleted account (user or group)."""
    member_group_ids: DictReference[Self, ID, bool] = DictReference(
        ID, bool, init=False
    )
    """Groups the deleted account was a member of."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskAccountMaintenance(DataType):
    """Perform account maintenance operations."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["AccountMaintenance"]] = Reference(
        Literal["AccountMaintenance"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account to be maintained.

    It can't be changed once the object is created.
    """
    maintenance_type: Reference[Self, TaskAccountMaintenanceType | str] = Reference(
        TaskAccountMaintenanceType | str, default=...
    )
    """
    Type of maintenance operation to perform on the account.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskTenantMaintenance(DataType):
    """Perform tenant maintenance operations."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["TenantMaintenance"]] = Reference(
        Literal["TenantMaintenance"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    tenant_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the tenant to be maintained.

    It can't be changed once the object is created.
    """
    maintenance_type: Reference[Self, TaskTenantMaintenanceType | str] = Reference(
        TaskTenantMaintenanceType | str, default=...
    )
    """
    Type of maintenance operation to perform on the tenant.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskStoreMaintenance(DataType):
    """Perform store maintenance operations."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["StoreMaintenance"]] = Reference(
        Literal["StoreMaintenance"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    maintenance_type: Reference[Self, TaskStoreMaintenanceType | str] = Reference(
        TaskStoreMaintenanceType | str, default=...
    )
    """
    Type of maintenance operation to perform on the store.

    It can't be changed once the object is created.
    """
    shard_index: NullReference[Self, int] = NullReference(int, default=None)
    """
    Index of the shard to perform maintenance on, if applicable for the maintenance
    type.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskSpamFilterMaintenance(DataType):
    """Perform spam filter maintenance operations."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["SpamFilterMaintenance"]] = Reference(
        Literal["SpamFilterMaintenance"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    maintenance_type: Reference[Self, TaskSpamFilterMaintenanceType | str] = Reference(
        TaskSpamFilterMaintenanceType | str, default=...
    )
    """
    Type of maintenance operation to perform on the spam filter.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskDomainManagement(DataType):
    """
    A `TaskDomainManagement`.

    Perform ACME certificate renewal for a domain or Perform DKIM key rotation for a
    domain.
    """

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["AcmeRenewal", "DkimManagement"]] = Reference(
        Literal["AcmeRenewal", "DkimManagement"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the domain associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskDnsManagement(DataType):
    """Perform DNS management for a domain."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["DnsManagement"]] = Reference(
        Literal["DnsManagement"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    domain_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the domain associated with this task.

    It can't be changed once the object is created.
    """
    update_records: DictReference[Self, DnsRecordType | str, bool] = DictReference(
        DnsRecordType | str, bool, default=...
    )
    """Which DNS records should be updated for the domain as part of this task."""
    on_success_renew_certificate: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to automatically renew the domain's TLS certificate using ACME after
    successfully updating DNS records.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskShareRevokeCleanup(DataType):
    """Remove per-user data left behind by a revoked share."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ShareRevokeCleanup"]] = Reference(
        Literal["ShareRevokeCleanup"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account associated with this task.

    It can't be changed once the object is created.
    """
    document_id: Reference[Self, str] = Reference(str)
    """
    Identifier of the document associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    object_type: Reference[Self, SharedObjectType | str] = Reference(
        SharedObjectType | str, init=False
    )
    """Type of the shared item."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskReportWindow(DataType):
    """
    A `TaskReportWindow`.

    Create the DMARC aggregate reports of an ended window or Create the TLS aggregate
    reports of an ended window.
    """

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["DmarcReportWindow", "TlsReportWindow"]] = (
        Reference(Literal["DmarcReportWindow", "TlsReportWindow"], attr_name="@type")
    )
    """The variant this is, its `@type`."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    window_end: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """End of the aggregation window whose reports this task creates."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskExternalPublicKeyMaintenance(DataType):
    """Fetch external public keys and recheck S/MIME certificates."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ExternalPublicKeyMaintenance"]] = Reference(
        Literal["ExternalPublicKeyMaintenance"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskBookingMessage(DataType):
    """Send a booking reminder."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["BookingMessage"]] = Reference(
        Literal["BookingMessage"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account associated with this task.

    It can't be changed once the object is created.
    """
    document_id: Reference[Self, str] = Reference(str)
    """
    Identifier of the document associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    reminder: Reference[Self, str] = Reference(str, init=False)
    """Key of the reminder in the booking page's reminders."""
    start: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """
    Start of the meeting the reminder was scheduled for; a moved meeting makes the task
    obsolete.
    """
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskBookingTimeout(DataType):
    """Release a booking that was not verified, approved or rescheduled in time."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["BookingTimeout"]] = Reference(
        Literal["BookingTimeout"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account associated with this task.

    It can't be changed once the object is created.
    """
    document_id: Reference[Self, str] = Reference(str)
    """
    Identifier of the document associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    timeout: Reference[Self, TaskBookingTimeoutKind | str] = Reference(
        TaskBookingTimeoutKind | str, init=False
    )
    """What the booking was waiting for."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskPollMessage(DataType):
    """
    A `TaskPollMessage`.

    Send poll reminders and digests, close polls at their deadline and clean up votes
    and holds.
    """

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["PollMessage"]] = Reference(
        Literal["PollMessage"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account associated with this task.

    It can't be changed once the object is created.
    """
    document_id: Reference[Self, str] = Reference(str)
    """
    Identifier of the document associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    action: Reference[Self, TaskPollAction | str] = Reference(
        TaskPollAction | str, init=False
    )
    """What the task does."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskCalendarItipContents(DataType):
    from_: Reference[Self, str] = Reference(str, init=False)
    """Email address of the sender of the iTIP message."""
    to: DictReference[Self, str, bool] = DictReference(str, bool, init=False)
    """Email addresses of the recipients of the iTIP message."""
    is_from_organizer: Reference[Self, bool] = Reference(bool, init=False)
    """Indicates whether the sender is the organizer of the calendar event."""
    from_name: NullReference[Self, str] = NullReference(str, init=False)
    """Display name of the sender, taken from the iTIP message."""
    summary: Reference[Self, str] = Reference(str, init=False)
    """Summary of the calendar event associated with the iTIP message."""
    i_calendar_data: Reference[Self, str] = Reference(str, init=False)
    """iCalendar data associated with the iTIP message."""


class TaskCalendarItipMessage(DataType):
    """Calendar iTIP message."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["CalendarItipMessage"]] = Reference(
        Literal["CalendarItipMessage"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    account_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the account associated with this task.

    It can't be changed once the object is created.
    """
    document_id: Reference[Self, str] = Reference(str)
    """
    Identifier of the document associated with this task.

    It can't be changed once the object is created.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    messages: DictReference[Self, str, TaskCalendarItipContents] = DictReference(
        str, TaskCalendarItipContents, init=False
    )
    """List of iTIP messages associated with this task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class TaskBlobRecodeEncryptionKeep(DataType):
    """Leave as is."""

    data_type: Reference[Self, Literal["Keep"]] = Reference(
        Literal["Keep"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class TaskBlobRecodeEncryptionDisable(DataType):
    """Disable encryption."""

    data_type: Reference[Self, Literal["Disable"]] = Reference(
        Literal["Disable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class TaskBlobRecodeKey(DataType):
    """Encrypt with a key."""

    data_type: Reference[Self, Literal["Encrypt"]] = Reference(
        Literal["Encrypt"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key_id: Reference[Self, ID] = Reference(ID)
    """Key used to encrypt each blob."""


class TaskBlobRecode(DataType):
    """Rewrite stored blobs with new compression and encryption settings."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["BlobRecode"]] = Reference(
        Literal["BlobRecode"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    compression: Reference[Self, TaskBlobRecodeCompression | str] = Reference(
        TaskBlobRecodeCompression | str, default=TaskBlobRecodeCompression.KEEP
    )
    """
    Compression to apply to each blob.

    It can't be changed once the object is created.
    """
    encryption: Reference[Self, TaskBlobRecodeEncryption] = Reference(
        TaskBlobRecodeEncryption, default=...
    )
    """
    Encryption to apply to each blob.

    It can't be changed once the object is created.
    """
    shard_index: NullReference[Self, int] = NullReference(int, default=None)
    """
    Index of the blob shard to recode; when empty, the task schedules one task per
    shard.
    """
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, default=...)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""


class Task(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Represents a background task scheduled for execution."""

    __data_type_name__: ClassVar[str] = "x:Task"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "CalendarAlarmEmail",
            "CalendarAlarmNotification",
            "CalendarItipMessage",
            "MergeThreads",
            "DmarcReport",
            "TlsReport",
            "RestoreArchivedItem",
            "DestroyAccount",
            "AccountMaintenance",
            "TenantMaintenance",
            "StoreMaintenance",
            "SpamFilterMaintenance",
            "AcmeRenewal",
            "DkimManagement",
            "DnsManagement",
            "ShareRevokeCleanup",
            "DmarcReportWindow",
            "TlsReportWindow",
            "ExternalPublicKeyMaintenance",
            "BlobRecode",
            "BookingMessage",
            "BookingTimeout",
            "PollMessage",
        ],
    ] = Reference(
        Literal[
            "CalendarAlarmEmail",
            "CalendarAlarmNotification",
            "CalendarItipMessage",
            "MergeThreads",
            "DmarcReport",
            "TlsReport",
            "RestoreArchivedItem",
            "DestroyAccount",
            "AccountMaintenance",
            "TenantMaintenance",
            "StoreMaintenance",
            "SpamFilterMaintenance",
            "AcmeRenewal",
            "DkimManagement",
            "DnsManagement",
            "ShareRevokeCleanup",
            "DmarcReportWindow",
            "TlsReportWindow",
            "ExternalPublicKeyMaintenance",
            "BlobRecode",
            "BookingMessage",
            "BookingTimeout",
            "PollMessage",
        ],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    status: Reference[Self, TaskStatus] = Reference(TaskStatus, init=False)
    """Current status of the task."""
    due: NullReference[Self, UTCDate] = NullReference(UTCDate, init=False)
    """Due date and time for the task."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[TaskVariant]]:
        """
        Fetch Task objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[TaskVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, TaskVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy Task objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
