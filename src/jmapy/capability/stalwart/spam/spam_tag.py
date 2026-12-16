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
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type

type SpamTagVariant = Annotated[
    Annotated[SpamTagScore, Tag("Score")]
    | Annotated[SpamTagAction, Tag("Discard")]
    | Annotated[SpamTagAction, Tag("Reject")],
    BY_TYPE,
]
"""SpamTag of any variant, by its `@type`."""


class SpamTagScore(DataType):
    """Assign Score."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Score"]] = Reference(
        Literal["Score"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    tag: Reference[Self, str] = Reference(str)
    """The spam tag name."""
    score: Reference[Self, float] = Reference(float, default=0.0)
    """The score for the tag."""


class SpamTagAction(DataType):
    """Discard or Reject."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Discard", "Reject"]] = Reference(
        Literal["Discard", "Reject"], attr_name="@type"
    )
    """The variant this is, its `@type`."""
    tag: Reference[Self, str] = Reference(str)
    """The spam tag name."""


class SpamTag(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a score or action assigned to a spam classification tag."""

    __data_type_name__: ClassVar[str] = "x:SpamTag"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Score", "Discard", "Reject"]] = Reference(
        Literal["Score", "Discard", "Reject"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    tag: Reference[Self, str] = Reference(str, init=False)
    """The spam tag name."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[SpamTagVariant]]:
        """
        Fetch SpamTag objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[SpamTagVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, SpamTagVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy SpamTag objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
