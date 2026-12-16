# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum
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


class ProviderInfo(StrEnum):
    PROVIDER_NAME = "providerName"
    """Provider name."""
    PROVIDER_SHORT_NAME = "providerShortName"
    """Short provider name."""
    USER_DOCUMENTATION = "userDocumentation"
    """URL with user-facing documentation."""
    DEVELOPER_DOCUMENTATION = "developerDocumentation"
    """URL with developer-facing documentation."""
    CONTACT_URI = "contactUri"
    """Contact information URI."""
    LOGO_URL = "logoUrl"
    """URL to a logo image for the provider."""
    LOGO_WIDTH = "logoWidth"
    """Logo width in pixels."""
    LOGO_HEIGHT = "logoHeight"
    """Logo height in pixels."""


class ServiceProtocol(StrEnum):
    JMAP = "jmap"
    """JMAP."""
    IMAP = "imap"
    """IMAP."""
    POP3 = "pop3"
    """POP3."""
    SMTP = "smtp"
    """SMTP submission."""
    CALDAV = "caldav"
    """CalDAV."""
    CARDDAV = "carddav"
    """CardDAV."""
    WEBDAV = "webdav"
    """WebDAV."""
    MANAGESIEVE = "managesieve"
    """ManageSieve."""


class MailExchanger(DataType):
    hostname: NullReference[Self, str] = NullReference(str, default=None)
    """The hostname of the mail exchanger, or null to use the default hostname."""
    priority: Reference[Self, int] = Reference(int, default=10)
    """
    The priority of the mail exchanger, lower values are preferred. Mail exchangers with
    the same priority will be selected randomly.
    """


class Service(DataType):
    hostname: NullReference[Self, str] = NullReference(str, default=None)
    """The hostname of the service, or null to use the server's default hostname."""
    cleartext: Reference[Self, bool] = Reference(bool, default=...)
    """
    Whether to advertise the service as available without TLS encryption. This does not
    affect whether the service actually accepts cleartext connections, which is
    configured separately for each network listener.
    """


class SystemSettings(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """Configures core server settings including hostname and network services."""

    __data_type_name__: ClassVar[str] = "x:SystemSettings"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    default_domain_id: Reference[Self, ID] = Reference(ID)
    """Default domain to use for authentication and reports."""
    default_hostname: Reference[Self, str] = Reference(str)
    """
    The default hostname to use in SMTP greetings, MTA reports and other places where a
    hostname is needed but not specified.
    """
    default_certificate_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """Default TLS certificate to use when no SNI is provided by the client."""
    include_secrets: Reference[Self, bool] = Reference(bool, default=...)
    """
    Include passwords, keys and other secret values in management API responses instead
    of hiding them. Enable it only to export the configuration and data for a migration,
    and disable it again afterwards.
    """
    mail_exchangers: DictReference[Self, str, MailExchanger] = DictReference(
        str, MailExchanger, default=...
    )
    """List of mail exchangers to publish in DNS MX records."""
    max_buffered_memory: NullReference[Self, int] = NullReference(int, default=None)
    """
    The maximum amount of memory used for buffering messages and blobs in transit. When
    unset, one quarter of the memory available to the server (the container memory limit
    if one is set, otherwise physical memory).

    In bytes.
    """
    max_connections: Reference[Self, int] = Reference(int, default=8192)
    """
    The default maximum number of concurrent connections per listener, used by listeners
    that do not set their own limit.
    """
    provider_info: DictReference[Self, ProviderInfo | str, str] = DictReference(
        ProviderInfo | str, str, default=...
    )
    """Information about the provider to advertise in auto configuration services."""
    proxy_trusted_networks: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """Enable proxy protocol for connections from these networks."""
    services: DictReference[Self, ServiceProtocol | str, Service] = DictReference(
        ServiceProtocol | str, Service, default=...
    )
    """List of services to advertise in DNS and auto configuration services."""
    tenant_trusted_destinations: DictReference[Self, str, bool] = DictReference(
        str, bool, default=...
    )
    """
    IP addresses, networks (CIDR) and host names that objects owned by a tenant (DNS
    servers, ACME providers, OpenID Connect directories, video providers and branding
    images) may connect to even when they are private. An object is trusted when the
    host it is configured with is an IP address covered by a listed address or network,
    or exactly a listed host name; subdomains and names that resolve into a listed
    network do not match. Trusted objects may connect to their configured destination,
    and every further request they make (redirects, discovered endpoints, host name
    resolution) must reach a listed destination or a public address. Outside this list,
    tenant-owned objects can only reach public addresses.

    Enterprise feature.
    """
