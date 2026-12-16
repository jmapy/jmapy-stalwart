# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GettableData,
    NullReference,
    Reference,
    SettableData,
)

from jmapy.capability.stalwart.common import Expression
from jmapy.capability.stalwart.enums import HeaderProtection, PublicKeyKind


class Encryption(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures encryption at rest and the encryption gateway."""

    __data_type_name__: ClassVar[str] = "x:Encryption"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    at_rest_enable: Reference[Self, bool] = Reference(bool, default=True)
    """Encrypt stored messages for accounts that configured encryption at rest."""
    discovery_proxy: NullReference[Self, str] = NullReference(str, default=None)
    """HTTP proxy for key fetches and certificate revocation list downloads."""
    gateway_enable: Reference[Self, bool] = Reference(bool, default=...)
    """
    Enable the encryption gateway, which encrypts messages for remote recipients and
    maintains their public keys.
    """
    gateway_encrypt_signed: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to encrypt messages that are signed but not encrypted."""
    gateway_header_protection: Reference[Self, HeaderProtection | str] = Reference(
        HeaderProtection | str, default=HeaderProtection.BASELINE
    )
    """
    Header protection for messages encrypted for remote recipients. Signed messages are
    not header protected.
    """
    gateway_methods: DictReference[Self, PublicKeyKind | str, bool] = DictReference(
        PublicKeyKind | str, bool, default=...
    )
    """
    Key types the gateway encrypts with; when a DNS lookup returns both an OpenPGP key
    and an S/MIME certificate for a new key, the certificate is stored.
    """
    gateway_min_trust: Reference[Self, Expression] = Reference(Expression, default=...)
    """Minimum trust level a key needs before it is used for a recipient."""
    gateway_outbound: Reference[Self, Expression] = Reference(Expression, default=...)
    """When to encrypt a message for a recipient with a stored key."""
    harvest_keys: Reference[Self, Expression] = Reference(Expression, default=...)
    """
    Whether to learn the S/MIME certificate or Autocrypt key of an authenticated sender
    from a received message; a valid OpenPGP signature on the message raises the trust
    level of an Autocrypt key.
    """
    hkp_servers: DictReference[Self, str, bool] = DictReference(str, bool, default=...)
    """Keyservers queried for keys that use the HKP discovery method."""
    key_refresh_interval: Reference[Self, int] = Reference(int, default=86400000)
    """
    How often keys are fetched again from their discovery method.

    In milliseconds.
    """
    max_crl_size: Reference[Self, int] = Reference(int, default=20000000)
    """
    Maximum size of a downloaded certificate revocation list.

    In bytes.
    """
    negative_cache_ttl: Reference[Self, int] = Reference(int, default=86400000)
    """
    How long an address with no key is remembered before the store is read again.

    In milliseconds.
    """
    source_timeout: Reference[Self, int] = Reference(int, default=5000)
    """
    Maximum time spent fetching one key.

    In milliseconds.
    """
    use_bundled_roots: Reference[Self, bool] = Reference(bool, default=True)
    """
    Trust the bundled Mozilla S/MIME root certificates when validating recipient
    certificates.
    """
