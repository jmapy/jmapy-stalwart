# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData


class SpamDnsblSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures DNSBL query limits for spam filtering."""

    __data_type_name__: ClassVar[str] = "x:SpamDnsblSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    domain_limit: Reference[Self, int] = Reference(int, default=50)
    """Maximum number of DNSBL checks for domain names."""
    email_limit: Reference[Self, int] = Reference(int, default=50)
    """Maximum number of DNSBL checks for E-mail addresses."""
    ip_limit: Reference[Self, int] = Reference(int, default=50)
    """Maximum number of DNSBL checks for IP addresses."""
    url_limit: Reference[Self, int] = Reference(int, default=50)
    """Maximum number of DNSBL checks for URLs."""
