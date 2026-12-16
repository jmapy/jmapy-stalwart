# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, GettableData, NullReference, QueryableData, Reference


class BookingSlot(GettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:BookingSlot` object.

    A time a booking page offers for one meeting length, computed on every query and
    never stored. Query with pageId, duration and a start range no wider than the
    booking slot range setting, optionally leaving one booking of the page out of the
    calculation. The id carries the start, the length and the seats left when queried;
    get returns them without checking again.
    """

    __data_type_name__: ClassVar[str] = "x:BookingSlot"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    start: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Start of the offered time."""
    end: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """End of the offered time."""
    seats_left: NullReference[Self, int] = NullReference(int, init=False)
    """
    Seats still free in this group session when queried; empty for pages that are not
    group pages.
    """
    duration: NullReference[Self, int] = NullReference(int, init=False)
    """
    Meeting length, in whole minutes: one of the page's lengths, or the excluded
    booking's own length. Query filter only, never returned.

    In milliseconds.
    """
    exclude_booking_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """
    Booking of the same page left out of the calculation, so that its own time counts as
    free when approving or moving it. Query filter only, never returned.
    """
    page_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """Booking page whose times are listed. Query filter only, never returned."""
