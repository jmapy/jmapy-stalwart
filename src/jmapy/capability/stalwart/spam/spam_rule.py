# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from collections.abc import Iterable, Mapping
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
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
from jmapy.capability.stalwart.common import Expression

type SpamRuleVariant = Annotated[
    Annotated[SpamRuleAny, Tag("Any")]
    | Annotated[SpamRuleUrl, Tag("Url")]
    | Annotated[SpamRuleDomain, Tag("Domain")]
    | Annotated[SpamRuleEmail, Tag("Email")]
    | Annotated[SpamRuleIp, Tag("Ip")]
    | Annotated[SpamRuleHeader, Tag("Header")]
    | Annotated[SpamRuleBody, Tag("Body")],
    BY_TYPE,
]
"""SpamRule of any variant, by its `@type`."""


class SpamRuleAny(DataType):
    """Any."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Any"]] = Reference(
        Literal["Any"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, default=500)
    """The priority of the rule."""


class SpamRuleUrl(DataType):
    """URL."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Url"]] = Reference(
        Literal["Url"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, default=500)
    """The priority of the rule."""


class SpamRuleDomain(DataType):
    """Domain."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Domain"]] = Reference(
        Literal["Domain"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, default=500)
    """The priority of the rule."""


class SpamRuleEmail(DataType):
    """E-mail."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Email"]] = Reference(
        Literal["Email"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, default=500)
    """The priority of the rule."""


class SpamRuleIp(DataType):
    """IP."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Ip"]] = Reference(
        Literal["Ip"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, default=500)
    """The priority of the rule."""


class SpamRuleHeader(DataType):
    """Header."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Header"]] = Reference(
        Literal["Header"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, default=500)
    """The priority of the rule."""


class SpamRuleBody(DataType):
    """Body."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Body"]] = Reference(
        Literal["Body"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """Expression that returns the tag to assign to the message."""
    description: NullReference[Self, str] = NullReference(str, default=None)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, default=500)
    """The priority of the rule."""


class SpamRule(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a spam filter rule for message classification."""

    __data_type_name__: ClassVar[str] = "x:SpamRule"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["Any", "Url", "Domain", "Email", "Ip", "Header", "Body"]
    ] = Reference(
        Literal["Any", "Url", "Domain", "Email", "Ip", "Header", "Body"],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    condition: Reference[Self, Expression] = Reference(Expression, init=False)
    """Expression that returns the tag to assign to the message."""
    name: Reference[Self, str] = Reference(str, init=False)
    """
    Short name for the rule.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, init=False)
    """Description for the rule."""
    enable: Reference[Self, bool] = Reference(bool, init=False)
    """Whether to enable this rule."""
    priority: Reference[Self, int] = Reference(int, init=False)
    """The priority of the rule."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[SpamRuleVariant]]:
        """
        Fetch SpamRule objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[SpamRuleVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, SpamRuleVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy SpamRule objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
