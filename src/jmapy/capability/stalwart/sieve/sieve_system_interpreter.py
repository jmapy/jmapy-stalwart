# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class SieveSystemInterpreter(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the system-level Sieve script interpreter settings and limits."""

    __data_type_name__: ClassVar[str] = "x:SieveSystemInterpreter"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    default_from_name: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Default name to use for the from field in email notifications sent from a Sieve
    script.
    """
    default_from_address: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """
    Default email address to use for the from field in email notifications sent from a
    Sieve script.
    """
    default_return_path: Reference[Self, Expression] = Reference(
        Expression, default=...
    )
    """Default return path to use in email notifications sent from a Sieve script."""
    dkim_sign_domain: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Which domain's DKIM signatures to use when signing the email notifications sent from
    a Sieve script.
    """
    message_id_hostname: NullReference[Self, str] = NullReference(str, default=None)
    """
    Override the default local hostname to use when generating a Message-Id header.
    """
    no_capability_check: Reference[Self, bool] = Reference(bool, default=True)
    """
    If enabled, language extensions can be used without being explicitly declared using
    the require statement.
    """
    max_redirects: Reference[Self, int] = Reference(int, default=3)
    """Maximum number of redirects."""
    max_out_messages: Reference[Self, int] = Reference(int, default=5)
    """Maximum number of outgoing messages."""
    max_received_headers: Reference[Self, int] = Reference(int, default=50)
    """Maximum number of received headers."""
    max_cpu_cycles: Reference[Self, int] = Reference(int, default=1048576)
    """Maximum number CPU cycles a script can use."""
    max_nested_includes: Reference[Self, int] = Reference(int, default=5)
    """Maximum number of nested includes."""
    duplicate_expiry: Reference[Self, int] = Reference(int, default=604800000)
    """
    Default expiration time for IDs stored by the duplicate extension from trusted
    scripts.

    In milliseconds.
    """
    max_var_size: Reference[Self, int] = Reference(int, default=52428800)
    """Maximum size of a variable."""
