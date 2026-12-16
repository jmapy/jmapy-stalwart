# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData


class OtpAuth(DataType):
    otp_code: NullReference[Self, str] = NullReference(str, default=None)
    """OTP code for the account, required for credential changes."""
    otp_url: NullReference[Self, str] = NullReference(str, default=None)
    """OTP authentication URI for the account."""


class AccountPassword(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Password-based authentication credential."""

    __data_type_name__: ClassVar[str] = "x:AccountPassword"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    secret: NullReference[Self, str] = NullReference(str, default=None)
    """Secret value of the account."""
    current_secret: NullReference[Self, str] = NullReference(str, default=None)
    """The current secret value of the account, used for password verification."""
    otp_auth: Reference[Self, OtpAuth] = Reference(OtpAuth, default=...)
    """OTP authentication settings for the account."""
