# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.enums import Permission


class Role(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Role` object.

    Defines a named set of permissions that can be assigned to accounts and groups.
    """

    __data_type_name__: ClassVar[str] = "x:Role"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    description: Reference[Self, str] = Reference(str)
    """Description of the role."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this role belongs to.

    Enterprise feature.
    """
    role_ids: DictReference[Self, ID, bool] = DictReference(ID, bool, default=...)
    """List of roles this role extends."""
    enabled_permissions: DictReference[Self, Permission | str, bool] = DictReference(
        Permission | str, bool, default=...
    )
    """List of permissions that are explicitly enabled."""
    disabled_permissions: DictReference[Self, Permission | str, bool] = DictReference(
        Permission | str, bool, default=...
    )
    """
    List of permissions that are explicitly disabled, even if they would be inherited
    through other roles or groups. This takes precedence over enabled permissions.
    """
