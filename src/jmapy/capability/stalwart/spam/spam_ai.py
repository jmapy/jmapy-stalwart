# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import Expression


class SpamAiMode(StrEnum):
    AUTOMATIC = "Automatic"
    """Score the verdict."""
    SHADOW = "Shadow"
    """Log the verdict without scoring it."""


type SpamAiVariant = Annotated[
    Annotated[SpamAiDisable, Tag("Disable")]
    | Annotated[SpamAiProperties, Tag("Enable")],
    BY_TYPE,
]
"""SpamAi of any variant, by its `@type`."""


type SpamAiLearn = Annotated[
    Annotated[SpamAiLearnDisable, Tag("Disable")]
    | Annotated[SpamAiLearnProperties, Tag("Enable")],
    BY_TYPE,
]


type SpamAiWebSearch = Annotated[
    Annotated[SpamAiWebSearchDisable, Tag("Disable")],
    BY_TYPE,
]


class SpamAiDisable(DataType):
    """Disabled."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Disable"]] = Reference(
        Literal["Disable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SpamAiTier(DataType):
    model_id: Reference[Self, ID] = Reference(ID)
    """The AI model to query."""
    escalate_below: Reference[Self, float] = Reference(float, default=0.3)
    """Run the next tier when the confidence of this tier is below this value."""
    escalate_on: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Run the next tier when this tier returns one of these categories."""


class SpamAiCategory(DataType):
    name: Reference[Self, str] = Reference(str)
    """Category name, used in the tag names."""
    description: Reference[Self, str] = Reference(str)
    """What messages belong to this category."""
    includes: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Examples of messages in this category."""


class SpamAiSignal(DataType):
    name: Reference[Self, str] = Reference(str)
    """Signal name, used in the tag name."""
    question: Reference[Self, str] = Reference(str)
    """Question about the message; a yes answer means the signal is present."""


class SpamAiLearnDisable(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disable"]] = Reference(
        Literal["Disable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SpamAiLearnProperties(DataType):
    """Enabled."""

    data_type: Reference[Self, Literal["Enable"]] = Reference(
        Literal["Enable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    min_probability: Reference[Self, float] = Reference(float, default=0.95)
    """Minimum verdict probability required to use the message as a training sample."""
    sample_rate: Reference[Self, float] = Reference(float, default=0.1)
    """Fraction of eligible messages used as training samples."""


class SpamAiWebSearchDisable(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disable"]] = Reference(
        Literal["Disable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class SpamAiProperties(DataType):
    """Enabled."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Enable"]] = Reference(
        Literal["Enable"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    mode: Reference[Self, SpamAiMode | str] = Reference(
        SpamAiMode | str, default=SpamAiMode.AUTOMATIC
    )
    """
    Whether the classifier verdict is scored or only logged and added to the headers.
    """
    condition: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Expression evaluated after the statistical classifier and the rules that do not
    depend on AI tags. The classifier runs only when it returns true.
    """
    tiers: DictReference[Self, str, SpamAiTier] = DictReference(
        str, SpamAiTier, default=...
    )
    """
    Models to query in order. A tier only runs when the previous tier was uncertain or
    returned one of its escalation categories.
    """
    instructions: Reference[Self, str] = Reference(str, default=...)
    """
    Instructions sent to generative models as the system prompt.

    Its default is a long text built into Stalwart.
    """
    categories: DictReference[Self, str, SpamAiCategory] = DictReference(
        str, SpamAiCategory, default=...
    )
    """
    Categories the classifier chooses from. Each category produces the tags
    AI_<CATEGORY>_HIGH, AI_<CATEGORY>_MEDIUM and AI_<CATEGORY>_LOW.
    """
    signals: DictReference[Self, str, SpamAiSignal] = DictReference(
        str, SpamAiSignal, default=...
    )
    """
    Yes or no questions answered for each message. Each signal produces the tag
    AI_<SIGNAL> when it is likely true.
    """
    explanation: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to ask generative models for a short explanation of the verdict."""
    bucket_high: Reference[Self, float] = Reference(float, default=0.85)
    """Minimum category probability for the HIGH tag."""
    bucket_medium: Reference[Self, float] = Reference(float, default=0.65)
    """
    Minimum category probability for the MEDIUM tag; lower probabilities produce the LOW
    tag.
    """
    uncertain_below: Reference[Self, float] = Reference(float, default=0.3)
    """
    Verdicts with a confidence below this value produce the AI_UNCERTAIN tag instead of
    a category tag.
    """
    verbal_high: Reference[Self, float] = Reference(float, default=0.9)
    """
    Probability assigned to a high confidence answer from a model without log
    probabilities.
    """
    verbal_medium: Reference[Self, float] = Reference(float, default=0.7)
    """
    Probability assigned to a medium confidence answer from a model without log
    probabilities.
    """
    verbal_low: Reference[Self, float] = Reference(float, default=0.55)
    """
    Probability assigned to a low confidence answer from a model without log
    probabilities.
    """
    add_header: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to add the X-Spam-AI header with the verdict."""
    max_input_chars: Reference[Self, int] = Reference(int, default=6000)
    """Maximum number of body characters sent to the model."""
    max_links: Reference[Self, int] = Reference(int, default=20)
    """Maximum number of links sent to the model."""
    max_attachments: Reference[Self, int] = Reference(int, default=10)
    """Maximum number of attachments sent to the model."""
    trim_quotes: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to remove quoted replies and signatures from the body before sending it.
    """
    include_auth: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to send the SPF, DKIM, DMARC and ARC results."""
    include_links: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to send link texts and destination hosts."""
    include_attachments: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to send attachment names and content types."""
    deadline: Reference[Self, int] = Reference(int, default=10000)
    """
    Maximum time the AI stage may take for one message, including retries and all tiers.

    In milliseconds.
    """
    breaker_threshold: Reference[Self, int] = Reference(int, default=5)
    """
    Number of consecutive failures after which a model is not queried until the cooldown
    expires.
    """
    breaker_cooldown: Reference[Self, int] = Reference(int, default=60000)
    """
    Time a model is skipped after the failure threshold is reached.

    In milliseconds.
    """
    learn: Reference[Self, SpamAiLearn] = Reference(SpamAiLearn, default=...)
    """Whether confident verdicts are used to train the statistical classifier."""
    web_search: Reference[Self, SpamAiWebSearch] = Reference(
        SpamAiWebSearch, default=...
    )
    """Web search provider used to describe unknown sender domains."""


class SpamAi(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Configures the AI spam classifier.

    Spam rules whose condition references an AI_ tag, directly or through a tag emitted
    by another such rule, run after the classifier; all other rules run before it. Rules
    that build tag names dynamically are not detected.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:SpamAi"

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
    ) -> MethodChain[GetResponse[SpamAiVariant]]:
        """
        Fetch SpamAi objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[SpamAiVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, SpamAiVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy SpamAi objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
