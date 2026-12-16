# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import Expression


class SenderAuth(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:SenderAuth` object.

    Configures sender authentication verification including DKIM, SPF, DMARC, and ARC.
    """

    __data_type_name__: ClassVar[str] = "x:SenderAuth"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    dkim_verify: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether DKIM verification is strict, relaxed or disabled."""
    dkim_strict: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to ignore insecure DKIM signatures such as those containing a length
    parameter.
    """
    dkim_sign_domain: Reference[Self, Expression] = Reference(Expression, default=...)
    """Domain to use for DKIM signing."""
    dmarc_verify: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether DMARC verification is strict, relaxed or disabled."""
    arc_verify: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether ARC verification is strict, relaxed or disabled."""
    spf_ehlo_verify: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether SPF EHLO verification is strict, relaxed or disabled."""
    spf_from_verify: Reference[Self, Expression] = Reference(Expression, default=...)
    """Whether SPF MAIL FROM verification is strict, relaxed or disabled."""
    reverse_ip_verify: Reference[Self, Expression] = Reference(Expression, default=...)
    """How strict to be when verifying the reverse DNS of the client IP."""
