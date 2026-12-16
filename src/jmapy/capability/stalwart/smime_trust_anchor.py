# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID, UTCDate
from jmapy.orm import DataType, GettableData, QueryableData, Reference, SettableData


class SmimeTrustAnchor(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:SmimeTrustAnchor` object.

    Additional certificate authority trusted when validating recipient S/MIME
    certificates.
    """

    __data_type_name__: ClassVar[str] = "x:SmimeTrustAnchor"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    description: Reference[Self, str] = Reference(str)
    """Description of the certificate authority."""
    certificate: Reference[Self, str] = Reference(str)
    """CA certificate in PEM format."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether the certificate authority is trusted."""
    subject: Reference[Self, str] = Reference(str, init=False)
    """Subject of the CA certificate, taken from the certificate itself."""
    expires_at: Reference[Self, UTCDate] = Reference(UTCDate, init=False)
    """Expiration date of the CA certificate, taken from the certificate itself."""
