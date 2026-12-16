# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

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
from jmapy.capability.stalwart.common import Rate, SecretKeyOptional


class AiOpenAiProfile(StrEnum):
    OPEN_AI = "OpenAi"
    """OpenAI."""
    AZURE = "Azure"
    """Azure OpenAI."""
    VLLM = "Vllm"
    """vLLM."""
    LLAMA_CPP = "LlamaCpp"
    """llama.cpp."""
    GENERIC = "Generic"
    """Generic."""


class AiReasoning(StrEnum):
    DEFAULT = "Default"
    """Provider default."""
    OFF = "Off"
    """Off."""
    LOW = "Low"
    """Low."""
    MEDIUM = "Medium"
    """Medium."""
    HIGH = "High"
    """High."""


type AiModelVariant = Annotated[
    Annotated[AiModelOpenAi, Tag("OpenAi")]
    | Annotated[AiModelAnthropic, Tag("Anthropic")]
    | Annotated[AiModelGemini, Tag("Gemini")]
    | Annotated[AiModelOllama, Tag("Ollama")]
    | Annotated[AiModelTypeSafe, Tag("TypeSafe")],
    BY_TYPE,
]
"""AiModel of any variant, by its `@type`."""


class AiModelOpenAi(DataType):
    """OpenAI compatible."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["OpenAi"]] = Reference(
        Literal["OpenAi"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """Short name used to reference this model."""
    model: Reference[Self, str] = Reference(str)
    """Model identifier sent to the provider."""
    profile: Reference[Self, AiOpenAiProfile | str] = Reference(
        AiOpenAiProfile | str, default=AiOpenAiProfile.OPEN_AI
    )
    """
    Server profile, which selects the token limit parameter, the structured output
    format and the authentication header.
    """
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Base URL of the provider API. When empty, the provider's default URL is used."""
    api_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """API key sent to the provider using its native authentication header."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to accept invalid TLS certificates from the endpoint."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in requests to the provider."""
    max_output_tokens: Reference[Self, int] = Reference(int, default=4096)
    """
    Maximum number of tokens the model may generate, including reasoning tokens. The
    spam classifier uses its own smaller limit.
    """
    temperature: NullReference[Self, float] = NullReference(float, default=None)
    """
    Sampling temperature. When empty, the parameter is omitted and the provider default
    is used.
    """
    reasoning: Reference[Self, AiReasoning | str] = Reference(
        AiReasoning | str, default=AiReasoning.DEFAULT
    )
    """Reasoning effort requested from the model."""
    logprobs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to request token log probabilities and use them as the classifier
    confidence.
    """
    extra_parameters: NullReference[Self, str] = NullReference(str, default=None)
    """JSON object whose members are merged into every request body."""
    timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    Maximum time to wait for a single response from the endpoint.

    In milliseconds.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=16)
    """Maximum number of requests sent to this model at the same time."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    Maximum number of requests sent to this model within the rate period, spaced evenly.
    When empty, no rate limit is applied.
    """


class AiModelAnthropic(DataType):
    """Anthropic."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Anthropic"]] = Reference(
        Literal["Anthropic"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """Short name used to reference this model."""
    model: Reference[Self, str] = Reference(str)
    """Model identifier sent to the provider."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Base URL of the provider API. When empty, the provider's default URL is used."""
    api_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """API key sent to the provider using its native authentication header."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to accept invalid TLS certificates from the endpoint."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in requests to the provider."""
    max_output_tokens: Reference[Self, int] = Reference(int, default=4096)
    """
    Maximum number of tokens the model may generate, including reasoning tokens. The
    spam classifier uses its own smaller limit.
    """
    temperature: NullReference[Self, float] = NullReference(float, default=None)
    """
    Sampling temperature. When empty, the parameter is omitted and the provider default
    is used.
    """
    reasoning: Reference[Self, AiReasoning | str] = Reference(
        AiReasoning | str, default=AiReasoning.DEFAULT
    )
    """Reasoning effort requested from the model."""
    extra_parameters: NullReference[Self, str] = NullReference(str, default=None)
    """JSON object whose members are merged into every request body."""
    timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    Maximum time to wait for a single response from the endpoint.

    In milliseconds.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=16)
    """Maximum number of requests sent to this model at the same time."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    Maximum number of requests sent to this model within the rate period, spaced evenly.
    When empty, no rate limit is applied.
    """


class AiModelGemini(DataType):
    """Google Gemini."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Gemini"]] = Reference(
        Literal["Gemini"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """Short name used to reference this model."""
    model: Reference[Self, str] = Reference(str)
    """Model identifier sent to the provider."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Base URL of the provider API. When empty, the provider's default URL is used."""
    api_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """API key sent to the provider using its native authentication header."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to accept invalid TLS certificates from the endpoint."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in requests to the provider."""
    max_output_tokens: Reference[Self, int] = Reference(int, default=4096)
    """
    Maximum number of tokens the model may generate, including reasoning tokens. The
    spam classifier uses its own smaller limit.
    """
    temperature: NullReference[Self, float] = NullReference(float, default=None)
    """
    Sampling temperature. When empty, the parameter is omitted and the provider default
    is used.
    """
    reasoning: Reference[Self, AiReasoning | str] = Reference(
        AiReasoning | str, default=AiReasoning.DEFAULT
    )
    """Reasoning effort requested from the model."""
    logprobs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to request token log probabilities and use them as the classifier
    confidence.
    """
    extra_parameters: NullReference[Self, str] = NullReference(str, default=None)
    """JSON object whose members are merged into every request body."""
    timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    Maximum time to wait for a single response from the endpoint.

    In milliseconds.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=16)
    """Maximum number of requests sent to this model at the same time."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    Maximum number of requests sent to this model within the rate period, spaced evenly.
    When empty, no rate limit is applied.
    """


class AiModelOllama(DataType):
    """Ollama."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Ollama"]] = Reference(
        Literal["Ollama"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """Short name used to reference this model."""
    model: Reference[Self, str] = Reference(str)
    """Model identifier sent to the provider."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Base URL of the provider API. When empty, the provider's default URL is used."""
    api_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """API key sent to the provider using its native authentication header."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to accept invalid TLS certificates from the endpoint."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in requests to the provider."""
    max_output_tokens: Reference[Self, int] = Reference(int, default=4096)
    """
    Maximum number of tokens the model may generate, including reasoning tokens. The
    spam classifier uses its own smaller limit.
    """
    temperature: NullReference[Self, float] = NullReference(float, default=None)
    """
    Sampling temperature. When empty, the parameter is omitted and the provider default
    is used.
    """
    reasoning: Reference[Self, AiReasoning | str] = Reference(
        AiReasoning | str, default=AiReasoning.DEFAULT
    )
    """Reasoning effort requested from the model."""
    logprobs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to request token log probabilities and use them as the classifier
    confidence.
    """
    keep_alive: NullReference[Self, int] = NullReference(int, default=None)
    """
    How long Ollama keeps the model loaded after a request. When empty, the server
    default is used.

    In milliseconds.
    """
    extra_parameters: NullReference[Self, str] = NullReference(str, default=None)
    """JSON object whose members are merged into every request body."""
    timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    Maximum time to wait for a single response from the endpoint.

    In milliseconds.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=16)
    """Maximum number of requests sent to this model at the same time."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    Maximum number of requests sent to this model within the rate period, spaced evenly.
    When empty, no rate limit is applied.
    """


class AiModelTypeSafe(DataType):
    """TypeSafe."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["TypeSafe"]] = Reference(
        Literal["TypeSafe"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str)
    """Short name used to reference this model."""
    model: Reference[Self, str] = Reference(str)
    """Model identifier sent to the provider."""
    url: NullReference[Self, str] = NullReference(str, default=None)
    """Base URL of the provider API. When empty, the provider's default URL is used."""
    api_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, default=...
    )
    """API key sent to the provider using its native authentication header."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to accept invalid TLS certificates from the endpoint."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in requests to the provider."""
    timeout: Reference[Self, int] = Reference(int, default=60000)
    """
    Maximum time to wait for a single response from the endpoint.

    In milliseconds.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, default=16)
    """Maximum number of requests sent to this model at the same time."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, default=None)
    """
    Maximum number of requests sent to this model within the rate period, spaced evenly.
    When empty, no rate limit is applied.
    """


class AiModel(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:AiModel` object.

    Defines an AI model endpoint used by AI-assisted features such as the spam
    classifier and the Sieve llm_prompt function.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:AiModel"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self, Literal["OpenAi", "Anthropic", "Gemini", "Ollama", "TypeSafe"]
    ] = Reference(
        Literal["OpenAi", "Anthropic", "Gemini", "Ollama", "TypeSafe"],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    name: Reference[Self, str] = Reference(str, init=False)
    """Short name used to reference this model."""
    model: Reference[Self, str] = Reference(str, init=False)
    """Model identifier sent to the provider."""
    url: NullReference[Self, str] = NullReference(str, init=False)
    """Base URL of the provider API. When empty, the provider's default URL is used."""
    api_key: Reference[Self, SecretKeyOptional] = Reference(
        SecretKeyOptional, init=False
    )
    """API key sent to the provider using its native authentication header."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, init=False)
    """Whether to accept invalid TLS certificates from the endpoint."""
    http_headers: DictReference[Self, str, str] = DictReference(str, str, init=False)
    """Additional headers to include in requests to the provider."""
    timeout: Reference[Self, int] = Reference(int, init=False)
    """
    Maximum time to wait for a single response from the endpoint.

    In milliseconds.
    """
    max_concurrent_requests: Reference[Self, int] = Reference(int, init=False)
    """Maximum number of requests sent to this model at the same time."""
    rate_limit: NullReference[Self, Rate] = NullReference(Rate, init=False)
    """
    Maximum number of requests sent to this model within the rate period, spaced evenly.
    When empty, no rate limit is applied.
    """

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[AiModelVariant]]:
        """
        Fetch AiModel objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[AiModelVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, AiModelVariant] | DictReference[Any, ID, Any] | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy AiModel objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
