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
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type

type SpamLlmVariant = Annotated[
    Annotated[SpamLlmDisable, Tag("Disable")]
    | Annotated[SpamLlmProperties, Tag("Enable")],
    BY_TYPE,
]
"""SpamLlm of any variant, by its `@type`."""


class SpamLlmDisable(DataType):
    """Disabled."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Disable"]] = Reference(
        Literal["Disable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SpamLlmProperties(DataType):
    """Enabled."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Enable"]] = Reference(
        Literal["Enable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    model_id: Reference[Self, ID] = Reference(ID)
    """The AI model to use for the LLM classifier."""
    prompt: Reference[Self, str] = Reference(str)
    """The prompt to use for the LLM classifier."""
    temperature: Reference[Self, float] = Reference(float, default=0.5)
    """The temperature to use for the LLM classifier."""
    separator: Reference[Self, str] = Reference(str, default=",")
    """The separator character used to parse the LLM response."""
    response_pos_category: Reference[Self, int] = Reference(int, default=0)
    """The position of the category field in the LLM response."""
    response_pos_confidence: NullReference[Self, int] = NullReference(int, default=1)
    """The position of the confidence field in the LLM response."""
    response_pos_explanation: NullReference[Self, int] = NullReference(int, default=2)
    """The position of the explanation field in the LLM response."""
    categories: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """The expected categories in the LLM response."""
    confidence: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """The expected confidence levels in the LLM response."""


class SpamLlm(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Configures the LLM-based spam classifier.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:SpamLlm"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Disable", "Enable"]] = Reference(
        Literal["Disable", "Enable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[SpamLlmVariant]]:
        """
        Fetch SpamLlm objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[SpamLlmVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, SpamLlmVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy SpamLlm objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
