# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    QueryableData,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import HttpAuth


class AiModelType(StrEnum):
    CHAT = "Chat"
    """Chat Completion."""
    TEXT = "Text"
    """Text Generation."""


class AiModel(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    Defines an AI model endpoint for LLM-based features.

    Enterprise feature.
    """

    __data_type_name__: ClassVar[str] = "x:AiModel"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """Short name for the AI Model."""
    url: Reference[Self, str] = Reference(str)
    """URL of the OpenAI compatible endpoint."""
    model: Reference[Self, str] = Reference(str)
    """The name of the AI model to use."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether Stalwart should connect to an endpoint that has an invalid TLS certificate.
    """
    model_type: Reference[Self, AiModelType | str] = Reference(
        AiModelType | str, default=AiModelType.CHAT
    )
    """API type."""
    temperature: Reference[Self, float] = Reference(float, default=0.7)
    """
    The temperature of the AI model, which controls the randomness of the output. A
    higher temperature will produce more random output.
    """
    http_auth: Reference[Self, HttpAuth] = Reference(HttpAuth, default=...)
    """The type of HTTP authentication to use."""
    timeout: Reference[Self, int] = Reference(int, default=120000)
    """
    Maximum amount of time that Stalwart will wait for a response from this endpoint.

    In milliseconds.
    """
    http_headers: DictReference[Self, str, str] = DictReference(str, str, default=...)
    """Additional headers to include in HTTP requests."""
