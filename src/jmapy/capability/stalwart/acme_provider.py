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
    NullReference,
    QueryableData,
    Reference,
    SettableData,
)
from jmapy.orm.filtering import FilterCondition


class AcmeChallengeType(StrEnum):
    TLS_ALPN01 = "TlsAlpn01"
    """TLS-ALPN-01."""
    DNS_PERSIST01 = "DnsPersist01"
    """DNS-PERSIST-01."""
    DNS01 = "Dns01"
    """DNS-01."""
    HTTP01 = "Http01"
    """HTTP-01."""


class AcmeRenewBefore(StrEnum):
    R12 = "R12"
    """1/2 of the remaining time until expiration."""
    R23 = "R23"
    """2/3 of the remaining time until expiration."""
    R34 = "R34"
    """3/4 of the remaining time until expiration."""
    R45 = "R45"
    """4/5 of the remaining time until expiration."""


class AcmeProvider(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Defines an ACME provider for automatic TLS certificate management."""

    __data_type_name__: ClassVar[str] = "x:AcmeProvider"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    directory: Reference[Self, str] = Reference(
        str, default="https://acme-v02.api.letsencrypt.org/directory"
    )
    """
    The URL of the ACME directory endpoint.

    It can't be changed once the object is created.
    """
    challenge_type: Reference[Self, AcmeChallengeType | str] = Reference(
        AcmeChallengeType | str, default=AcmeChallengeType.TLS_ALPN01
    )
    """The ACME challenge type used to validate domain ownership."""
    contact: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """
    Contact email address, which is used for important communications regarding your
    ACME account and certificates.
    """
    renew_before: Reference[Self, AcmeRenewBefore | str] = Reference(
        AcmeRenewBefore | str, default=AcmeRenewBefore.R23
    )
    """How long before expiration the certificate should be renewed."""
    preferred_chain: NullReference[Self, str] = NullReference(str, default=None)
    """Preferred certificate chain to use when multiple chains are available."""
    eab_key_id: NullReference[Self, str] = NullReference(str, default=None)
    """
    The External Account Binding (EAB) key ID.

    It can't be changed once the object is created.
    """
    eab_hmac_key: NullReference[Self, str] = NullReference(str, default=None)
    """
    The External Account Binding (EAB) HMAC key.

    It can't be changed once the object is created.
    """
    max_retries: Reference[Self, int] = Reference(int, default=10)
    """Maximum number of retry attempts for failed challenges."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Identifier for the tenant this ACME provider belongs to.

    Enterprise feature.
    """
    reuse_key: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to reuse the existing private key when renewing a certificate."""
    account_uri: Reference[Self, str] = Reference(str, init=False)
    """
    The account URI returned by the ACME server after registration. Used for CAA record
    accounturi binding.
    """
    account_key: Reference[Self, str] = Reference(str, init=False)
    """The account key used to authenticate with the ACME provider."""
    description: Reference[Self, str] = Reference(str, init=False)
    """
    Descriptive label for this provider, built from the directory URL and the contact
    address.
    """

    @classmethod
    def filter_text(cls, value: str) -> FilterCondition:
        """Filter by text (`text`)."""
        return FilterCondition("text", value)
