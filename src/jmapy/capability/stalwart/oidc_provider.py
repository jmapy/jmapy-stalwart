# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from enum import StrEnum
from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData

from jmapy.capability.stalwart.common import SecretKey, SecretText


class JwtSignatureAlgorithm(StrEnum):
    ES256 = "es256"
    """ECDSA using P-256 and SHA-256."""
    ES384 = "es384"
    """ECDSA using P-384 and SHA-384."""
    PS256 = "ps256"
    """RSASSA-PSS using SHA-256 and MGF1 with SHA-256."""
    PS384 = "ps384"
    """RSASSA-PSS using SHA-384 and MGF1 with SHA-384."""
    PS512 = "ps512"
    """RSASSA-PSS using SHA-512 and MGF1 with SHA-512."""
    RS256 = "rs256"
    """RSASSA-PKCS1-v1_5 using SHA-256."""
    RS384 = "rs384"
    """RSASSA-PKCS1-v1_5 using SHA-384."""
    RS512 = "rs512"
    """RSASSA-PKCS1-v1_5 using SHA-512."""
    HS256 = "hs256"
    """HMAC using SHA-256."""
    HS384 = "hs384"
    """HMAC using SHA-384."""
    HS512 = "hs512"
    """HMAC using SHA-512."""


class OidcProvider(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the OAuth and OpenID Connect provider settings."""

    __data_type_name__: ClassVar[str] = "x:OidcProvider"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    encryption_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Encryption key to use for OAuth."""
    auth_code_max_attempts: Reference[Self, int] = Reference(int, default=3)
    """Number of failed login attempts before an authorization code is invalidated."""
    user_code_expiry: Reference[Self, int] = Reference(int, default=1800000)
    """
    Expiration time of a user code issued by the device authentication flow.

    In milliseconds.
    """
    auth_code_expiry: Reference[Self, int] = Reference(int, default=600000)
    """
    Expiration time of an authorization code issued by the authorization code flow.

    In milliseconds.
    """
    access_token_expiry: Reference[Self, int] = Reference(int, default=3600000)
    """
    Expiration time of an OAuth access token.

    In milliseconds.
    """
    refresh_token_expiry: Reference[Self, int] = Reference(int, default=2592000000)
    """
    Expiration time of an OAuth refresh token.

    In milliseconds.
    """
    refresh_token_renewal: Reference[Self, int] = Reference(int, default=345600000)
    """
    Remaining time in a refresh token before a new one is issued to the client.

    In milliseconds.
    """
    id_token_expiry: Reference[Self, int] = Reference(int, default=900000)
    """
    Expiration time of an OpenID Connect ID token.

    In milliseconds.
    """
    require_client_registration: Reference[Self, bool] = Reference(bool, default=...)
    """Whether to require OAuth client_ids to be registered before they can be used."""
    anonymous_client_registration: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to allow OAuth clients to register without authentication."""
    signature_algorithm: Reference[Self, JwtSignatureAlgorithm | str] = Reference(
        JwtSignatureAlgorithm | str, default=JwtSignatureAlgorithm.HS256
    )
    """JWT signature algorithm to use for OpenID Connect."""
    signature_key: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """Contents of the private key PEM used to sign JWTs for OpenID Connect."""
