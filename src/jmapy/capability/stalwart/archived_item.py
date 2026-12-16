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


class ArchivedItemStatus(StrEnum):
    ARCHIVED = "archived"
    """Item is archived and available for restoration."""
    REQUEST_RESTORE = "requestRestore"
    """Request item restoration."""


type ArchivedItemVariant = Annotated[
    Annotated[ArchivedEmail, Tag("Email")]
    | Annotated[ArchivedFileNode, Tag("FileNode")]
    | Annotated[ArchivedCalendarEvent, Tag("CalendarEvent")]
    | Annotated[ArchivedContactCard, Tag("ContactCard")]
    | Annotated[ArchivedSieveScript, Tag("SieveScript")],
    BY_TYPE,
]
"""ArchivedItem of any variant, by its `@type`."""


class ArchivedEmail(DataType):
    """Archived Email message."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Email"]] = Reference(
        Literal["Email"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    from_: Reference[Self, str] = Reference(str)
    """
    Sender of the archived email message.

    It can't be changed once the object is created.
    """
    subject: Reference[Self, str] = Reference(str)
    """
    Subject of the archived email message.

    It can't be changed once the object is created.
    """
    blob_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the archived blob.

    It can't be changed once the object is created.
    """
    received_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Received date of the archived email message.

    It can't be changed once the object is created.
    """
    size: Reference[Self, int] = Reference(int, default=0)
    """
    Size of the archived email message.

    In bytes. It can't be changed once the object is created.
    """
    archived_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp when the item was archived.

    It can't be changed once the object is created.
    """
    archived_until: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp until which the archived item will be deleted permanently if not restored.
    """
    status: Reference[Self, ArchivedItemStatus | str] = Reference(
        ArchivedItemStatus | str, default=...
    )
    """Current status of the archived item."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """The account to which the archived item belongs."""


class ArchivedFileNode(DataType):
    """Archived File."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["FileNode"]] = Reference(
        Literal["FileNode"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Name of the archived file.

    It can't be changed once the object is created.
    """
    blob_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the archived blob.

    It can't be changed once the object is created.
    """
    archived_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp when the item was archived.

    It can't be changed once the object is created.
    """
    archived_until: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp until which the archived item will be deleted permanently if not restored.
    """
    status: Reference[Self, ArchivedItemStatus | str] = Reference(
        ArchivedItemStatus | str, default=...
    )
    """Current status of the archived item."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the archived file."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """The account to which the archived item belongs."""


class ArchivedCalendarEvent(DataType):
    """Archived Calendar Event."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["CalendarEvent"]] = Reference(
        Literal["CalendarEvent"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    title: Reference[Self, str] = Reference(str)
    """
    Title of the archived calendar event.

    It can't be changed once the object is created.
    """
    blob_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the archived blob.

    It can't be changed once the object is created.
    """
    start_time: NullReference[Self, UTCDate] = NullReference(UTCDate, default=None)
    """
    Start time of the archived calendar event.

    It can't be changed once the object is created.
    """
    archived_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp when the item was archived.

    It can't be changed once the object is created.
    """
    archived_until: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp until which the archived item will be deleted permanently if not restored.
    """
    status: Reference[Self, ArchivedItemStatus | str] = Reference(
        ArchivedItemStatus | str, default=...
    )
    """Current status of the archived item."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the archived calendar event."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """The account to which the archived item belongs."""


class ArchivedContactCard(DataType):
    """Archived Contact Card."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["ContactCard"]] = Reference(
        Literal["ContactCard"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    blob_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the archived blob.

    It can't be changed once the object is created.
    """
    name: NullReference[Self, str] = NullReference(str, default=None)
    """
    Full name of the archived contact card.

    It can't be changed once the object is created.
    """
    archived_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp when the item was archived.

    It can't be changed once the object is created.
    """
    archived_until: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp until which the archived item will be deleted permanently if not restored.
    """
    status: Reference[Self, ArchivedItemStatus | str] = Reference(
        ArchivedItemStatus | str, default=...
    )
    """Current status of the archived item."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Creation date of the archived contact card."""
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """The account to which the archived item belongs."""


class ArchivedSieveScript(DataType):
    """Archived Sieve Script."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["SieveScript"]] = Reference(
        Literal["SieveScript"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Name of the archived sieve script.

    It can't be changed once the object is created.
    """
    blob_id: Reference[Self, ID] = Reference(ID)
    """
    Identifier of the archived blob.

    It can't be changed once the object is created.
    """
    archived_at: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp when the item was archived.

    It can't be changed once the object is created.
    """
    archived_until: Reference[Self, UTCDate] = Reference(UTCDate, default=...)
    """
    Timestamp until which the archived item will be deleted permanently if not restored.
    """
    status: Reference[Self, ArchivedItemStatus | str] = Reference(
        ArchivedItemStatus | str, default=...
    )
    """Current status of the archived item."""
    created_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """
    Time the Sieve script was archived, as the server does not record when a script was
    created.
    """
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """The account to which the archived item belongs."""


class ArchivedItem(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Represents an archived item that can be restored.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:ArchivedItem"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal["Email", "FileNode", "CalendarEvent", "ContactCard", "SieveScript"],
    ] = Reference(
        Literal["Email", "FileNode", "CalendarEvent", "ContactCard", "SieveScript"],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    blob_id: Reference[Self, ID] = Reference(ID, init=False)
    """
    Identifier of the archived blob.

    It can't be changed once the object is created.
    """
    account_id: Reference[Self, ID] = Reference(ID, init=False)
    """The account to which the archived item belongs."""
    archived_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """
    Timestamp when the item was archived.

    It can't be changed once the object is created.
    """
    archived_until: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """
    Timestamp until which the archived item will be deleted permanently if not restored.
    """
    status: Reference[Self, ArchivedItemStatus | str] = Reference(
        ArchivedItemStatus | str, init=False
    )
    """Current status of the archived item."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[ArchivedItemVariant]]:
        """
        Fetch ArchivedItem objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[ArchivedItemVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, ArchivedItemVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy ArchivedItem objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
