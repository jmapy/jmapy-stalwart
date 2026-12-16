# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    GettableData,
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)


class MtaRequiredOrOptional(StrEnum):
    OPTIONAL = "optional"
    """Optional."""
    REQUIRE = "require"
    """Required."""
    DISABLE = "disable"
    """Disabled."""


class MtaTlsStrategy(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines a TLS security strategy for outbound connections."""

    __data_type_name__: ClassVar[str] = "x:MtaTlsStrategy"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    name: Reference[Self, str] = Reference(str)
    """
    Short identifier for the TLS strategy.

    It can't be changed once the object is created.
    """
    description: NullReference[Self, str] = NullReference(str, default=None)
    """
    A short description of the TLS strategy, which can be used to identify it in the
    list of strategies.
    """
    dane: Reference[Self, MtaRequiredOrOptional | str] = Reference(
        MtaRequiredOrOptional | str, default=MtaRequiredOrOptional.OPTIONAL
    )
    """Whether DANE is required, optional, or disabled."""
    mta_sts: Reference[Self, MtaRequiredOrOptional | str] = Reference(
        MtaRequiredOrOptional | str, default=MtaRequiredOrOptional.OPTIONAL
    )
    """Whether MTA-STS is required, optional, or disabled."""
    start_tls: Reference[Self, MtaRequiredOrOptional | str] = Reference(
        MtaRequiredOrOptional | str, default=MtaRequiredOrOptional.OPTIONAL
    )
    """Whether TLS support is required, optional, or disabled."""
    allow_invalid_certs: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to allow connections to servers with invalid TLS certificates."""
    tls_timeout: Reference[Self, int] = Reference(int, default=180000)
    """
    Maximum time to wait for the TLS handshake to complete.

    In milliseconds.
    """
    mta_sts_timeout: Reference[Self, int] = Reference(int, default=300000)
    """
    Maximum time to wait for the MTA-STS policy lookup to complete.

    In milliseconds.
    """
