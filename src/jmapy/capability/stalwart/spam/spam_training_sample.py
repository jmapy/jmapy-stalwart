# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import (
    DataType,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)


class SpamTrainingSample(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Stores an email sample used for spam classifier training."""

    __data_type_name__: ClassVar[str] = "x:SpamTrainingSample"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    blob_id: Reference[Self, ID] = Reference(ID)
    """
    Reference to the stored message content.

    It can't be changed once the object is created.
    """
    account_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier of the account associated with this training sample.

    It can't be changed once the object is created.
    """
    is_spam: Reference[Self, bool] = Reference(bool, default=...)
    """
    Indicates whether the sample is spam (true) or ham (false).

    It can't be changed once the object is created.
    """
    delete_after_use: Reference[Self, bool] = Reference(bool, default=...)
    """
    Indicates whether the training sample should be deleted after being used for
    training.

    It can't be changed once the object is created.
    """
    from_: Reference[Self, str] = Reference(str, init=False)
    """
    Email address of the sender of the message associated with this training sample.
    """
    subject: Reference[Self, str] = Reference(str, init=False)
    """Subject of the message associated with this training sample."""
    expires_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Timestamp when the training sample is scheduled to expire."""
