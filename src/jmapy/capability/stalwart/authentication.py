# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)


class PasswordHashAlgorithm(StrEnum):
    ARGON2ID = "argon2id"
    """Argon2id."""
    BCRYPT = "bcrypt"
    """Bcrypt."""
    SCRYPT = "scrypt"
    """Scrypt."""
    PBKDF2 = "pbkdf2"
    """Pbkdf2."""


class PasswordStrength(StrEnum):
    ZERO = "zero"
    """Too guessable: risky password. (guesses < 10^3)."""
    ONE = "one"
    """Very guessable: protection from throttled online attacks. (guesses < 10^6)."""
    TWO = "two"
    """
    Somewhat guessable: protection from unthrottled online attacks. (guesses < 10^8).
    """
    THREE = "three"
    """
    Safely unguessable: moderate protection from offline slow-hash scenario. (guesses <
    10^10).
    """
    FOUR = "four"
    """
    Very unguessable: strong protection from offline slow-hash scenario. (guesses >=
    10^10).
    """


class Authentication(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Authentication` object.

    Configures authentication settings including password policies and default roles.
    """

    __data_type_name__: ClassVar[str] = "x:Authentication"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    directory_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    External directory used for authentication, or null to use the internal directory.
    """
    password_hash_algorithm: Reference[Self, PasswordHashAlgorithm | str] = Reference(
        PasswordHashAlgorithm | str, default=PasswordHashAlgorithm.ARGON2ID
    )
    """
    Password hashing algorithm to use for storing user passwords in the internal
    directory.
    """
    min_password_length: Reference[Self, int] = Reference(int, default=8)
    """Minimum length for user passwords in the internal directory."""
    max_password_length: Reference[Self, int] = Reference(int, default=128)
    """Maximum length for user passwords in the internal directory."""
    min_password_strength: Reference[Self, PasswordStrength | str] = Reference(
        PasswordStrength | str, default=PasswordStrength.THREE
    )
    """
    Minimum strength for user passwords in the internal directory, calculated using the
    zxcvbn algorithm.
    """
    password_default_expiry: NullReference[Self, int] = NullReference(int, default=None)
    """
    Default expiration time for user passwords in the internal directory, after which
    the user will be required to change their password.

    In milliseconds.
    """
    default_user_role_ids: DictReference[Self, ID, bool] = DictReference(
        ID, bool, default=...
    )
    """Default roles to assign for accounts."""
    default_group_role_ids: DictReference[Self, ID, bool] = DictReference(
        ID, bool, default=...
    )
    """Default roles to assign for groups."""
    default_admin_role_ids: DictReference[Self, ID, bool] = DictReference(
        ID, bool, default=...
    )
    """Default roles to assign for administrators."""
    default_tenant_role_ids: DictReference[Self, ID, bool] = DictReference(
        ID, bool, default=...
    )
    """
    Default roles to assign for tenants in multi-tenant environments.

    Enterprise feature.
    """
    max_app_passwords: NullReference[Self, int] = NullReference(int, default=5)
    """The default maximum number of app passwords a user can create."""
    max_api_keys: NullReference[Self, int] = NullReference(int, default=5)
    """The default maximum number of API keys a user can create."""
    max_passkeys: NullReference[Self, int] = NullReference(int, default=10)
    """The default maximum number of passkeys a user can register."""
