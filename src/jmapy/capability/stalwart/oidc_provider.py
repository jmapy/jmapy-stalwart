# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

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


class OAuthClientMetadataPolicy(StrEnum):
    DISABLED = "disabled"
    """Disabled."""
    SAME_DOMAIN = "sameDomain"
    """Same domain only."""
    ANY = "any"
    """Any HTTPS URL."""


class OidcProvider(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures the OAuth and OpenID Connect provider settings."""

    __data_type_name__: ClassVar[str] = "x:OidcProvider"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    encryption_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Encryption key to use for OAuth."""
    user_code_expiry: Reference[Self, int] = Reference(int, default=1800000)
    """
    Expiration time of a user code issued by the device authentication flow.

    In milliseconds.
    """
    auth_code_expiry: Reference[Self, int] = Reference(int, default=600000)
    """
    Expiration time of an authorization code issued by the authorization code flow.
    OAuth clients require at least 10 minutes.

    In milliseconds.
    """
    access_token_expiry: Reference[Self, int] = Reference(int, default=3600000)
    """
    Expiration time of an OAuth access token. OAuth clients require at least 10 minutes
    and expect at least 1 hour.

    In milliseconds.
    """
    refresh_token_expiry: Reference[Self, int] = Reference(int, default=2592000000)
    """
    How long an OAuth application can stay unused before it is signed out. Each refresh
    issues a new refresh token valid for this long, so a grant ends only after this much
    inactivity. Values below 30 days do not follow the OAuth profile for open public
    clients and make mail applications ask users to sign in again more often.

    In milliseconds.
    """
    id_token_expiry: Reference[Self, int] = Reference(int, default=900000)
    """
    Expiration time of an OpenID Connect ID token.

    In milliseconds.
    """
    client_metadata_documents: Reference[Self, OAuthClientMetadataPolicy | str] = (
        Reference(
            OAuthClientMetadataPolicy | str, default=OAuthClientMetadataPolicy.DISABLED
        )
    )
    """
    Whether OAuth client ids that are HTTPS URLs of Client ID Metadata Documents
    published by third-party applications are accepted. Same domain accepts only
    documents hosted under the same registrable domain as this server. Third-party
    clients are always shown as unverified on the consent screen. Documents served by
    this server's own web applications are always accepted.
    """
    signature_algorithm: Reference[Self, JwtSignatureAlgorithm | str] = Reference(
        JwtSignatureAlgorithm | str, default=JwtSignatureAlgorithm.HS256
    )
    """JWT signature algorithm to use for OpenID Connect."""
    signature_key: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """Contents of the private key PEM used to sign JWTs for OpenID Connect."""
