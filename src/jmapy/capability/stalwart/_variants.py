# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
What the generated classes use to tell variants apart by their `@type`.

The generator copies this file into the package as it is.
"""

from collections.abc import Iterable
from typing import Any, cast

from jmapy.orm.base import ListReference, MethodChain, ReferenceBase
from pydantic import Discriminator


def _type_of(value: object) -> str | None:
    """Return the `@type` of `value`: an object from the server, or one made here."""
    if isinstance(value, dict):
        found = cast("dict[str, object]", value).get("@type")
    else:
        found = cast("dict[str, object]", getattr(value, "__dict__", {})).get("@type")
    return found if isinstance(found, str) else None


BY_TYPE = Discriminator(_type_of)
"""
Pick the class of a value of a union of variants by the value's `@type`.

A value without one, or with one the union doesn't have, is refused.
"""


def with_type(
    properties: Iterable[str | ReferenceBase[Any, Any]]
    | ListReference[Any, str]
    | None,
) -> list[str] | ListReference[Any, str] | None:
    """
    Add `@type` to the properties a /get asks for, unless it asks for every one.

    The variants of a type are told apart by it, so the objects of a /get of only
    some properties can't be read without it. A reference to another call's result
    is left as it is.
    """
    if properties is None or isinstance(properties, ListReference):
        return properties
    names = [p if isinstance(p, str) else p.attr_name for p in properties]
    return names if "@type" in names else [*names, "@type"]


def returning[R](chain: MethodChain[Any], resp_cls: type[R]) -> MethodChain[R]:
    """Return `chain`, a single call, with its response read as `resp_cls`."""
    [call] = chain.calls
    return MethodChain[R]([call._replace(resp_cls=resp_cls)])
