# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v0.16.27 schema. Do not edit.

from typing import ClassVar, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, Reference, SettableData


class Cache(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:Cache` object.

    Configures in-memory cache sizes for data, DNS records, and authorization tokens.
    """

    __data_type_name__: ClassVar[str] = "x:Cache"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    messages: Reference[Self, int] = Reference(int, default=52428800)
    """
    Maximum size of the e-mail data cache.

    In bytes.
    """
    events: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the calendar and events cache.

    In bytes.
    """
    contacts: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the address books and contacts cache.

    In bytes.
    """
    files: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the file storage data cache.

    In bytes.
    """
    access_tokens: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the access tokens cache.

    In bytes.
    """
    http_auth: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the HTTP authorization headers cache.

    In bytes.
    """
    dns_rbl: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the DNSBl record cache.

    In bytes.
    """
    dns_txt: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the TXT record cache.

    In bytes.
    """
    dns_mx: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the MX record cache.

    In bytes.
    """
    dns_ipv_4: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the IPv4 record cache.

    In bytes.
    """
    dns_ipv_6: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the IPv6 record cache.

    In bytes.
    """
    dns_ptr: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the PTR record cache.

    In bytes.
    """
    dns_tlsa: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the TLSA record cache.

    In bytes.
    """
    dns_mta_sts: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the MTA-STS record cache.

    In bytes.
    """
    domains: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the domains cache.

    In bytes.
    """
    domain_names: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the domain name lookup cache.

    In bytes.
    """
    domain_names_negative: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the domain name lookup negative cache.

    In bytes.
    """
    email_addresses: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the email addresses lookup cache.

    In bytes.
    """
    email_addresses_negative: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the email addresses lookup negative cache.

    In bytes.
    """
    accounts: Reference[Self, int] = Reference(int, default=20971520)
    """
    Maximum size of the accounts cache.

    In bytes.
    """
    roles: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the roles cache.

    In bytes.
    """
    tenants: Reference[Self, int] = Reference(int, default=5242880)
    """
    Maximum size of the tenants cache.

    In bytes.
    """
    mailing_lists: Reference[Self, int] = Reference(int, default=2097152)
    """
    Maximum size of the mailing lists cache.

    In bytes.
    """
    dkim_signatures: Reference[Self, int] = Reference(int, default=10485760)
    """
    Maximum size of the DKIM signatures cache.

    In bytes.
    """
    negative_ttl: Reference[Self, int] = Reference(int, default=3600000)
    """
    Time-to-live for domain and account name lookup negative cache entries.

    In milliseconds.
    """
    scheduling: Reference[Self, int] = Reference(int, default=1048576)
    """
    Maximum size of the scheduling cache.

    In bytes.
    """
