# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE
from jmapy.capability.stalwart.common import S3Store
from jmapy.capability.stalwart.enums import CompressionAlgo


class BackupVerifyMode(StrEnum):
    NONE = "none"
    """Do not verify."""
    SIZE = "size"
    """Check that every file was written with the expected size."""
    FULL = "full"
    """Read every file back and check its contents."""


type Cron = Annotated[
    Annotated[CronDaily, Tag("Daily")]
    | Annotated[CronWeekly, Tag("Weekly")]
    | Annotated[CronHourly, Tag("Hourly")],
    BY_TYPE,
]


type BackupTarget = Annotated[
    Annotated[BackupTargetDisabled, Tag("Disabled")]
    | Annotated[BackupTargetFileSystem, Tag("FileSystem")]
    | Annotated[S3Store, Tag("S3")],
    BY_TYPE,
]


class CronDaily(DataType):
    """Every day."""

    data_type: Reference[Self, Literal["Daily"]] = Reference(
        Literal["Daily"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    hour: Reference[Self, int] = Reference(int, default=0)
    """Hour."""
    minute: Reference[Self, int] = Reference(int, default=0)
    """Minute."""


class CronWeekly(DataType):
    """Every week."""

    data_type: Reference[Self, Literal["Weekly"]] = Reference(
        Literal["Weekly"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    day: Reference[Self, int] = Reference(int, default=0)
    """Day."""
    hour: Reference[Self, int] = Reference(int, default=0)
    """Hour."""
    minute: Reference[Self, int] = Reference(int, default=0)
    """Minute."""


class CronHourly(DataType):
    """Every hour."""

    data_type: Reference[Self, Literal["Hourly"]] = Reference(
        Literal["Hourly"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    minute: Reference[Self, int] = Reference(int, default=0)
    """Minute."""


class BackupTargetDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class BackupTargetFileSystem(DataType):
    """Directory."""

    data_type: Reference[Self, Literal["FileSystem"]] = Reference(
        Literal["FileSystem"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    path: Reference[Self, str] = Reference(str)
    """
    Directory where backups are written; it should be on a different disk from the data
    store.
    """


class DataRetention(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures data retention policies, expunge schedules, and archival settings."""

    __data_type_name__: ClassVar[str] = "x:DataRetention"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    archive_deleted_accounts_for: NullReference[Self, int] = NullReference(
        int, default=None
    )
    """
    How long to keep deleted accounts in the archive before they are permanently
    deleted. If null, deleted accounts will be permanently deleted immediately.

    In milliseconds. Enterprise feature.
    """
    archive_deleted_contacts_for: NullReference[Self, int] = NullReference(
        int, default=None
    )
    """
    How long to keep deleted contact cards in the archive before they are permanently
    deleted. If null, deleted contact cards will not be archived and will be permanently
    deleted immediately.

    In milliseconds. Enterprise feature.
    """
    archive_deleted_emails_for: NullReference[Self, int] = NullReference(
        int, default=None
    )
    """
    How long to keep deleted email messages in the archive before they are permanently
    deleted. If null, deleted messages will not be archived and will be permanently
    deleted immediately.

    In milliseconds. Enterprise feature.
    """
    archive_deleted_events_for: NullReference[Self, int] = NullReference(
        int, default=None
    )
    """
    How long to keep deleted calendar events in the archive before they are permanently
    deleted. If null, deleted events will not be archived and will be permanently
    deleted immediately.

    In milliseconds. Enterprise feature.
    """
    archive_deleted_files_for: NullReference[Self, int] = NullReference(
        int, default=None
    )
    """
    How long to keep deleted files in the archive before they are permanently deleted.
    If null, deleted files will not be archived and will be permanently deleted
    immediately.

    In milliseconds. Enterprise feature.
    """
    archive_deleted_scripts_for: NullReference[Self, int] = NullReference(
        int, default=None
    )
    """
    How long to keep deleted Sieve scripts in the archive before they are permanently
    deleted. If null, deleted Sieve scripts will not be archived and will be permanently
    deleted immediately.

    In milliseconds. Enterprise feature.
    """
    backup_compression: Reference[Self, CompressionAlgo | str] = Reference(
        CompressionAlgo | str, default=CompressionAlgo.ZSTD
    )
    """Compression applied to backup files."""
    backup_encryption_key: NullReference[Self, ID] = NullReference(ID, default=None)
    """Key used to encrypt backup files. If empty, backups are not encrypted."""
    backup_schedule: Reference[Self, Cron] = Reference(Cron, default=...)
    """When to back up the data store. Ignored when backups are disabled."""
    backup_target: Reference[Self, BackupTarget] = Reference(BackupTarget, default=...)
    """
    Where data store backups are written. Backups are supported for RocksDB and SQLite
    data stores only.
    """
    backup_verify: Reference[Self, BackupVerifyMode | str] = Reference(
        BackupVerifyMode | str, default=BackupVerifyMode.SIZE
    )
    """
    How to verify each backup after it is written. For S3 destinations, the backup is
    first written and verified in a temporary directory next to the data store.
    """
    blob_cleanup_schedule: Reference[Self, Cron] = Reference(Cron, default=...)
    """
    When to delete blobs that are no longer referenced, such as expired uploads and the
    contents of deleted messages. Expects a cron expression.
    """
    data_cleanup_schedule: Reference[Self, Cron] = Reference(Cron, default=...)
    """How often to purge the data store. Expects a cron expression."""
    expunge_schedule: Reference[Self, Cron] = Reference(Cron, default=...)
    """Specifies when to run the auto-expunge process."""
    expunge_scheduling_inbox_after: NullReference[Self, int] = NullReference(
        int, default=2592000000
    )
    """
    Sets the duration after which the iTIP inbox will automatically expunge old
    messages.

    In milliseconds.
    """
    expunge_share_notify_after: NullReference[Self, int] = NullReference(
        int, default=2592000000
    )
    """
    Specifies the duration for which the JMAP share notification history is retained
    before it is automatically purged.

    In milliseconds.
    """
    expunge_submissions_after: NullReference[Self, int] = NullReference(
        int, default=259200000
    )
    """
    How long to keep sent e-mail submissions before auto-expunging.

    In milliseconds.
    """
    expunge_trash_after: NullReference[Self, int] = NullReference(
        int, default=2592000000
    )
    """
    How long to keep messages in the Trash and Junk Mail folders before auto-expunging.

    In milliseconds.
    """
    hold_bookings_for: NullReference[Self, int] = NullReference(int, default=2678400000)
    """
    How long booking records (booker details, answers, manage links) are kept after the
    meeting ends. The calendar event stays in the host calendar. When empty, records are
    kept until deleted.
    """
    hold_metrics_for: NullReference[Self, int] = NullReference(int, default=7776000000)
    """
    How long to keep metrics history before it is permanently deleted.

    In milliseconds. Enterprise feature.
    """
    hold_mta_reports_for: NullReference[Self, int] = NullReference(
        int, default=2592000000
    )
    """
    The duration for which MTA reports should be stored before being deleted, or None to
    disable storage.

    In milliseconds.
    """
    hold_polls_for: NullReference[Self, int] = NullReference(int, default=2592000000)
    """
    How long polls and their responses are kept after the poll is closed or cancelled,
    or after the end of the meeting once a time is chosen. Open polls are kept. When
    empty, polls are kept until deleted.
    """
    hold_traces_for: NullReference[Self, int] = NullReference(int, default=2592000000)
    """
    How long to keep message delivery history before it is permanently deleted.

    In milliseconds. Enterprise feature.
    """
    max_changes_history: NullReference[Self, int] = NullReference(int, default=10000)
    """
    How many changes to keep in the history for each account. This is used to determine
    the changes that have occurred since the last time the client requested changes.
    """
    metrics_collection_interval: Reference[Self, Cron] = Reference(Cron, default=...)
    """
    Specifies how often to collect metrics history.

    Enterprise feature.
    """
