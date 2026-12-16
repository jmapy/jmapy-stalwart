# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from enum import StrEnum


class AzureEnvironment(StrEnum):
    PUBLIC = "public"
    """Public."""
    CHINA = "china"
    """China."""
    US_GOVERNMENT = "us-government"
    """US Government."""


class BrandColorScheme(StrEnum):
    AUTO = "auto"
    """Follow the device."""
    LIGHT = "light"
    """Light."""
    DARK = "dark"
    """Dark."""


class BrandCorners(StrEnum):
    ROUNDED = "rounded"
    """Rounded."""
    SHARP = "sharp"
    """Sharp."""
    PILL = "pill"
    """Pill."""


class BrandField(StrEnum):
    DISPLAY_NAME = "displayName"
    """Display name."""
    LOGO = "logo"
    """Logo."""
    LOGO_DARK = "logoDark"
    """Logo (dark)."""
    ICON = "icon"
    """Icon."""
    ACCENT_COLOR = "accentColor"
    """Accent colour."""
    ACCENT_COLOR_DARK = "accentColorDark"
    """Accent colour (dark)."""
    FONT = "font"
    """Font."""
    CORNERS = "corners"
    """Corners."""
    COLOR_SCHEME = "colorScheme"
    """Colour scheme."""
    FOOTER_TEXT = "footerText"
    """Footer text."""
    LINKS = "links"
    """Links."""
    COOKIE_NOTICE = "cookieNotice"
    """Cookie notice."""
    HIDE_POWERED_BY = "hidePoweredBy"
    """Hide Powered by Stalwart."""


class BrandFieldAccess(StrEnum):
    ADMINS = "admins"
    """Tenant and domain administrators."""
    LOCKED = "locked"
    """Nobody."""


class BrandFont(StrEnum):
    SYSTEM = "system"
    """System typeface."""
    INTER = "inter"
    """Inter."""
    PLUS_JAKARTA_SANS = "plusJakartaSans"
    """Plus Jakarta Sans."""


class CompressionAlgo(StrEnum):
    LZ4 = "lz4"
    """LZ4."""
    NONE = "none"
    """None."""
    ZSTD = "zstd"
    """Zstandard."""


class DkimAuthResult(StrEnum):
    NONE = "none"
    """No DKIM signature present."""
    PASS = "pass"
    """DKIM signature verified successfully."""
    FAIL = "fail"
    """DKIM signature verification failed."""
    POLICY = "policy"
    """DKIM signature not accepted due to policy."""
    NEUTRAL = "neutral"
    """DKIM verification returned neutral."""
    TEMP_ERROR = "tempError"
    """Temporary error during verification."""
    PERM_ERROR = "permError"
    """Permanent error in DKIM record or signature."""


class DmarcActionDisposition(StrEnum):
    NONE = "none"
    """No action taken."""
    PASS = "pass"
    """Message passed evaluation."""
    QUARANTINE = "quarantine"
    """Message was quarantined."""
    REJECT = "reject"
    """Message was rejected."""
    UNSPECIFIED = "unspecified"
    """Disposition not specified."""


class DmarcAlignment(StrEnum):
    RELAXED = "relaxed"
    """Organizational domain match is sufficient."""
    STRICT = "strict"
    """Exact domain match is required."""
    UNSPECIFIED = "unspecified"
    """Alignment mode not specified."""


class DmarcDiscovery(StrEnum):
    PSL = "psl"
    """Public Suffix List method (RFC 7489)."""
    TREEWALK = "treewalk"
    """DNS Tree Walk method (RFC 9989)."""
    UNSPECIFIED = "unspecified"
    """Discovery method not specified."""


class DmarcDisposition(StrEnum):
    NONE = "none"
    """No specific action requested."""
    QUARANTINE = "quarantine"
    """Treat failing messages as suspicious."""
    REJECT = "reject"
    """Reject failing messages."""
    UNSPECIFIED = "unspecified"
    """Disposition not specified."""


class DmarcPolicyOverride(StrEnum):
    FORWARDED = "Forwarded"
    """Message was forwarded."""
    SAMPLED_OUT = "SampledOut"
    """Message was excluded by policy sampling (pct)."""
    TRUSTED_FORWARDER = "TrustedForwarder"
    """Message came from a trusted forwarder."""
    MAILING_LIST = "MailingList"
    """Message came from a mailing list."""
    LOCAL_POLICY = "LocalPolicy"
    """Local policy override was applied."""
    OTHER = "Other"
    """Other reason for override."""
    POLICY_TEST_MODE = "PolicyTestMode"
    """Message exempted because the DMARC policy is in test mode."""


class DmarcResult(StrEnum):
    PASS = "pass"
    """Authentication passed."""
    FAIL = "fail"
    """Authentication failed."""
    UNSPECIFIED = "unspecified"
    """Result not specified."""


class DnsRecordType(StrEnum):
    DKIM = "dkim"
    """DKIM public keys."""
    TLSA = "tlsa"
    """TLSA records."""
    SPF = "spf"
    """SPF records."""
    MX = "mx"
    """MX records."""
    DMARC = "dmarc"
    """DMARC policy."""
    SRV = "srv"
    """SRV records."""
    MTA_STS = "mtaSts"
    """MTA-STS policy record."""
    TLS_RPT = "tlsRpt"
    """TLS reporting record."""
    CAA = "caa"
    """CAA records."""
    AUTO_CONFIG = "autoConfig"
    """Autoconfig records."""
    AUTO_CONFIG_LEGACY = "autoConfigLegacy"
    """Legacy Autoconfig records."""
    AUTO_DISCOVER = "autoDiscover"
    """Microsoft Autodiscover records."""
    DKIM2_POLICY = "dkim2Policy"
    """DKIM2 domain policy record."""


class EventPolicy(StrEnum):
    INCLUDE = "include"
    """Only include the specified events."""
    EXCLUDE = "exclude"
    """Exclude the specified events."""


class EventType(StrEnum):
    ACME_AUTH_START = "acme.auth-start"
    """
    ACME authentication started.

    The domain ownership validation challenge has begun; the server will attempt to
    prove control of the domain to the ACME provider.
    """
    ACME_AUTH_PENDING = "acme.auth-pending"
    """
    ACME authentication pending.

    The ACME server has acknowledged the challenge but validation is not yet complete;
    the server is polling for the result.
    """
    ACME_AUTH_VALID = "acme.auth-valid"
    """
    ACME authentication valid.

    The ACME server confirmed that the domain ownership challenge was successfully
    validated.
    """
    ACME_AUTH_COMPLETED = "acme.auth-completed"
    """
    ACME authentication completed.

    Domain ownership validation has finished and the authorization is now in a terminal
    state.
    """
    ACME_AUTH_ERROR = "acme.auth-error"
    """
    ACME authentication error.

    The domain ownership challenge failed; certificate renewal cannot proceed until the
    underlying DNS or network issue is resolved.
    """
    ACME_AUTH_TOO_MANY_ATTEMPTS = "acme.auth-too-many-attempts"
    """
    Too many ACME authentication attempts.

    The ACME provider rejected the request because too many validation attempts have
    been made for this domain in a short period.
    """
    ACME_PROCESS_CERT = "acme.process-cert"
    """
    Processing ACME certificate.

    A newly issued certificate has been received from the ACME provider and is being
    installed into the TLS configuration.
    """
    ACME_ORDER_START = "acme.order-start"
    """
    ACME order started.

    A new certificate order has been submitted to the ACME provider; domain ownership
    challenges will follow.
    """
    ACME_ORDER_PROCESSING = "acme.order-processing"
    """
    ACME order processing.

    The ACME provider is processing the order after all challenges passed; the server is
    waiting for the certificate to be issued.
    """
    ACME_ORDER_COMPLETED = "acme.order-completed"
    """
    ACME order completed.

    The ACME provider has issued the certificate and it has been successfully installed.
    """
    ACME_ORDER_READY = "acme.order-ready"
    """
    ACME order ready.

    All domain ownership challenges have been validated and the order is ready to be
    finalized.
    """
    ACME_ORDER_VALID = "acme.order-valid"
    """
    ACME order valid.

    The ACME order reached the "valid" state, meaning the certificate has been issued
    and is ready for download.
    """
    ACME_ORDER_INVALID = "acme.order-invalid"
    """
    ACME order invalid.

    The ACME order failed and cannot be completed; one or more domain ownership
    challenges were rejected by the provider.
    """
    ACME_RENEW_BACKOFF = "acme.renew-backoff"
    """
    ACME renew backoff.

    The ACME server returned HTTP 429 with a Retry-After header; renewal is paused and
    will be retried after the indicated delay.
    """
    ACME_CLIENT_SUPPLIED_SNI = "acme.client-supplied-sni"
    """
    ACME client supplied SNI.

    During TLS-ALPN-01 challenge validation, the connecting ACME client provided an SNI
    hostname matching the domain being validated.
    """
    ACME_CLIENT_MISSING_SNI = "acme.client-missing-sni"
    """
    ACME client missing SNI.

    During TLS-ALPN-01 challenge validation, the ACME client did not supply an SNI
    hostname; the challenge cannot be completed.
    """
    ACME_TLS_ALPN_RECEIVED = "acme.tls-alpn-received"
    """
    ACME TLS ALPN received.

    A TLS-ALPN-01 challenge connection was received from the ACME provider and is being
    processed.
    """
    ACME_TLS_ALPN_ERROR = "acme.tls-alpn-error"
    """
    ACME TLS ALPN error.

    The TLS-ALPN-01 challenge validation failed; check that port 443 is reachable and
    that no other service is intercepting the connection.
    """
    ACME_TOKEN_NOT_FOUND = "acme.token-not-found"
    """
    ACME token not found.

    The HTTP-01 challenge token requested by the ACME provider was not found in the
    token store; the challenge will fail.
    """
    ACME_ERROR = "acme.error"
    """
    ACME error.

    An unrecoverable error occurred during ACME certificate management; automatic
    certificate renewal may be interrupted.
    """
    AI_LLM_RESPONSE = "ai.llm-response"
    """
    LLM response.

    A response was received from the configured AI/LLM provider; logged at trace level
    for debugging AI-assisted classification or generation.
    """
    AI_API_ERROR = "ai.api-error"
    """
    AI API error.

    A request to the AI provider API failed; features relying on AI assistance (e.g. the
    AI spam classifier) may be degraded. Check the reason and the provider status.
    """
    AI_REQUEST = "ai.request"
    """
    AI request completed.

    A request to an AI model completed; includes the model, latency, token usage, finish
    reason and provider request ID.
    """
    AI_SPAM_VERDICT = "ai.spam-verdict"
    """
    AI spam verdict.

    The AI spam classifier returned a verdict for a message; includes the category,
    probability, confidence and the tier that produced it.
    """
    AI_SPAM_SKIPPED = "ai.spam-skipped"
    """
    AI spam classifier skipped.

    The AI spam classifier did not run for a message; the reason shows whether the gate
    condition, an open circuit breaker or missing content prevented the call.
    """
    AI_BREAKER_OPEN = "ai.breaker-open"
    """
    AI model circuit breaker open.

    An AI model failed repeatedly or returned an authentication or billing error and is
    skipped until the cooldown expires.
    """
    ARC_CHAIN_INVALID = "arc.chain-invalid"
    """
    ARC chain invalid.

    The ARC chain is broken, missing, too long, has an invalid instance number or an
    invalid chain validation (cv=) value; the details hold the exact error.
    """
    ARC_SIGNATURE_INVALID = "arc.signature-invalid"
    """
    ARC signature invalid.

    An ARC header field has an expired signature, a forbidden h= tag in the ARC-Seal or
    an insecure body length tag; the details hold the exact error.
    """
    ARC_HASH_MISMATCH = "arc.hash-mismatch"
    """
    ARC body hash mismatch.

    The hash of the message body does not match the body hash in the
    ARC-Message-Signature; the message body was likely modified in transit.
    """
    AUTH_SUCCESS = "auth.success"
    """
    Authentication successful.

    A user or service successfully authenticated; credentials were verified against the
    configured directory or OAuth provider.
    """
    AUTH_FAILED = "auth.failed"
    """
    Authentication failed.

    A login attempt was rejected due to incorrect credentials; repeated failures from
    the same IP may trigger an authentication ban.
    """
    AUTH_TOKEN_EXPIRED = "auth.token-expired"
    """
    OAuth token expired.

    The OAuth access or refresh token presented by the client has expired and must be
    renewed before the session can continue.
    """
    AUTH_MFA_REQUIRED = "auth.mfa-required"
    """
    Missing MFA token for authentication.

    MFA token is required for authentication but was not provided.
    """
    AUTH_TOO_MANY_ATTEMPTS = "auth.too-many-attempts"
    """
    Too many authentication attempts.

    The client has exceeded the configured limit for failed login attempts in a rolling
    window; further attempts may be blocked.
    """
    AUTH_CLIENT_REGISTRATION = "auth.client-registration"
    """
    OAuth Client registration.

    A new OAuth client application was successfully registered with the server's OAuth
    provider.
    """
    AUTH_ERROR = "auth.error"
    """
    Authentication error.

    An internal error occurred while processing an authentication request; the login
    cannot proceed.
    """
    AUTH_WARNING = "auth.warning"
    """
    Authentication warning.

    A non-fatal issue was detected during authentication processing, such as an
    unexpected token format or directory lookup anomaly.
    """
    AUTH_CREDENTIAL_EXPIRED = "auth.credential-expired"
    """
    Credential expired.

    The credential (password, token, or certificate) used for authentication has passed
    its expiry date.
    """
    AUTH_UNAVAILABLE = "auth.unavailable"
    """
    Authentication backend unavailable.

    The directory or identity provider needed to verify the credentials could not be
    reached or answered with an error; the client is told to retry later and the attempt
    is not counted as a failed login.
    """
    CACHE_MISS = "cache.miss"
    """
    Cache miss.

    No cached account data was found; the data will be loaded from the database and
    cached for subsequent requests.
    """
    CACHE_HIT = "cache.hit"
    """
    Cache hit.

    Valid cached account data was found; the database lookup is skipped for this
    request.
    """
    CACHE_STALE = "cache.stale"
    """
    Cache is stale.

    The cached account data has expired or been invalidated; it is being rebuilt from
    the database.
    """
    CACHE_UPDATE = "cache.update"
    """
    Cache update.

    The account data cache was refreshed with the latest changes from the database.
    """
    CACHE_ENTRY_TOO_LARGE = "cache.entry-too-large"
    """
    Cache entry too large.

    A single cache entry is larger than 97% of one shard of its cache, so it was not
    stored. E-mail data that does not fit moves to the large-account e-mail cache, and
    calendar, contact, file and scheduling data to the large-account groupware cache;
    entries of other caches are rebuilt from the database on every access. Increase the
    corresponding cache size to resolve the repeated rebuilds.
    """
    CACHE_INVALIDATE = "cache.invalidate"
    """
    Cache invalidation.

    A batch of cache invalidation items was applied to the local caches, either from a
    local registry change or from a cluster broadcast; the total is the number of items
    processed.
    """
    CACHE_SWAP_HIT = "cache.swap-hit"
    """
    Cache snapshot loaded.

    A persisted cache snapshot was loaded from the swap tier and caught up from the
    change log, avoiding a full rebuild from the data store.
    """
    CACHE_SWAP_MISS = "cache.swap-miss"
    """
    Cache snapshot unavailable.

    No usable cache snapshot was found in the swap tier, so the cache was rebuilt from
    the data store.
    """
    CACHE_SWAP_WRITE = "cache.swap-write"
    """
    Cache snapshot written.

    A cache snapshot was persisted to the swap tier by the background writer.
    """
    CACHE_SWAP_ERROR = "cache.swap-error"
    """
    Cache swap tier error.

    The swap tier failed to read or write a cache snapshot. The cache falls back to
    rebuilding from the data store, so this degrades performance without affecting
    correctness.
    """
    CACHE_SWAP_SKIP = "cache.swap-skip"
    """
    Cache snapshot skipped.

    The swap store has no room for a cache snapshot, so it was not written. The
    account's cache is rebuilt from the data store if it is needed before a later write
    succeeds.
    """
    CACHE_SWAP_METRICS = "cache.swap-metrics"
    """
    Cache swap metrics.

    Summary from the cache swap writer, emitted every 5 minutes. The totals are the
    snapshots written in the window and the targets the writer tracks, both those with
    unsaved changes and those written recently; the size is the bytes written per hour;
    the details are the median, 95th percentile and maximum time since the last snapshot
    of targets with unsaved changes.
    """
    CACHE_SWAP_FLUSH = "cache.swap-flush"
    """
    Cache swap flushed.

    The swap writer flushed every pending cache snapshot in response to an explicit
    flush or a shutdown; the total is the number of snapshots written and the details
    hold the number of targets whose changes could not be persisted.
    """
    CALENDAR_RULE_EXPANSION_ERROR = "calendar.rule-expansion-error"
    """
    Calendar rule expansion error.

    Failed to expand a recurring calendar event's recurrence rule into concrete
    instances; affected occurrences may not appear in the user's calendar.
    """
    CALENDAR_ALARM_SENT = "calendar.alarm-sent"
    """
    Calendar alarm sent.

    A calendar event alarm notification was successfully dispatched to the recipient via
    email or push.
    """
    CALENDAR_ALARM_SKIPPED = "calendar.alarm-skipped"
    """
    Calendar alarm skipped.

    A calendar alarm was not sent because the trigger time was missed, the event was
    already acknowledged, or the recipient is unavailable.
    """
    CALENDAR_ALARM_RECIPIENT_OVERRIDE = "calendar.alarm-recipient-override"
    """
    Calendar alarm recipient overriden.

    The alarm recipient was substituted by a server-configured override rather than the
    address specified in the calendar event.
    """
    CALENDAR_ALARM_FAILED = "calendar.alarm-failed"
    """
    Calendar alarm could not be sent.

    Delivery of a calendar alarm notification failed; the recipient may not be notified
    of the upcoming event.
    """
    CALENDAR_ITIP_MESSAGE_SENT = "calendar.itip-message-sent"
    """
    Calendar iTIP message sent.

    A scheduling message (invite, update, cancellation, or reply) was sent to an
    external calendar participant via email.
    """
    CALENDAR_ITIP_MESSAGE_RECEIVED = "calendar.itip-message-received"
    """
    Calendar iTIP message received.

    An inbound iTIP/iMIP scheduling message was received and is being processed to
    update the recipient's calendar.
    """
    CALENDAR_ITIP_MESSAGE_ERROR = "calendar.itip-message-error"
    """
    iTIP message error.

    An iTIP/iMIP scheduling message could not be parsed or applied; the calendar event
    may not be updated correctly.
    """
    CLUSTER_STARTUP = "cluster.startup"
    """
    Clustering enabled.

    The clustering subsystem has been initialized; inter-node communication via the
    configured PubSub backend (Stalwart Keep, Kafka, NATS, or Redis) is now active.
    """
    CLUSTER_SUBSCRIBER_START = "cluster.subscriber-start"
    """
    PubSub subscriber started.

    This node has connected to the PubSub backend and begun consuming inter-node
    messages.
    """
    CLUSTER_SUBSCRIBER_STOP = "cluster.subscriber-stop"
    """
    PubSub subscriber stopped.

    This node's PubSub subscription has been torn down, typically during a graceful
    shutdown.
    """
    CLUSTER_SUBSCRIBER_ERROR = "cluster.subscriber-error"
    """
    PubSub subscriber error.

    An error occurred on the PubSub subscription channel; inter-node cache invalidation
    and state sync may be disrupted.
    """
    CLUSTER_SUBSCRIBER_DISCONNECTED = "cluster.subscriber-disconnected"
    """
    PubSub subscriber disconnected.

    The PubSub subscriber lost its connection to the backend; the node will attempt to
    reconnect automatically.
    """
    CLUSTER_PUBLISHER_START = "cluster.publisher-start"
    """
    PubSub publisher started.

    This node has established a publisher connection to the PubSub backend for
    broadcasting events to other cluster nodes.
    """
    CLUSTER_PUBLISHER_STOP = "cluster.publisher-stop"
    """
    PubSub publisher stopped.

    This node's PubSub publisher has been shut down; no further inter-node notifications
    will be sent.
    """
    CLUSTER_PUBLISHER_ERROR = "cluster.publisher-error"
    """
    PubSub publisher error.

    Failed to publish a message to the PubSub backend; other cluster nodes may not
    receive this event.
    """
    CLUSTER_MESSAGE_RECEIVED = "cluster.message-received"
    """
    PubSub message received.

    An inter-node message was received from the PubSub backend and is being dispatched
    to the appropriate handler.
    """
    CLUSTER_MESSAGE_SKIPPED = "cluster.message-skipped"
    """
    PubSub message skipped.

    A PubSub message was ignored because it originated from this node and would cause a
    processing loop.
    """
    CLUSTER_MESSAGE_INVALID = "cluster.message-invalid"
    """
    Invalid PubSub message.

    A message received from the PubSub backend could not be deserialized; it may
    indicate a version mismatch between cluster nodes.
    """
    CLUSTER_NODE_ID_RENEWED = "cluster.node-id-renewed"
    """
    Node ID renewed.

    This node's distributed lease has been refreshed, confirming it remains the active
    holder of its node identity in the cluster.
    """
    DANE_AUTHENTICATION_SUCCESS = "dane.authentication-success"
    """
    DANE authentication successful.

    The remote server's certificate matched a TLSA record in DNS; the TLS connection is
    cryptographically verified via DANE.
    """
    DANE_AUTHENTICATION_FAILURE = "dane.authentication-failure"
    """
    DANE authentication failed.

    The remote server's certificate did not match any TLSA record; the connection may be
    rejected depending on policy.
    """
    DANE_NO_CERTIFICATES_FOUND = "dane.no-certificates-found"
    """
    No certificates found for DANE.

    The TLS handshake completed but no certificates were presented by the remote server
    for TLSA matching.
    """
    DANE_CERTIFICATE_PARSE_ERROR = "dane.certificate-parse-error"
    """
    Error parsing certificate for DANE.

    A certificate presented during the TLS handshake could not be parsed; DANE
    verification cannot proceed.
    """
    DANE_TLSA_RECORD_MATCH = "dane.tlsa-record-match"
    """
    TLSA record match found.

    The remote server's certificate matched a TLSA record, confirming the server's
    identity via DANE.
    """
    DANE_TLSA_RECORD_FETCH = "dane.tlsa-record-fetch"
    """
    Fetching TLSA record.

    A DNS lookup is being performed to retrieve the TLSA record for the remote server's
    domain.
    """
    DANE_TLSA_RECORD_FETCH_ERROR = "dane.tlsa-record-fetch-error"
    """
    Error fetching TLSA record.

    The DNS lookup for the TLSA record failed; DANE verification cannot be performed for
    this connection.
    """
    DANE_TLSA_RECORD_NOT_FOUND = "dane.tlsa-record-not-found"
    """
    TLSA record not found.

    No TLSA record exists for the remote server's domain; DANE verification is skipped
    for this connection.
    """
    DANE_TLSA_RECORD_NOT_DNSSEC_SIGNED = "dane.tlsa-record-not-dnssec-signed"
    """
    TLSA record not DNSSEC signed.

    The TLSA record was found but is not protected by DNSSEC; it cannot be trusted for
    DANE verification.
    """
    DANE_TLSA_RECORD_INVALID = "dane.tlsa-record-invalid"
    """
    Invalid TLSA record.

    The TLSA record syntax or content is invalid and cannot be used for certificate
    matching.
    """
    DANE_BOGUS_DNSSEC_RECORD = "dane.bogus-dnssec-record"
    """
    Bogus DNSSEC record.

    The DNSSEC signature for the record is invalid; the record cannot be trusted for
    DANE verification.
    """
    DELIVERY_ATTEMPT_START = "delivery.attempt-start"
    """
    Delivery attempt started.

    A new outbound SMTP delivery attempt is beginning; the server will look up MX
    records and try to connect to the recipient's mail server.
    """
    DELIVERY_ATTEMPT_END = "delivery.attempt-end"
    """
    Delivery attempt ended.

    The outbound delivery attempt has finished, either successfully or with a
    temporary/permanent failure recorded.
    """
    DELIVERY_COMPLETED = "delivery.completed"
    """
    Delivery completed.

    All recipients for this message have been either delivered or permanently failed;
    the message is removed from the queue.
    """
    DELIVERY_FAILED = "delivery.failed"
    """
    Delivery failed.

    The delivery attempt failed with a temporary error; the message will be rescheduled
    for a later retry.
    """
    DELIVERY_DOMAIN_DELIVERY_START = "delivery.domain-delivery-start"
    """
    New delivery attempt for domain.

    An outbound delivery attempt is starting for a specific recipient domain; MX lookup
    and connection will follow.
    """
    DELIVERY_MX_LOOKUP = "delivery.mx-lookup"
    """
    MX record lookup.

    Performing a DNS MX record lookup to determine which mail servers accept mail for
    the recipient domain.
    """
    DELIVERY_MX_LOOKUP_FAILED = "delivery.mx-lookup-failed"
    """
    MX record lookup failed.

    DNS returned no MX records or an error for the recipient domain; delivery to this
    domain cannot proceed.
    """
    DELIVERY_IP_LOOKUP = "delivery.ip-lookup"
    """
    IP address lookup.

    Resolving the IP address of an MX host before attempting a connection.
    """
    DELIVERY_IP_LOOKUP_FAILED = "delivery.ip-lookup-failed"
    """
    IP address lookup failed.

    DNS resolution of an MX hostname failed; this host will be skipped and the next MX
    record tried.
    """
    DELIVERY_NULL_MX = "delivery.null-mx"
    """
    Null MX record found.

    The recipient domain published a null MX record (RFC 7505), explicitly indicating it
    does not accept email; delivery is permanently impossible.
    """
    DELIVERY_CONNECT = "delivery.connect"
    """
    Connecting to remote server.

    A TCP connection is being established to the remote mail server for outbound
    delivery.
    """
    DELIVERY_CONNECT_ERROR = "delivery.connect-error"
    """
    Connection error.

    The TCP connection to the remote mail server failed; another MX host will be tried
    if available.
    """
    DELIVERY_MISSING_OUTBOUND_HOSTNAME = "delivery.missing-outbound-hostname"
    """
    Missing outbound hostname in configuration.

    No outbound EHLO hostname is configured; a hostname is required to present in the
    EHLO command to remote servers.
    """
    DELIVERY_GREETING_FAILED = "delivery.greeting-failed"
    """
    SMTP greeting failed.

    The remote server did not send a valid SMTP 220 greeting after connection; the
    session cannot continue.
    """
    DELIVERY_EHLO = "delivery.ehlo"
    """
    SMTP EHLO command.

    The EHLO command was sent to the remote server to advertise capabilities and begin
    the SMTP session.
    """
    DELIVERY_EHLO_REJECTED = "delivery.ehlo-rejected"
    """
    SMTP EHLO rejected.

    The remote server rejected the EHLO command; delivery to this host cannot proceed.
    """
    DELIVERY_AUTH = "delivery.auth"
    """
    SMTP authentication.

    Authenticating with the remote server using the configured relay credentials.
    """
    DELIVERY_AUTH_FAILED = "delivery.auth-failed"
    """
    SMTP authentication failed.

    The configured relay credentials were rejected by the remote server; delivery via
    this relay will fail.
    """
    DELIVERY_MAIL_FROM = "delivery.mail-from"
    """
    SMTP MAIL FROM command.

    The MAIL FROM command was sent to declare the envelope sender address to the remote
    server.
    """
    DELIVERY_MAIL_FROM_REJECTED = "delivery.mail-from-rejected"
    """
    SMTP MAIL FROM rejected.

    The remote server rejected the MAIL FROM command; the sender address or domain may
    be blocked.
    """
    DELIVERY_DELIVERED = "delivery.delivered"
    """
    Message delivered.

    The remote server accepted the message for the recipient with a 250 response;
    delivery is complete.
    """
    DELIVERY_RCPT_TO = "delivery.rcpt-to"
    """
    SMTP RCPT TO command.

    The RCPT TO command was sent to specify the envelope recipient address to the remote
    server.
    """
    DELIVERY_RCPT_TO_REJECTED = "delivery.rcpt-to-rejected"
    """
    SMTP RCPT TO rejected.

    The remote server rejected the recipient address; a DSN will be generated for
    permanent failures.
    """
    DELIVERY_RCPT_TO_FAILED = "delivery.rcpt-to-failed"
    """
    SMTP RCPT TO failed.

    The RCPT TO command could not be sent due to a connection error; delivery will be
    retried.
    """
    DELIVERY_MESSAGE_REJECTED = "delivery.message-rejected"
    """
    Message rejected by remote server.

    The remote server rejected the message data after accepting the envelope; a DSN will
    be generated.
    """
    DELIVERY_START_TLS = "delivery.start-tls"
    """
    SMTP STARTTLS command.

    Requesting a TLS upgrade on the existing SMTP connection to the remote server.
    """
    DELIVERY_START_TLS_UNAVAILABLE = "delivery.start-tls-unavailable"
    """
    STARTTLS unavailable.

    The remote server does not advertise STARTTLS; the connection will proceed
    unencrypted if policy allows.
    """
    DELIVERY_START_TLS_ERROR = "delivery.start-tls-error"
    """
    STARTTLS error.

    The TLS handshake after STARTTLS failed; the connection may fall back to plaintext
    or be abandoned depending on policy.
    """
    DELIVERY_START_TLS_DISABLED = "delivery.start-tls-disabled"
    """
    STARTTLS disabled.

    STARTTLS has been disabled in the configuration for this remote host; the connection
    will be plaintext.
    """
    DELIVERY_IMPLICIT_TLS_ERROR = "delivery.implicit-tls-error"
    """
    Implicit TLS error.

    The TLS handshake on the implicit TLS port (e.g. port 465) failed; the connection
    cannot be used.
    """
    DELIVERY_CONCURRENCY_LIMIT_EXCEEDED = "delivery.concurrency-limit-exceeded"
    """
    Concurrency limit exceeded.

    The configured maximum number of simultaneous outbound connections to this remote
    host has been reached; delivery is deferred.
    """
    DELIVERY_RATE_LIMIT_EXCEEDED = "delivery.rate-limit-exceeded"
    """
    Rate limit exceeded.

    The configured outbound message rate limit for this remote host has been reached;
    delivery is deferred until the window resets.
    """
    DELIVERY_DOUBLE_BOUNCE = "delivery.double-bounce"
    """
    Discarding message after double bounce.

    A bounce notification itself bounced; the message is permanently discarded to
    prevent a delivery loop.
    """
    DELIVERY_DSN_SUCCESS = "delivery.dsn-success"
    """
    DSN success notification.

    A delivery success notification (DSN) was generated and queued for the original
    sender.
    """
    DELIVERY_DSN_TEMP_FAIL = "delivery.dsn-temp-fail"
    """
    DSN temporary failure notification.

    A temporary failure delivery status notification was generated; the sender is
    informed that delivery is being retried.
    """
    DELIVERY_DSN_PERM_FAIL = "delivery.dsn-perm-fail"
    """
    DSN permanent failure notification.

    A permanent failure delivery status notification was generated; the sender is
    informed that the message cannot be delivered.
    """
    DELIVERY_RAW_INPUT = "delivery.raw-input"
    """
    Raw SMTP input received.

    Raw bytes received from the remote server; logged at trace level for low-level SMTP
    session debugging.
    """
    DELIVERY_RAW_OUTPUT = "delivery.raw-output"
    """
    Raw SMTP output sent.

    Raw bytes sent to the remote server; logged at trace level for low-level SMTP
    session debugging.
    """
    DKIM_PASS = "dkim.pass"
    """
    DKIM verification passed.

    The DKIM signature on the incoming message was cryptographically valid and the
    signing domain is authorized.
    """
    DKIM_NEUTRAL = "dkim.neutral"
    """
    DKIM verification neutral.

    The DKIM signature was present but the result is neither pass nor fail, typically
    due to a policy setting.
    """
    DKIM_FAIL = "dkim.fail"
    """
    DKIM verification failed.

    The DKIM signature did not verify; the message may have been tampered with or the
    key has changed since signing.
    """
    DKIM_PERM_ERROR = "dkim.perm-error"
    """
    DKIM permanent error.

    A permanent DKIM error occurred (e.g. malformed signature or missing required tag);
    the signature cannot be evaluated.
    """
    DKIM_TEMP_ERROR = "dkim.temp-error"
    """
    DKIM temporary error.

    A transient error prevented DKIM verification, such as a DNS timeout when fetching
    the public key.
    """
    DKIM_NONE = "dkim.none"
    """
    No DKIM signature.

    The message carries no DKIM signature; authentication relies on SPF and DMARC alone.
    """
    DKIM_SIGNATURE_INVALID = "dkim.signature-invalid"
    """
    DKIM signature invalid.

    The DKIM signature uses an unsupported version, algorithm or canonicalization, has
    expired, has an AUID outside the signing domain or an insecure body length tag; the
    details hold the exact error.
    """
    DKIM_PUBLIC_KEY_ERROR = "dkim.public-key-error"
    """
    DKIM public key error.

    The DKIM public key published in DNS has an unsupported key type, has been revoked
    or does not match the signature algorithm; the details hold the exact error.
    """
    DKIM_VERIFICATION_FAILED = "dkim.verification-failed"
    """
    DKIM signature verification failed.

    Cryptographic verification of the DKIM or ARC signature failed; the signature or the
    message has been altered.
    """
    DKIM_HASH_MISMATCH = "dkim.hash-mismatch"
    """
    DKIM body hash mismatch.

    The hash of the message body does not match the body hash in the DKIM signature; the
    message body was likely modified in transit.
    """
    DKIM_SIGNER_NOT_FOUND = "dkim.signer-not-found"
    """
    DKIM signer not found.

    The DKIM signing key referenced in configuration was not found; outbound messages
    will not be signed.
    """
    DKIM_BUILD_ERROR = "dkim.build-error"
    """
    DKIM build error.

    Failed to construct a DKIM signature due to a configuration or key loading error.
    """
    DKIM_SIGNATURE_CREATED = "dkim.signature-created"
    """
    DKIM signature created.

    A new DKIM signing key pair has been generated and stored, ready for publication to
    DNS.
    """
    DKIM_SIGNATURE_PUBLISHED = "dkim.signature-published"
    """
    DKIM signature published.

    The DKIM public key has been published as a DNS TXT record and is now active for
    verification by recipients.
    """
    DKIM_SIGNATURE_RETIRING = "dkim.signature-retiring"
    """
    DKIM signature retiring.

    The DKIM signing key is being phased out; the DNS record will be removed after the
    retirement period to allow in-flight messages to verify.
    """
    DKIM_SIGNATURE_RETIRED = "dkim.signature-retired"
    """
    DKIM signature retired.

    The DKIM key's retirement period has elapsed and its DNS record has been removed;
    the key is no longer in use.
    """
    DKIM_SIGNATURE_DELETED = "dkim.signature-deleted"
    """
    DKIM signature deleted.

    The DKIM signing key has been permanently deleted from the system and its DNS record
    removed.
    """
    DKIM2_INSTANCE_INVALID = "dkim2.instance-invalid"
    """
    DKIM2 Message-Instance invalid.

    A DKIM2 Message-Instance header field is missing, malformed, lacks a required tag,
    is not covered by any signature, repeats a hash algorithm or has no supported hash;
    the details hold the exact error.
    """
    DKIM2_SIGNATURE_INVALID = "dkim2.signature-invalid"
    """
    DKIM2 signature invalid.

    A DKIM2-Signature header field is missing, malformed, lacks a required tag, has an
    unexpected tag, repeats a selector, lists too many selectors or no supported
    algorithm; the details hold the exact error.
    """
    DKIM2_CHAIN_INVALID = "dkim2.chain-invalid"
    """
    DKIM2 chain invalid.

    The DKIM2 chain has a gap in its numbering, would overflow it, has too many header
    fields, or the message to sign is not a Validly Signed DKIM2 Message; the details
    hold the exact error.
    """
    DKIM2_TIMESTAMP_INVALID = "dkim2.timestamp-invalid"
    """
    DKIM2 timestamp invalid.

    A DKIM2-Signature timestamp is more than 14 days old or more than one day in the
    future; the details hold the exact error.
    """
    DKIM2_ENVELOPE_MISMATCH = "dkim2.envelope-mismatch"
    """
    DKIM2 envelope mismatch.

    The SMTP MAIL FROM or a RCPT TO does not match the mf= or rt= tags of the most
    recent DKIM2-Signature; the details hold the exact error.
    """
    DKIM2_CUSTODY_BROKEN = "dkim2.custody-broken"
    """
    DKIM2 chain of custody broken.

    The DKIM2 chain of custody is broken (a domain does not match mf=, nd= or the rt= of
    the previous hop) or a From header field is not Authentic; the details hold the
    exact error.
    """
    DKIM2_PUBLIC_KEY_ERROR = "dkim2.public-key-error"
    """
    DKIM2 public key error.

    The DKIM2 public key could not be fetched, does not exist, has multiple records, is
    malformed, does not match the signature algorithm or has been revoked; the details
    hold the exact error.
    """
    DKIM2_VERIFICATION_FAILED = "dkim2.verification-failed"
    """
    DKIM2 signature verification failed.

    One or more DKIM2-Signature selectors failed cryptographic verification; the details
    hold the exact error.
    """
    DKIM2_HASH_MISMATCH = "dkim2.hash-mismatch"
    """
    DKIM2 hash mismatch.

    The header or body hash of the message does not match the DKIM2 Message-Instance;
    the message was modified without a new instance. The details hold the exact error.
    """
    DKIM2_RECIPE_ERROR = "dkim2.recipe-error"
    """
    DKIM2 recipe error.

    A DKIM2 Message-Instance recipe is invalid JSON, does not follow the recipe schema,
    cannot record a changed header field or declares the previous body
    unreconstructable; the details hold the exact error.
    """
    DKIM2_SIGNING_FAILED = "dkim2.signing-failed"
    """
    DKIM2 signing failed.

    A configured DKIM2 signer could not sign an outgoing message, for example because of
    an invalid selector, signing domain or key; the message is sent without a DKIM2
    signature and the cause holds the exact error.
    """
    DKIM2_DSN_NOT_ALIGNED = "dkim2.dsn-not-aligned"
    """
    DKIM2 DSN signer not aligned.

    No local domain with a DKIM2 key matches a recipient in the rt= tag of the reported
    message, so the delivery status notification is sent with DKIM1 signatures only; the
    domain holds the configured DSN signing domain.
    """
    DKIM2_DSN_PROPAGATED = "dkim2.dsn-propagated"
    """
    DKIM2 DSN propagated.

    A delivery status notification about a message this server forwarded was rewritten
    without the forwarding destination and sent to the previous hop named in the DKIM2
    chain, instead of to the forwarding address.
    """
    DMARC_PASS = "dmarc.pass"
    """
    DMARC check passed.

    The message passed DMARC evaluation; either DKIM or SPF aligned with the From domain
    per the domain's policy.
    """
    DMARC_FAIL = "dmarc.fail"
    """
    DMARC check failed.

    The message failed DMARC evaluation; neither DKIM nor SPF produced an aligned pass,
    and the domain's policy may require rejection or quarantine.
    """
    DMARC_PERM_ERROR = "dmarc.perm-error"
    """
    DMARC permanent error.

    A permanent error prevented DMARC evaluation, such as a malformed policy record; the
    check result is indeterminate.
    """
    DMARC_TEMP_ERROR = "dmarc.temp-error"
    """
    DMARC temporary error.

    A transient error prevented DMARC evaluation, such as a DNS timeout when fetching
    the policy record; the check will not be retried for this message.
    """
    DMARC_NONE = "dmarc.none"
    """
    No DMARC record.

    No DMARC policy record was found for the From domain; the message is not subject to
    DMARC enforcement.
    """
    DNS_RECORD_CREATED = "dns.record-created"
    """
    DNS record created.

    The DNS provider API accepted the new record; propagation polling will begin to
    confirm visibility.
    """
    DNS_RECORD_CREATION_FAILED = "dns.record-creation-failed"
    """
    DNS record creation failed.

    The DNS provider API rejected or failed the record creation request; ACME DNS-01
    challenges or DKIM publishing may be blocked.
    """
    DNS_RECORD_DELETION_FAILED = "dns.record-deletion-failed"
    """
    DNS record deletion failed.

    The DNS provider API could not remove the record; stale challenge or DKIM records
    may remain in DNS.
    """
    DNS_RECORD_NOT_PROPAGATED = "dns.record-not-propagated"
    """
    DNS record not propagated.

    A poll of the authoritative DNS servers shows the record has not yet appeared; the
    server will retry until the propagation timeout.
    """
    DNS_RECORD_LOOKUP_FAILED = "dns.record-lookup-failed"
    """
    DNS record lookup failed.

    A DNS lookup performed during propagation polling returned an error; check DNS
    resolver connectivity.
    """
    DNS_RECORD_PROPAGATED = "dns.record-propagated"
    """
    DNS record propagated.

    The DNS record is now visible on the authoritative nameservers; propagation polling
    has completed successfully.
    """
    DNS_RECORD_PROPAGATION_TIMEOUT = "dns.record-propagation-timeout"
    """
    DNS record propagation timeout.

    The configured propagation timeout elapsed before the record became visible; the
    dependent operation (e.g. ACME challenge) may fail.
    """
    ENCRYPTION_ENCRYPTION_SKIPPED = "encryption.encryption-skipped"
    """
    Encryption skipped.

    A message that would have been encrypted at rest was stored unencrypted because the
    account's key could not be used; the details hold the reason.
    """
    ENCRYPTION_AT_REST_ENCRYPTED = "encryption.at-rest-encrypted"
    """
    Message encrypted at rest.

    A message was encrypted with the account's public key before it was stored.
    """
    ENCRYPTION_GATEWAY_ENCRYPTED = "encryption.gateway-encrypted"
    """
    Gateway encrypted message.

    The encryption gateway encrypted a message copy for a recipient using a stored,
    discovered or harvested key.
    """
    ENCRYPTION_GATEWAY_PLAINTEXT = "encryption.gateway-plaintext"
    """
    Gateway sent plaintext.

    The encryption gateway delivered a message in plaintext in opportunistic mode; the
    details hold the reason.
    """
    ENCRYPTION_GATEWAY_BOUNCED = "encryption.gateway-bounced"
    """
    Gateway bounced message.

    The encryption gateway rejected a recipient, for example because required mode found
    no usable key or the policy could not be evaluated; the recipient bounces on the
    first queue run and the details hold the reason.
    """
    ENCRYPTION_KEY_LOOKUP = "encryption.key-lookup"
    """
    Key lookup.

    A recipient key lookup against a discovery source completed; the details hold the
    source, result and latency.
    """
    ENCRYPTION_KEY_HARVESTED = "encryption.key-harvested"
    """
    Key harvested.

    A recipient key was learned from a signed message or an Autocrypt header from an
    authenticated sender.
    """
    ENCRYPTION_KEY_CHANGE = "encryption.key-change"
    """
    Key change pending approval.

    A newly discovered or harvested key differs from the active key for an address and
    is held as its replacement key; the active key stays in use until the replacement is
    approved or, for an address that is not pinned, the active key expires.
    """
    ENCRYPTION_CRL_FETCH_FAILED = "encryption.crl-fetch-failed"
    """
    CRL download failed.

    A certificate revocation list could not be downloaded; a verified certificate keeps
    its trust for up to 11 days after its last successful check, then drops to
    unverified.
    """
    ENCRYPTION_DNSSEC_BOGUS = "encryption.dnssec-bogus"
    """
    DNSSEC validation failed.

    A key lookup over DNS returned a bogus or indeterminate DNSSEC answer; the lookup is
    treated as a temporary failure.
    """
    ENCRYPTION_KEY_UNUSABLE = "encryption.key-unusable"
    """
    Encryption key unusable.

    An account's stored encryption-at-rest key could not be used when its settings were
    loaded, for example because it expired or no longer passes validation; new messages
    are stored unencrypted. The details hold the reason.
    """
    EVAL_RESULT = "eval.result"
    """
    Expression evaluation result.

    A configuration expression was evaluated and produced a result; logged at trace
    level for debugging rule logic.
    """
    EVAL_ERROR = "eval.error"
    """
    Expression evaluation error.

    A configuration expression could not be evaluated due to a syntax or runtime error;
    the rule using this expression may not behave as expected.
    """
    EVAL_DIRECTORY_NOT_FOUND = "eval.directory-not-found"
    """
    Directory not found while evaluating expression.

    An expression referenced a directory backend by name that does not exist in the
    configuration; the expression cannot be evaluated.
    """
    EVAL_STORE_NOT_FOUND = "eval.store-not-found"
    """
    Store not found while evaluating expression.

    An expression referenced a store backend by name that does not exist in the
    configuration; the expression cannot be evaluated.
    """
    HTTP_CONNECTION_START = "http.connection-start"
    """
    HTTP connection started.

    A new inbound HTTP/HTTPS connection was accepted by the server.
    """
    HTTP_CONNECTION_END = "http.connection-end"
    """
    HTTP connection ended.

    An inbound HTTP/HTTPS connection was closed after completing its requests.
    """
    HTTP_ERROR = "http.error"
    """
    HTTP error occurred.

    An error was returned during an HTTP request, such as a 4xx or 5xx response or a
    transport-level failure.
    """
    HTTP_REQUEST_URL = "http.request-url"
    """
    HTTP request URL.

    Logs the URL of an incoming HTTP request for debugging purposes.
    """
    HTTP_REQUEST_BODY = "http.request-body"
    """
    HTTP request body.

    Logs the full body of an incoming HTTP request; only emitted at trace level due to
    potentially sensitive content.
    """
    HTTP_RESPONSE_BODY = "http.response-body"
    """
    HTTP response body.

    Logs the full body of an outgoing HTTP response; only emitted at trace level due to
    potentially sensitive content.
    """
    HTTP_X_FORWARDED_MISSING = "http.x-forwarded-missing"
    """
    X-Forwarded-For header is missing.

    The server is configured to trust a reverse proxy but the X-Forwarded-For header was
    absent; the client IP cannot be determined accurately.
    """
    HTTP_X_FORWARDED_INVALID = "http.x-forwarded-invalid"
    """
    Invalid forwarding header.

    The server is configured to obtain the client IP from a forwarding header, but the
    header is present and its trusted entry is missing, unparsable or claims a loopback
    address; the request was rejected.
    """
    IMAP_CONNECTION_START = "imap.connection-start"
    """
    IMAP connection started.

    A new IMAP client connection was accepted; the server will begin processing IMAP
    commands from this client.
    """
    IMAP_CONNECTION_END = "imap.connection-end"
    """
    IMAP connection ended.

    An IMAP client connection was closed, either by the client logging out or due to a
    timeout or error.
    """
    IMAP_GET_ACL = "imap.get-acl"
    """
    IMAP GET ACL command.

    Client requested mailbox ACL.
    """
    IMAP_SET_ACL = "imap.set-acl"
    """
    IMAP SET ACL command.

    Client set mailbox ACL.
    """
    IMAP_MY_RIGHTS = "imap.my-rights"
    """
    IMAP MYRIGHTS command.

    Client requested mailbox rights.
    """
    IMAP_LIST_RIGHTS = "imap.list-rights"
    """
    IMAP LISTRIGHTS command.

    Client requested mailbox rights list.
    """
    IMAP_APPEND = "imap.append"
    """
    IMAP APPEND command.

    Client appended a message to a mailbox.
    """
    IMAP_CAPABILITIES = "imap.capabilities"
    """
    IMAP CAPABILITIES command.

    Client requested server capabilities.
    """
    IMAP_ID = "imap.id"
    """
    IMAP ID command.

    Client sent an ID command.
    """
    IMAP_CLOSE = "imap.close"
    """
    IMAP CLOSE command.

    Client closed a mailbox.
    """
    IMAP_COPY = "imap.copy"
    """
    IMAP COPY command.

    Client copied messages between mailboxes.
    """
    IMAP_MOVE = "imap.move"
    """
    IMAP MOVE command.

    Client moved messages between mailboxes.
    """
    IMAP_CREATE_MAILBOX = "imap.create-mailbox"
    """
    IMAP CREATE mailbox command.

    Client created a mailbox.
    """
    IMAP_DELETE_MAILBOX = "imap.delete-mailbox"
    """
    IMAP DELETE mailbox command.

    Client deleted a mailbox.
    """
    IMAP_RENAME_MAILBOX = "imap.rename-mailbox"
    """
    IMAP RENAME mailbox command.

    Client renamed a mailbox.
    """
    IMAP_ENABLE = "imap.enable"
    """
    IMAP ENABLE command.

    Client enabled an extension.
    """
    IMAP_COMPRESS = "imap.compress"
    """
    IMAP COMPRESS command.

    Client enabled DEFLATE compression.
    """
    IMAP_EXPUNGE = "imap.expunge"
    """
    IMAP EXPUNGE command.

    Client expunged messages.
    """
    IMAP_FETCH = "imap.fetch"
    """
    IMAP FETCH command.

    Client fetched messages.
    """
    IMAP_IDLE_START = "imap.idle-start"
    """
    IMAP IDLE start.

    Client started IDLE.
    """
    IMAP_IDLE_STOP = "imap.idle-stop"
    """
    IMAP IDLE stop.

    Client stopped IDLE.
    """
    IMAP_LIST = "imap.list"
    """
    IMAP LIST command.

    Client listed mailboxes.
    """
    IMAP_LSUB = "imap.lsub"
    """
    IMAP LSUB command.

    Client listed subscribed mailboxes.
    """
    IMAP_LOGOUT = "imap.logout"
    """
    IMAP LOGOUT command.

    Client logged out.
    """
    IMAP_NAMESPACE = "imap.namespace"
    """
    IMAP NAMESPACE command.

    Client requested namespace.
    """
    IMAP_NOOP = "imap.noop"
    """
    IMAP NOOP command.

    Client sent a NOOP command.
    """
    IMAP_SEARCH = "imap.search"
    """
    IMAP SEARCH command.

    Client searched for messages.
    """
    IMAP_SORT = "imap.sort"
    """
    IMAP SORT command.

    Client sorted messages.
    """
    IMAP_SELECT = "imap.select"
    """
    IMAP SELECT command.

    Client selected a mailbox.
    """
    IMAP_STATUS = "imap.status"
    """
    IMAP STATUS command.

    Client requested mailbox status.
    """
    IMAP_STORE = "imap.store"
    """
    IMAP STORE command.

    Client stored flags.
    """
    IMAP_SUBSCRIBE = "imap.subscribe"
    """
    IMAP SUBSCRIBE command.

    Client subscribed to a mailbox.
    """
    IMAP_UNSUBSCRIBE = "imap.unsubscribe"
    """
    IMAP UNSUBSCRIBE command.

    Client unsubscribed from a mailbox.
    """
    IMAP_THREAD = "imap.thread"
    """
    IMAP THREAD command.

    Client requested message threads.
    """
    IMAP_UID_BATCHES = "imap.uid-batches"
    """
    IMAP UIDBATCHES command.

    Client requested the UID ranges that split the selected mailbox into equally sized
    batches.
    """
    IMAP_GET_QUOTA = "imap.get-quota"
    """
    IMAP GETQUOTA command.

    Client requested mailbox quota.
    """
    IMAP_GET_METADATA = "imap.get-metadata"
    """
    IMAP GETMETADATA command.

    Client requested server or mailbox annotations.
    """
    IMAP_SET_METADATA = "imap.set-metadata"
    """
    IMAP SETMETADATA command.

    Client set or removed server or mailbox annotations.
    """
    IMAP_ERROR = "imap.error"
    """
    IMAP error occurred.

    An error occurred during an IMAP command.
    """
    IMAP_RAW_INPUT = "imap.raw-input"
    """
    Raw IMAP input received.

    Raw bytes received from the IMAP client; logged at trace level for low-level IMAP
    session debugging.
    """
    IMAP_RAW_OUTPUT = "imap.raw-output"
    """
    Raw IMAP output sent.

    Raw bytes sent to the IMAP client; logged at trace level for low-level IMAP session
    debugging.
    """
    INCOMING_REPORT_DMARC_REPORT = "incoming-report.dmarc-report"
    """
    DMARC report received.

    An aggregate DMARC report was received from a remote mail server and successfully
    parsed for processing.
    """
    INCOMING_REPORT_DMARC_REPORT_WITH_WARNINGS = (
        "incoming-report.dmarc-report-with-warnings"
    )
    """
    DMARC report received with warnings.

    A DMARC aggregate report was received and parsed but contained non-fatal issues;
    some data may have been skipped.
    """
    INCOMING_REPORT_TLS_REPORT = "incoming-report.tls-report"
    """
    TLS report received.

    A TLS-RPT report was received from a remote mail server and successfully parsed for
    processing.
    """
    INCOMING_REPORT_TLS_REPORT_WITH_WARNINGS = (
        "incoming-report.tls-report-with-warnings"
    )
    """
    TLS report received with warnings.

    A TLS-RPT report was received and parsed but contained non-fatal issues; some data
    may have been skipped.
    """
    INCOMING_REPORT_ABUSE_REPORT = "incoming-report.abuse-report"
    """
    Abuse report received.

    An ARF abuse report (e.g. spam complaint) was received from a feedback loop
    provider.
    """
    INCOMING_REPORT_AUTH_FAILURE_REPORT = "incoming-report.auth-failure-report"
    """
    Authentication failure report received.

    An ARF authentication failure report was received, indicating a message failed DKIM,
    SPF, or DMARC at a remote site.
    """
    INCOMING_REPORT_FRAUD_REPORT = "incoming-report.fraud-report"
    """
    Fraud report received.

    An ARF fraud report was received, indicating a message was identified as phishing or
    a scam at the remote site.
    """
    INCOMING_REPORT_NOT_SPAM_REPORT = "incoming-report.not-spam-report"
    """
    Not spam report received.

    An ARF not-spam report was received, indicating a false-positive spam classification
    by the remote site.
    """
    INCOMING_REPORT_VIRUS_REPORT = "incoming-report.virus-report"
    """
    Virus report received.

    An ARF virus report was received, indicating a message was identified as containing
    malware at the remote site.
    """
    INCOMING_REPORT_OTHER_REPORT = "incoming-report.other-report"
    """
    Other type of report received.

    An ARF report of an unrecognized type was received; it was logged but could not be
    classified for processing.
    """
    INCOMING_REPORT_MESSAGE_PARSE_FAILED = "incoming-report.message-parse-failed"
    """
    Failed to parse incoming report message.

    The outer email message containing the report could not be parsed; the report
    contents cannot be processed.
    """
    INCOMING_REPORT_DMARC_PARSE_FAILED = "incoming-report.dmarc-parse-failed"
    """
    Failed to parse DMARC report.

    The XML payload of the DMARC aggregate report could not be parsed; the report data
    will not be recorded.
    """
    INCOMING_REPORT_TLS_RPC_PARSE_FAILED = "incoming-report.tls-rpc-parse-failed"
    """
    Failed to parse TLS RPC report.

    The JSON payload of the TLS-RPT report could not be parsed; the report data will not
    be recorded.
    """
    INCOMING_REPORT_ARF_PARSE_FAILED = "incoming-report.arf-parse-failed"
    """
    Failed to parse ARF report.

    The ARF (Abuse Reporting Format) feedback report could not be parsed; the complaint
    data will not be recorded.
    """
    INCOMING_REPORT_DECOMPRESS_ERROR = "incoming-report.decompress-error"
    """
    Error decompressing report.

    The report attachment could not be decompressed (e.g. corrupt gzip); the report
    contents cannot be processed.
    """
    IPREV_PASS = "iprev.pass"
    """
    IPREV check passed.

    The connecting IP's reverse DNS resolved to a hostname that in turn resolved back to
    the same IP, confirming a matching forward-confirmed reverse DNS.
    """
    IPREV_FAIL = "iprev.fail"
    """
    IPREV check failed.

    The connecting IP either has no reverse DNS or the forward lookup of that hostname
    did not resolve back to the original IP.
    """
    IPREV_PERM_ERROR = "iprev.perm-error"
    """
    IPREV permanent error.

    A permanent DNS error prevented the reverse lookup from completing; the IPREV result
    is indeterminate.
    """
    IPREV_TEMP_ERROR = "iprev.temp-error"
    """
    IPREV temporary error.

    A transient DNS error prevented the reverse lookup from completing; the IPREV result
    is indeterminate for this message.
    """
    IPREV_NONE = "iprev.none"
    """
    No IPREV record.

    No PTR record exists for the connecting IP address; IPREV cannot be evaluated.
    """
    JMAP_METHOD_CALL = "jmap.method-call"
    """
    JMAP method call.

    A JMAP API method was invoked by a client; logged for debugging API usage and
    performance.
    """
    JMAP_INVALID_ARGUMENTS = "jmap.invalid-arguments"
    """
    Invalid JMAP arguments.

    The client supplied arguments that do not conform to the JMAP method specification;
    the call is rejected with an invalidArguments error.
    """
    JMAP_REQUEST_TOO_LARGE = "jmap.request-too-large"
    """
    JMAP request too large.

    The JMAP request body exceeds the server's configured maximum size limit and is
    rejected.
    """
    JMAP_STATE_MISMATCH = "jmap.state-mismatch"
    """
    JMAP state mismatch.

    The client's ifInState or ifNotInState condition was not satisfied; the operation is
    rejected to prevent conflicting changes.
    """
    JMAP_ANCHOR_NOT_FOUND = "jmap.anchor-not-found"
    """
    JMAP anchor not found.

    The anchor object ID referenced in a paginated query was not found; the result
    window cannot be positioned.
    """
    JMAP_UNSUPPORTED_FILTER = "jmap.unsupported-filter"
    """
    Unsupported JMAP filter.

    The client used a filter operator or property that is not supported by this server
    implementation.
    """
    JMAP_UNSUPPORTED_SORT = "jmap.unsupported-sort"
    """
    Unsupported JMAP sort.

    The client requested sorting by a property that is not supported by this server
    implementation.
    """
    JMAP_UNKNOWN_METHOD = "jmap.unknown-method"
    """
    Unknown JMAP method.

    The client called a method name that is not recognized; check that the required
    capability is included in the session.
    """
    JMAP_INVALID_RESULT_REFERENCE = "jmap.invalid-result-reference"
    """
    Invalid JMAP result reference.

    A back-reference to a previous method result in the same request was invalid or
    pointed to a non-existent result.
    """
    JMAP_FORBIDDEN = "jmap.forbidden"
    """
    JMAP operation forbidden.

    The authenticated account does not have permission to perform this JMAP operation on
    the requested resource.
    """
    JMAP_ACCOUNT_NOT_FOUND = "jmap.account-not-found"
    """
    JMAP account not found.

    The account ID supplied in the JMAP request does not exist or is not accessible to
    the authenticated user.
    """
    JMAP_ACCOUNT_NOT_SUPPORTED_BY_METHOD = "jmap.account-not-supported-by-method"
    """
    JMAP account not supported by method.

    The requested JMAP method is not available for the specified account type.
    """
    JMAP_ACCOUNT_READ_ONLY = "jmap.account-read-only"
    """
    JMAP account is read-only.

    The client attempted a write operation on an account that only allows read access.
    """
    JMAP_FROM_ACCOUNT_NOT_FOUND = "jmap.from-account-not-found"
    """
    JMAP source account not found.

    The fromAccountId supplied in a JMAP copy request does not exist or is not
    accessible to the authenticated user.
    """
    JMAP_FROM_ACCOUNT_NOT_SUPPORTED_BY_METHOD = (
        "jmap.from-account-not-supported-by-method"
    )
    """
    JMAP source account not supported by method.

    The fromAccountId supplied in a JMAP copy request is accessible, but the data type
    being copied is not shared with the authenticated user.
    """
    JMAP_NOT_FOUND = "jmap.not-found"
    """
    JMAP resource not found.

    The requested object ID does not exist in the account or has been destroyed.
    """
    JMAP_CANNOT_CALCULATE_CHANGES = "jmap.cannot-calculate-changes"
    """
    Cannot calculate JMAP changes.

    The server cannot compute the change delta since the client's state token; the
    client must perform a full resync.
    """
    JMAP_UNKNOWN_DATA_TYPE = "jmap.unknown-data-type"
    """
    Unknown JMAP data type.

    The client referenced a data type that is not supported or not enabled via the
    session capabilities.
    """
    JMAP_UNKNOWN_CAPABILITY = "jmap.unknown-capability"
    """
    Unknown JMAP capability.

    The request included a capability URI that the server does not recognize.
    """
    JMAP_NOT_JSON = "jmap.not-json"
    """
    JMAP request is not JSON.

    The request body could not be parsed as JSON; the entire JMAP request is rejected.
    """
    JMAP_NOT_REQUEST = "jmap.not-request"
    """
    JMAP input is not a request.

    The JSON body was valid but did not conform to the JMAP Request object structure.
    """
    JMAP_WEBSOCKET_START = "jmap.websocket-start"
    """
    JMAP WebSocket connection started.

    A client established a JMAP-over-WebSocket connection for push updates and
    multiplexed API calls.
    """
    JMAP_WEBSOCKET_STOP = "jmap.websocket-stop"
    """
    JMAP WebSocket connection stopped.

    A JMAP WebSocket connection was closed by the client or due to a timeout.
    """
    JMAP_WEBSOCKET_ERROR = "jmap.websocket-error"
    """
    JMAP WebSocket error.

    An error occurred on a JMAP WebSocket connection; the connection may have been
    terminated.
    """
    JMAP_EXPAND_DURATION_TOO_LARGE = "jmap.expand-duration-too-large"
    """
    JMAP expansion duration too large.

    The requested expansion time span of a CalendarEvent/query exceeds the server limit;
    the call is rejected.
    """
    JMAP_CANNOT_CALCULATE_OCCURRENCES = "jmap.cannot-calculate-occurrences"
    """
    Cannot calculate JMAP occurrences.

    The server could not expand the recurrence occurrences of a CalendarEvent/query; the
    call is rejected.
    """
    JMAP_TOO_LARGE = "jmap.too-large"
    """
    JMAP time span too large.

    The requested time span exceeds the server limit (Principal/getAvailability); the
    call is rejected.
    """
    JMAP_RATE_LIMIT = "jmap.rate-limit"
    """
    JMAP rate limit exceeded.

    The client exceeded a rate limit for this method; the call is rejected until the
    rate window allows further requests.
    """
    JMAP_OBJECT_NOT_FOUND = "jmap.object-not-found"
    """
    JMAP object not found.

    A method-level not found error, for example an unknown or invisible principal in
    Principal/getAvailability.
    """
    LIMIT_SIZE_REQUEST = "limit.size-request"
    """
    Request size limit reached.

    The incoming request body exceeds the configured maximum request size; the request
    is rejected.
    """
    LIMIT_SIZE_UPLOAD = "limit.size-upload"
    """
    Upload size limit reached.

    The uploaded blob exceeds the configured maximum upload size; the upload is
    rejected.
    """
    LIMIT_CALLS_IN = "limit.calls-in"
    """
    Incoming calls limit reached.

    The number of method calls in a single JMAP request exceeds the server's configured
    maximum.
    """
    LIMIT_CONCURRENT_REQUEST = "limit.concurrent-request"
    """
    Concurrent request limit reached.

    The number of simultaneous in-flight requests from this account or IP has reached
    the configured limit; the request is rejected.
    """
    LIMIT_CONCURRENT_UPLOAD = "limit.concurrent-upload"
    """
    Concurrent upload limit reached.

    The number of simultaneous blob uploads from this account has reached the configured
    limit.
    """
    LIMIT_CONCURRENT_CONNECTION = "limit.concurrent-connection"
    """
    Concurrent connection limit reached.

    The number of simultaneous connections to this listener has reached its configured
    limit; new connections are refused.
    """
    LIMIT_QUOTA = "limit.quota"
    """
    Quota limit reached.

    The account's storage quota has been reached; new messages or objects cannot be
    stored until space is freed.
    """
    LIMIT_BLOB_QUOTA = "limit.blob-quota"
    """
    Blob quota limit reached.

    The account's blob storage quota has been reached; blob uploads will be rejected
    until space is freed.
    """
    LIMIT_TENANT_QUOTA = "limit.tenant-quota"
    """
    Tenant quota limit reached.

    A tenant-level quota (users, domains, or storage) has been reached; operations that
    would exceed it are being rejected.
    """
    LIMIT_TOO_MANY_REQUESTS = "limit.too-many-requests"
    """
    Too many requests.

    The client has exceeded the configured request rate limit; requests are being
    throttled until the window resets.
    """
    LIMIT_MEMORY_BUDGET = "limit.memory-budget"
    """
    Memory budget exceeded.

    The memory reserved for buffering messages and blobs in transit has reached the
    configured maximum; the operation is rejected with a temporary error and the client
    is expected to retry later. Persistent occurrences indicate that the maximum
    buffered memory setting is too low for the load, or that the server is being flooded
    with large transfers.
    """
    MAIL_AUTH_PARSE_ERROR = "mail-auth.parse-error"
    """
    Mail authentication parse error.

    A DKIM, SPF, or ARC header could not be parsed; the affected authentication check
    will be skipped for this message.
    """
    MAIL_AUTH_MISSING_PARAMETERS = "mail-auth.missing-parameters"
    """
    Missing mail authentication parameters.

    A required parameter for mail authentication (e.g. a mandatory DKIM tag) was absent;
    the check cannot proceed.
    """
    MAIL_AUTH_NO_HEADERS_FOUND = "mail-auth.no-headers-found"
    """
    No headers found in message.

    The message contains no headers relevant to mail authentication; signing or
    verification cannot be performed.
    """
    MAIL_AUTH_CRYPTO = "mail-auth.crypto"
    """
    Crypto error during mail authentication.

    A cryptographic operation (signing or verification) failed during mail
    authentication processing.
    """
    MAIL_AUTH_IO = "mail-auth.io"
    """
    I/O error during mail authentication.

    An I/O error occurred while reading message data for mail authentication processing.
    """
    MAIL_AUTH_BASE64 = "mail-auth.base64"
    """
    Base64 error during mail authentication.

    A base64-encoded value in a mail authentication header (e.g. a DKIM signature) could
    not be decoded.
    """
    MAIL_AUTH_DNS_ERROR = "mail-auth.dns-error"
    """
    DNS error.

    A DNS query required for mail authentication (e.g. fetching a DKIM public key or SPF
    record) returned an error.
    """
    MAIL_AUTH_DNS_RECORD_NOT_FOUND = "mail-auth.dns-record-not-found"
    """
    DNS record not found.

    The DNS record needed for mail authentication (e.g. a DKIM key or SPF policy) does
    not exist.
    """
    MAIL_AUTH_DNS_INVALID_RECORD_TYPE = "mail-auth.dns-invalid-record-type"
    """
    Invalid DNS record type.

    The DNS response for a mail authentication lookup returned an unexpected record
    type.
    """
    MAIL_AUTH_POLICY_NOT_ALIGNED = "mail-auth.policy-not-aligned"
    """
    Policy not aligned.

    The authenticated domain does not align with the message's From header as required
    by DMARC policy.
    """
    MANAGE_SIEVE_CONNECTION_START = "manage-sieve.connection-start"
    """
    ManageSieve connection started.

    A new ManageSieve client connection was accepted; the client can now upload,
    download, and manage Sieve filter scripts.
    """
    MANAGE_SIEVE_CONNECTION_END = "manage-sieve.connection-end"
    """
    ManageSieve connection ended.

    A ManageSieve client connection was closed, either by logout, timeout, or error.
    """
    MANAGE_SIEVE_CREATE_SCRIPT = "manage-sieve.create-script"
    """
    ManageSieve CREATE script command.

    Client created a script.
    """
    MANAGE_SIEVE_UPDATE_SCRIPT = "manage-sieve.update-script"
    """
    ManageSieve UPDATE script command.

    Client updated a script.
    """
    MANAGE_SIEVE_GET_SCRIPT = "manage-sieve.get-script"
    """
    ManageSieve GET script command.

    Client fetched a script.
    """
    MANAGE_SIEVE_DELETE_SCRIPT = "manage-sieve.delete-script"
    """
    ManageSieve DELETE script command.

    Client deleted a script.
    """
    MANAGE_SIEVE_RENAME_SCRIPT = "manage-sieve.rename-script"
    """
    ManageSieve RENAME script command.

    Client renamed a script.
    """
    MANAGE_SIEVE_CHECK_SCRIPT = "manage-sieve.check-script"
    """
    ManageSieve CHECK script command.

    Client checked a script.
    """
    MANAGE_SIEVE_HAVE_SPACE = "manage-sieve.have-space"
    """
    ManageSieve HAVESPACE command.

    Client checked for space.
    """
    MANAGE_SIEVE_LIST_SCRIPTS = "manage-sieve.list-scripts"
    """
    ManageSieve LIST scripts command.

    Client listed scripts.
    """
    MANAGE_SIEVE_SET_ACTIVE = "manage-sieve.set-active"
    """
    ManageSieve SET ACTIVE command.

    Client set an active script.
    """
    MANAGE_SIEVE_CAPABILITIES = "manage-sieve.capabilities"
    """
    ManageSieve CAPABILITIES command.

    Client requested server capabilities.
    """
    MANAGE_SIEVE_START_TLS = "manage-sieve.start-tls"
    """
    ManageSieve STARTTLS command.

    Client requested TLS.
    """
    MANAGE_SIEVE_UNAUTHENTICATE = "manage-sieve.unauthenticate"
    """
    ManageSieve UNAUTHENTICATE command.

    Client unauthenticated.
    """
    MANAGE_SIEVE_LOGOUT = "manage-sieve.logout"
    """
    ManageSieve LOGOUT command.

    Client logged out.
    """
    MANAGE_SIEVE_NOOP = "manage-sieve.noop"
    """
    ManageSieve NOOP command.

    Client sent a NOOP command.
    """
    MANAGE_SIEVE_ERROR = "manage-sieve.error"
    """
    ManageSieve error occurred.

    An error occurred during a ManageSieve command.
    """
    MANAGE_SIEVE_RAW_INPUT = "manage-sieve.raw-input"
    """
    Raw ManageSieve input received.

    Raw bytes received from the ManageSieve client; logged at trace level for low-level
    protocol debugging.
    """
    MANAGE_SIEVE_RAW_OUTPUT = "manage-sieve.raw-output"
    """
    Raw ManageSieve output sent.

    Raw bytes sent to the ManageSieve client; logged at trace level for low-level
    protocol debugging.
    """
    MESSAGE_INGEST_HAM = "message-ingest.ham"
    """
    Message ingested.

    An inbound message passed spam checks and was successfully delivered to the
    recipient's mailbox.
    """
    MESSAGE_INGEST_SPAM = "message-ingest.spam"
    """
    Possible spam message ingested.

    An inbound message was classified as likely spam and delivered to the Junk folder
    rather than the inbox.
    """
    MESSAGE_INGEST_IMAP_APPEND = "message-ingest.imap-append"
    """
    Message appended via IMAP.

    A message was directly appended to a mailbox by an IMAP client using the APPEND
    command.
    """
    MESSAGE_INGEST_JMAP_APPEND = "message-ingest.jmap-append"
    """
    Message appended via JMAP.

    A message was directly appended to a mailbox via the JMAP Email/import method.
    """
    MESSAGE_INGEST_DUPLICATE = "message-ingest.duplicate"
    """
    Skipping duplicate message.

    An incoming message was detected as a duplicate of one already delivered; it has
    been discarded to prevent duplicates in the mailbox.
    """
    MESSAGE_INGEST_ERROR = "message-ingest.error"
    """
    Message ingestion error.

    An error occurred while storing an inbound message; the message may not have been
    delivered to the recipient.
    """
    MILTER_READ = "milter.read"
    """
    Reading from Milter.

    Raw data was read from the Milter socket; logged at trace level for low-level Milter
    protocol debugging.
    """
    MILTER_WRITE = "milter.write"
    """
    Writing to Milter.

    Raw data was written to the Milter socket; logged at trace level for low-level
    Milter protocol debugging.
    """
    MILTER_ACTION_ACCEPT = "milter.action-accept"
    """
    Milter action: Accept.

    The Milter requested to accept the message.
    """
    MILTER_ACTION_DISCARD = "milter.action-discard"
    """
    Milter action: Discard.

    The Milter requested to discard the message.
    """
    MILTER_ACTION_REJECT = "milter.action-reject"
    """
    Milter action: Reject.

    The Milter requested to reject the message.
    """
    MILTER_ACTION_TEMP_FAIL = "milter.action-temp-fail"
    """
    Milter action: Temporary failure.

    The Milter requested to temporarily fail the message.
    """
    MILTER_ACTION_REPLY_CODE = "milter.action-reply-code"
    """
    Milter action: Reply code.

    The Milter requested a reply code.
    """
    MILTER_ACTION_CONNECTION_FAILURE = "milter.action-connection-failure"
    """
    Milter action: Connection failure.

    The Milter requested a connection failure.
    """
    MILTER_ACTION_SHUTDOWN = "milter.action-shutdown"
    """
    Milter action: Shutdown.

    The Milter requested a shutdown.
    """
    MILTER_IO_ERROR = "milter.io-error"
    """
    Milter I/O error.

    An I/O error occurred with the Milter.
    """
    MILTER_FRAME_TOO_LARGE = "milter.frame-too-large"
    """
    Milter frame too large.

    The Milter frame was too large.
    """
    MILTER_FRAME_INVALID = "milter.frame-invalid"
    """
    Invalid Milter frame.

    The Milter frame was invalid.
    """
    MILTER_UNEXPECTED_RESPONSE = "milter.unexpected-response"
    """
    Unexpected Milter response.

    An unexpected response was received from the Milter.
    """
    MILTER_TIMEOUT = "milter.timeout"
    """
    Milter timeout.

    A timeout occurred with the Milter.
    """
    MILTER_TLS_INVALID_NAME = "milter.tls-invalid-name"
    """
    Invalid TLS name for Milter.

    The Milter TLS name is invalid.
    """
    MILTER_DISCONNECTED = "milter.disconnected"
    """
    Milter disconnected.

    The Milter disconnected.
    """
    MILTER_PARSE_ERROR = "milter.parse-error"
    """
    Milter parse error.

    An error occurred while parsing the Milter response.
    """
    MTA_HOOK_ACTION_ACCEPT = "mta-hook.action-accept"
    """
    MTA hook action: Accept.

    The MTA hook requested to accept the message.
    """
    MTA_HOOK_ACTION_DISCARD = "mta-hook.action-discard"
    """
    MTA hook action: Discard.

    The MTA hook requested to discard the message.
    """
    MTA_HOOK_ACTION_REJECT = "mta-hook.action-reject"
    """
    MTA hook action: Reject.

    The MTA hook requested to reject the message.
    """
    MTA_HOOK_ACTION_QUARANTINE = "mta-hook.action-quarantine"
    """
    MTA hook action: Quarantine.

    The MTA hook requested to quarantine the message.
    """
    MTA_HOOK_ERROR = "mta-hook.error"
    """
    MTA hook error.

    An error occurred with the MTA hook.
    """
    MTA_STS_AUTHORIZED = "mta-sts.authorized"
    """
    Host authorized by MTA-STS policy.

    The remote mail server's hostname matches the MTA-STS policy for the recipient
    domain; the TLS connection is permitted.
    """
    MTA_STS_NOT_AUTHORIZED = "mta-sts.not-authorized"
    """
    Host not authorized by MTA-STS policy.

    The remote mail server's hostname is not listed in the MTA-STS policy; delivery may
    be blocked depending on the policy mode.
    """
    MTA_STS_POLICY_FETCH = "mta-sts.policy-fetch"
    """
    Fetched MTA-STS policy.

    The MTA-STS policy for the recipient domain was successfully retrieved and cached
    for outbound delivery decisions.
    """
    MTA_STS_POLICY_NOT_FOUND = "mta-sts.policy-not-found"
    """
    MTA-STS policy not found.

    No MTA-STS policy exists for this recipient domain; TLS enforcement via MTA-STS is
    not applied.
    """
    MTA_STS_POLICY_FETCH_ERROR = "mta-sts.policy-fetch-error"
    """
    Error fetching MTA-STS policy.

    The MTA-STS policy could not be retrieved from the domain's HTTPS endpoint; TLS
    enforcement may fall back to best-effort.
    """
    MTA_STS_INVALID_POLICY = "mta-sts.invalid-policy"
    """
    Invalid MTA-STS policy.

    The retrieved MTA-STS policy file is malformed or contains invalid directives; it
    cannot be applied.
    """
    NETWORK_LISTEN_START = "network.listen-start"
    """
    Network listener started.

    A network listener is now accepting connections on the configured address and port.
    """
    NETWORK_LISTEN_STOP = "network.listen-stop"
    """
    Network listener stopped.

    A network listener has been shut down and is no longer accepting new connections.
    """
    NETWORK_LISTEN_ERROR = "network.listen-error"
    """
    Network listener error.

    The network listener encountered a fatal error and may have stopped accepting
    connections.
    """
    NETWORK_BIND_ERROR = "network.bind-error"
    """
    Network bind error.

    Failed to bind the listener to the configured address and port; the port may already
    be in use or permissions may be insufficient.
    """
    NETWORK_READ_ERROR = "network.read-error"
    """
    Network read error.

    An error occurred while reading data from a client connection; the connection may
    have been dropped by the client.
    """
    NETWORK_WRITE_ERROR = "network.write-error"
    """
    Network write error.

    An error occurred while writing data to a client connection; the connection may have
    been closed unexpectedly.
    """
    NETWORK_FLUSH_ERROR = "network.flush-error"
    """
    Network flush error.

    An error occurred while flushing buffered data to a client connection.
    """
    NETWORK_ACCEPT_ERROR = "network.accept-error"
    """
    Network accept error.

    An error occurred while accepting a new incoming connection; this is often transient
    and the listener continues running.
    """
    NETWORK_SPLIT_ERROR = "network.split-error"
    """
    Network split error.

    An error occurred while splitting a TLS stream into read and write halves; the
    connection cannot be used.
    """
    NETWORK_TIMEOUT = "network.timeout"
    """
    Network timeout.

    A network operation exceeded its configured timeout; the connection will be closed.
    """
    NETWORK_CLOSED = "network.closed"
    """
    Network connection closed.

    A network connection was closed cleanly after completing its session.
    """
    NETWORK_PROXY_ERROR = "network.proxy-error"
    """
    Proxy protocol error.

    The PROXY protocol header from the upstream load balancer was missing or malformed;
    the real client IP cannot be determined.
    """
    NETWORK_SET_OPT_ERROR = "network.set-opt-error"
    """
    Network set option error.

    Failed to set a socket option (e.g. TCP keepalive or buffer size) on a connection;
    the connection may behave unexpectedly.
    """
    OUTGOING_REPORT_SPF_REPORT = "outgoing-report.spf-report"
    """
    SPF report sent.

    An SPF failure report was sent to the address specified in the domain's SPF record.
    """
    OUTGOING_REPORT_SPF_RATE_LIMITED = "outgoing-report.spf-rate-limited"
    """
    SPF report rate limited.

    An SPF failure report was suppressed because the reporting rate limit for this
    domain has been reached.
    """
    OUTGOING_REPORT_DKIM_REPORT = "outgoing-report.dkim-report"
    """
    DKIM report sent.

    A DKIM failure report was sent to the address specified in the DKIM signature's
    reporting tag.
    """
    OUTGOING_REPORT_DKIM_RATE_LIMITED = "outgoing-report.dkim-rate-limited"
    """
    DKIM report rate limited.

    A DKIM failure report was suppressed because the reporting rate limit for this
    selector has been reached.
    """
    OUTGOING_REPORT_DMARC_REPORT = "outgoing-report.dmarc-report"
    """
    DMARC report sent.

    A DMARC failure report was sent to the address specified in the domain's DMARC
    policy record.
    """
    OUTGOING_REPORT_DMARC_RATE_LIMITED = "outgoing-report.dmarc-rate-limited"
    """
    DMARC report rate limited.

    A DMARC failure report was suppressed because the reporting rate limit for this
    domain has been reached.
    """
    OUTGOING_REPORT_DMARC_AGGREGATE_REPORT = "outgoing-report.dmarc-aggregate-report"
    """
    DMARC aggregate is being prepared.

    A DMARC aggregate report is being compiled and will be sent to the domain's rua
    address at the scheduled interval.
    """
    OUTGOING_REPORT_TLS_AGGREGATE = "outgoing-report.tls-aggregate"
    """
    TLS aggregate report is being prepared.

    A TLS-RPT aggregate report is being compiled and will be sent to the domain's TLS
    reporting address at the scheduled interval.
    """
    OUTGOING_REPORT_HTTP_SUBMISSION = "outgoing-report.http-submission"
    """
    Report submitted via HTTP.

    The report was submitted to the recipient's reporting endpoint via an HTTP POST
    request.
    """
    OUTGOING_REPORT_UNAUTHORIZED_REPORTING_ADDRESS = (
        "outgoing-report.unauthorized-reporting-address"
    )
    """
    Unauthorized reporting address.

    The external reporting address for this domain is not authorized via a DNS
    verification record; the report will not be sent.
    """
    OUTGOING_REPORT_REPORTING_ADDRESS_VALIDATION_ERROR = (
        "outgoing-report.reporting-address-validation-error"
    )
    """
    Error validating reporting address.

    The DNS verification check for the external reporting address failed; the report
    cannot be sent to that address.
    """
    OUTGOING_REPORT_NOT_FOUND = "outgoing-report.not-found"
    """
    Report not found.

    The report referenced for submission could not be found in the queue; it may have
    already been sent or expired.
    """
    OUTGOING_REPORT_SUBMISSION_ERROR = "outgoing-report.submission-error"
    """
    Error submitting report.

    An error occurred while submitting the report via email or HTTP; the submission may
    be retried.
    """
    OUTGOING_REPORT_NO_RECIPIENTS_FOUND = "outgoing-report.no-recipients-found"
    """
    No recipients found for report.

    No valid reporting addresses were found for this domain; the report will not be
    sent.
    """
    OUTGOING_REPORT_LOCKED = "outgoing-report.locked"
    """
    Report is locked by another process.

    Another cluster node is currently processing this report; this node will skip it to
    avoid duplicate submissions.
    """
    OUTGOING_REPORT_MAX_SIZE_EXCEEDED = "outgoing-report.max-size-exceeded"
    """
    Report size exceeds maximum.

    The compiled report exceeds the configured maximum size and will be truncated or
    split before sending.
    """
    POP3_CONNECTION_START = "pop3.connection-start"
    """
    POP3 connection started.

    A new POP3 client connection was accepted; the server will begin processing POP3
    commands from this client.
    """
    POP3_CONNECTION_END = "pop3.connection-end"
    """
    POP3 connection ended.

    A POP3 client connection was closed, either by the client sending QUIT or due to a
    timeout or error.
    """
    POP3_DELETE = "pop3.delete"
    """
    POP3 DELETE command.

    Client deleted a message.
    """
    POP3_RESET = "pop3.reset"
    """
    POP3 RESET command.

    Client reset the session.
    """
    POP3_QUIT = "pop3.quit"
    """
    POP3 QUIT command.

    Client quit the session.
    """
    POP3_FETCH = "pop3.fetch"
    """
    POP3 FETCH command.

    Client fetched a message.
    """
    POP3_LIST = "pop3.list"
    """
    POP3 LIST command.

    Client listed messages.
    """
    POP3_LIST_MESSAGE = "pop3.list-message"
    """
    POP3 LIST specific message command.

    Client listed a specific message.
    """
    POP3_UIDL = "pop3.uidl"
    """
    POP3 UIDL command.

    Client requested unique identifiers.
    """
    POP3_UIDL_MESSAGE = "pop3.uidl-message"
    """
    POP3 UIDL specific message command.

    Client requested a specific unique identifier.
    """
    POP3_STAT = "pop3.stat"
    """
    POP3 STAT command.

    Client requested mailbox status.
    """
    POP3_NOOP = "pop3.noop"
    """
    POP3 NOOP command.

    Client sent a NOOP command.
    """
    POP3_CAPABILITIES = "pop3.capabilities"
    """
    POP3 CAPABILITIES command.

    Client requested server capabilities.
    """
    POP3_START_TLS = "pop3.start-tls"
    """
    POP3 STARTTLS command.

    Client requested TLS.
    """
    POP3_UTF8 = "pop3.utf8"
    """
    POP3 UTF8 command.

    Client requested UTF-8 support.
    """
    POP3_ERROR = "pop3.error"
    """
    POP3 error occurred.

    An error occurred during a POP3 command.
    """
    POP3_RAW_INPUT = "pop3.raw-input"
    """
    Raw POP3 input received.

    Raw bytes received from the POP3 client; logged at trace level for low-level POP3
    session debugging.
    """
    POP3_RAW_OUTPUT = "pop3.raw-output"
    """
    Raw POP3 output sent.

    Raw bytes sent to the POP3 client; logged at trace level for low-level POP3 session
    debugging.
    """
    PUSH_SUBSCRIPTION_SUCCESS = "push-subscription.success"
    """
    Push subscription successful.

    A push notification was successfully delivered to the client's registered push
    endpoint.
    """
    PUSH_SUBSCRIPTION_ERROR = "push-subscription.error"
    """
    Push subscription error.

    A push notification could not be delivered to the client's endpoint; the
    subscription may be stale or the endpoint unreachable.
    """
    PUSH_SUBSCRIPTION_NOT_FOUND = "push-subscription.not-found"
    """
    Push subscription not found.

    A push notification could not be sent because the referenced subscription no longer
    exists in the database.
    """
    QUEUE_STARTED = "queue.started"
    """
    MTA queue started.

    The outbound MTA message queue has started and is ready to process and deliver
    queued messages.
    """
    QUEUE_MESSAGE_QUEUED = "queue.message-queued"
    """
    Queued message for delivery.

    An inbound message was accepted and placed into the outbound delivery queue for
    processing.
    """
    QUEUE_AUTHENTICATED_MESSAGE_QUEUED = "queue.authenticated-message-queued"
    """
    Queued message submission for delivery.

    A message submitted by an authenticated SMTP client was accepted and placed into the
    outbound delivery queue.
    """
    QUEUE_REPORT_QUEUED = "queue.report-queued"
    """
    Queued report for delivery.

    A DMARC, TLS-RPT, or ARF report was placed into the delivery queue for sending to
    the recipient domain.
    """
    QUEUE_DSN_QUEUED = "queue.dsn-queued"
    """
    Queued DSN for delivery.

    A delivery status notification (bounce or success) was placed into the queue for
    delivery back to the original sender.
    """
    QUEUE_AUTOGENERATED_QUEUED = "queue.autogenerated-queued"
    """
    Queued autogenerated message for delivery.

    A system-generated message (e.g. calendar notification or auto-reply) was placed
    into the delivery queue.
    """
    QUEUE_RESCHEDULED = "queue.rescheduled"
    """
    Message rescheduled for delivery.

    A delivery attempt failed with a temporary error; the message has been rescheduled
    for a later retry.
    """
    QUEUE_LOCKED = "queue.locked"
    """
    Queue event is locked by another process.

    Another cluster node is already processing this queue event; this node will skip it
    to avoid duplicate delivery attempts.
    """
    QUEUE_BLOB_NOT_FOUND = "queue.blob-not-found"
    """
    Message blob not found.

    The message body blob referenced by a queue entry could not be found in the blob
    store; the message cannot be delivered.
    """
    QUEUE_RATE_LIMIT_EXCEEDED = "queue.rate-limit-exceeded"
    """
    Rate limit exceeded.

    The outbound rate limit for the destination domain or relay has been reached;
    delivery is deferred until the window resets.
    """
    QUEUE_CONCURRENCY_LIMIT_EXCEEDED = "queue.concurrency-limit-exceeded"
    """
    Concurrency limit exceeded.

    The maximum number of simultaneous outbound delivery connections has been reached;
    new deliveries are deferred.
    """
    QUEUE_QUOTA_EXCEEDED = "queue.quota-exceeded"
    """
    Quota exceeded.

    The outbound queue size limit has been reached; new messages cannot be queued until
    existing ones are delivered or expired.
    """
    QUEUE_BACK_PRESSURE = "queue.back-pressure"
    """
    Queue backpressure detected.

    Queue congested, processing can't keep up with incoming message rate.
    """
    REGISTRY_LOCAL_READ_ERROR = "registry.local-read-error"
    """
    Local registry read error.

    The local configuration registry file could not be read; the server may be running
    with a stale or default configuration.
    """
    REGISTRY_LOCAL_WRITE_ERROR = "registry.local-write-error"
    """
    Local registry write error.

    A configuration change could not be persisted to the local registry file; the change
    may be lost on restart.
    """
    REGISTRY_LOCAL_PARSE_ERROR = "registry.local-parse-error"
    """
    Local registry parse error.

    The local registry file contains invalid syntax or structure and could not be
    parsed; configuration may not load correctly.
    """
    REGISTRY_READ_ERROR = "registry.read-error"
    """
    Registry read error.

    The remote or distributed registry store returned an error on read; configuration
    retrieval may be incomplete.
    """
    REGISTRY_WRITE_ERROR = "registry.write-error"
    """
    Registry write error.

    A configuration change could not be written to the registry store; the change will
    not be persisted.
    """
    REGISTRY_DESERIALIZATION_ERROR = "registry.deserialization-error"
    """
    Registry deserialization error.

    A registry entry could not be deserialized; it may have been written by an
    incompatible version of the server.
    """
    REGISTRY_BUILD_ERROR = "registry.build-error"
    """
    Configuration build error.

    The server configuration could not be assembled from registry entries; the server
    may not start or reload correctly.
    """
    REGISTRY_BUILD_WARNING = "registry.build-warning"
    """
    Configuration build warning.

    A non-fatal issue was encountered while building the configuration; the server will
    continue but some settings may be ignored.
    """
    REGISTRY_NOT_SUPPORTED = "registry.not-supported"
    """
    Operation not supported by local registry.

    The requested registry operation is not available when using the local file-based
    registry backend.
    """
    REGISTRY_VALIDATION_ERROR = "registry.validation-error"
    """
    Object validation error.

    A configuration object failed schema validation; the invalid entry will not be
    applied.
    """
    RESOURCE_NOT_FOUND = "resource.not-found"
    """
    Resource not found.

    A requested static or dynamic resource (e.g. a web asset or lookup file) was not
    found.
    """
    RESOURCE_BAD_PARAMETERS = "resource.bad-parameters"
    """
    Bad resource parameters.

    A resource request contained invalid or missing parameters; the request cannot be
    fulfilled.
    """
    RESOURCE_ERROR = "resource.error"
    """
    Resource error.

    An unexpected error occurred while serving or loading a resource.
    """
    RESOURCE_DOWNLOAD_EXTERNAL = "resource.download-external"
    """
    Downloading external resource.

    An external resource (e.g. a blocklist or lookup file) is being fetched from a
    remote URL.
    """
    RESOURCE_APPLICATION_UPDATED = "resource.application-updated"
    """
    Application resource updated.

    An external web application resource (e.g. a web admin interface) has been updated.
    """
    RESOURCE_APPLICATION_UNPACKED = "resource.application-unpacked"
    """
    Application resource unpacked.

    An external web application resource has been unpacked to a local directory and is
    ready to be served.
    """
    SCHEDULING_BOOKING_CREATED = "scheduling.booking-created"
    """
    Booking created.

    A visitor or host created a booking; it may still wait for email confirmation or
    approval.
    """
    SCHEDULING_BOOKING_CONFIRMED = "scheduling.booking-confirmed"
    """
    Booking confirmed.

    A booking was confirmed and its calendar event and invitation were created.
    """
    SCHEDULING_BOOKING_CHANGED = "scheduling.booking-changed"
    """
    Booking changed.

    A booking was rescheduled, reassigned, declined or cancelled, or the host asked for
    a new time; updated invitations were sent.
    """
    SCHEDULING_BOOKING_EXPIRED = "scheduling.booking-expired"
    """
    Booking released.

    A booking was released because it was not verified, approved or rescheduled in time.
    """
    SCHEDULING_POLL_CREATED = "scheduling.poll-created"
    """
    Poll created.

    An organizer created a group scheduling poll.
    """
    SCHEDULING_POLL_FINALIZED = "scheduling.poll-finalized"
    """
    Poll finalized.

    A poll time was chosen, manually or on consensus, and invitations were sent.
    """
    SCHEDULING_POLL_CHANGED = "scheduling.poll-changed"
    """
    Poll status changed.

    A poll was closed, reopened, cancelled, archived or deleted.
    """
    SCHEDULING_POLL_RESPONSE = "scheduling.poll-response"
    """
    Poll response saved.

    A participant voted, changed a vote or declined.
    """
    SCHEDULING_MESSAGE_FAILED = "scheduling.message-failed"
    """
    Scheduling email failed.

    A booking or poll email (invitation, reminder, follow-up) could not be queued.
    """
    SCHEDULING_REQUEST_REFUSED = "scheduling.request-refused"
    """
    Public page request refused.

    A public page request was refused by a rate limit, a failed proof-of-work or
    verification check, an email rule, a block list or a per-booker limit; the visitor
    saw a generic message.
    """
    SCHEDULING_VIDEO_PROVIDER_ERROR = "scheduling.video-provider-error"
    """
    Video provider error.

    A video provider API call failed; meeting links of new bookings or polls may not
    work. Check the provider URL and secret.
    """
    SCIM_REQUEST = "scim.request"
    """
    SCIM request handled.

    A request to the SCIM endpoint was processed and answered; records the HTTP method,
    path, response status and processing time, which is the first thing to check when an
    identity provider reports a failed synchronization.
    """
    SCIM_FORBIDDEN = "scim.forbidden"
    """
    SCIM operation forbidden.

    A SCIM request was answered with 403 because the service principal lacks the
    permission to get, create, update or delete accounts, tried to deactivate or delete
    itself, hit a tenant or account limit, or the server has no active Enterprise
    license; the detail names the cause, and the fix is usually a role change or a
    license.
    """
    SCIM_CONFLICT = "scim.conflict"
    """
    SCIM resource conflict.

    A SCIM request was answered with 409 or 412 because it conflicts with existing data,
    such as a duplicate userName, externalId or Group displayName, a mailbox name that
    cannot be derived uniquely, a resource other objects still depend on, or a stale
    ETag or concurrent change; the identity provider should reconcile the resource
    instead of retrying the same request.
    """
    SCIM_ERROR = "scim.error"
    """
    SCIM request failed.

    A SCIM request was answered with an error that has no dedicated event, such as
    malformed JSON, an invalid filter, path or value, an unknown resource, an
    unsupported attribute or method, or an oversized payload; records the HTTP status,
    SCIM error type and detail message returned to the client. Internal failures are
    reported by the subsystem that caused them instead.
    """
    SCIM_RESOURCE_CREATED = "scim.resource-created"
    """
    SCIM resource created.

    A User or Group account was created through SCIM provisioning, by a POST or by an
    operation of a Bulk request.
    """
    SCIM_RESOURCE_UPDATED = "scim.resource-updated"
    """
    SCIM resource updated.

    A User or Group account was changed through SCIM, by a PUT, a PATCH or a Bulk
    operation; for a Group this includes changes to the member list. Requests that leave
    the resource unchanged do not produce this event.
    """
    SCIM_RESOURCE_DELETED = "scim.resource-deleted"
    """
    SCIM resource deleted.

    A User or Group account was deleted through SCIM; its data is destroyed by a
    background task, after the retention period if one is configured.
    """
    SCIM_QUERY = "scim.query"
    """
    SCIM query executed.

    A list or search request was evaluated; records the resource type, the filter, how
    many resources matched and the page size. Filters on attributes that cannot use an
    index are evaluated one resource at a time and are rejected when too many resources
    match.
    """
    SCIM_BULK_PROCESSED = "scim.bulk-processed"
    """
    SCIM bulk request processed.

    A Bulk request was processed; records how many operations it contained and how many
    of them succeeded and failed.
    """
    SCIM_BULK_ABORTED = "scim.bulk-aborted"
    """
    SCIM bulk request aborted.

    Processing of a Bulk request stopped because the number of failed operations reached
    the failOnErrors value set by the client; the remaining operations were not
    attempted and must be submitted again.
    """
    SCIM_ROLLBACK_FAILED = "scim.rollback-failed"
    """
    SCIM rollback failed.

    A SCIM change that failed part-way could not be fully undone, for example removing a
    Group that was just created or restoring its previous member list; the Group or its
    memberships may be left in an inconsistent state and should be checked and corrected
    manually.
    """
    SCIM_ATTRIBUTE_IGNORED = "scim.attribute-ignored"
    """
    SCIM attribute ignored.

    A PATCH operation targeted an attribute that Stalwart accepts but does not store,
    such as password, title or phoneNumbers on a User, or description on a Group; the
    operation was skipped without error, so the value will not appear on the account.
    """
    SEARCH_INDEX_MANAGER_STARTED = "search-index.manager-started"
    """
    Search index manager started.

    The search index manager has started and is now processing the full-text indexing
    queue.
    """
    SEARCH_INDEX_PARTITIONS_ACQUIRED = "search-index.partitions-acquired"
    """
    Index partitions acquired from queue.

    A set of index queue partitions with pending documents was dequeued and assigned to
    this node for indexing.
    """
    SEARCH_INDEX_PARTITION_LOCKED = "search-index.partition-locked"
    """
    Index partition is locked by another process.

    Another cluster node is already indexing this partition; this node will skip it to
    avoid duplicate indexing.
    """
    SEARCH_INDEX_PARTITION_RETRY = "search-index.partition-retry"
    """
    Index partition will be retried.

    Indexing a partition failed but is eligible for retry; it has been rescheduled
    according to the retry strategy.
    """
    SEARCH_INDEX_BATCH_INDEXED = "search-index.batch-indexed"
    """
    Search index batch written.

    A batch of documents from one index queue partition was built and written to the
    full-text search index; the total is the number of documents in the batch and the
    elapsed time covers building and writing all of them.
    """
    SEARCH_INDEX_DOCUMENT_IGNORED = "search-index.document-ignored"
    """
    Document ignored by the indexer.

    A queued document had nothing to index, for example because it was deleted before
    the indexer reached it or has no searchable content; it is removed from the queue
    without being indexed.
    """
    SEARCH_INDEX_DOCUMENT_TRUNCATED = "search-index.document-truncated"
    """
    Search document truncated.

    A document reached the per-document limit of the internal full-text index; the
    remaining terms were not indexed, so searches for words that only appear past the
    limit will not find it.
    """
    SEARCH_INDEX_METADATA_NOT_FOUND = "search-index.metadata-not-found"
    """
    Metadata not found for indexed document.

    The stored metadata of a document being removed from the full-text index was not
    found; the document is removed from the index, but any metadata entries that
    depended on it are left untouched.
    """
    SECURITY_AUTHENTICATION_BAN = "security.authentication-ban"
    """
    Banned due to authentication errors.

    IP address was banned due to multiple authentication errors.
    """
    SECURITY_ABUSE_BAN = "security.abuse-ban"
    """
    Banned due to abuse.

    IP address was banned due to abuse, such as RCPT TO attacks.
    """
    SECURITY_SCAN_BAN = "security.scan-ban"
    """
    Banned due to scan.

    IP address was banned due to exploit scanning.
    """
    SECURITY_LOITER_BAN = "security.loiter-ban"
    """
    Banned due to loitering.

    IP address was banned due to multiple loitering events.
    """
    SECURITY_IP_BLOCKED = "security.ip-blocked"
    """
    Blocked IP address.

    Rejected connection from blocked IP address.
    """
    SECURITY_IP_BLOCK_EXPIRED = "security.ip-block-expired"
    """
    IP block expired.

    A temporary IP block has passed its expiry time and has been removed; the IP may now
    connect again.
    """
    SECURITY_IP_ALLOW_EXPIRED = "security.ip-allow-expired"
    """
    IP allow expired.

    A temporary IP allowlist entry has passed its expiry time and has been removed; the
    IP is subject to normal access rules again.
    """
    SECURITY_IP_UNAUTHORIZED = "security.ip-unauthorized"
    """
    Unauthorized IP address.

    IP address is not authorized to authenticate using this credential.
    """
    SECURITY_UNAUTHORIZED = "security.unauthorized"
    """
    Unauthorized access.

    Account does not have permission to access resource.
    """
    SERVER_STARTUP = "server.startup"
    """
    Starting Stalwart Server.

    The server has finished initializing all subsystems and is now accepting
    connections.
    """
    SERVER_SHUTDOWN = "server.shutdown"
    """
    Shutting down Stalwart Server.

    A graceful shutdown has been initiated; active connections will be drained before
    the process exits.
    """
    SERVER_STARTUP_ERROR = "server.startup-error"
    """
    Server startup error.

    A fatal error occurred during server initialization; the server was unable to start.
    """
    SERVER_THREAD_ERROR = "server.thread-error"
    """
    Server thread error.

    A background worker thread panicked or encountered an unrecoverable error.
    """
    SERVER_LICENSING = "server.licensing"
    """
    Server licensing event.

    A license-related event occurred, such as license validation, expiry warning, or
    activation.
    """
    SERVER_RECOVERY_MODE = "server.recovery-mode"
    """
    Server started in recovery mode.

    The server has started in recovery mode to allow for maintenance or troubleshooting.
    """
    SERVER_BOOTSTRAP_MODE = "server.bootstrap-mode"
    """
    Server started in bootstrap mode.

    The server has started in bootstrap mode to allow for initial configuration load.
    """
    SIEVE_ACTION_ACCEPT = "sieve.action-accept"
    """
    Sieve action: Accept.

    The Sieve script requested to accept the message.
    """
    SIEVE_ACTION_ACCEPT_REPLACE = "sieve.action-accept-replace"
    """
    Sieve action: Accept and replace.

    The Sieve script requested to accept the message and replace its contents.
    """
    SIEVE_ACTION_DISCARD = "sieve.action-discard"
    """
    Sieve action: Discard.

    The Sieve script requested to discard the message.
    """
    SIEVE_ACTION_REJECT = "sieve.action-reject"
    """
    Sieve action: Reject.

    The Sieve script requested to reject the message.
    """
    SIEVE_SEND_MESSAGE = "sieve.send-message"
    """
    Sieve sending message.

    A Sieve script triggered a redirect, vacation reply, or other outbound message
    action.
    """
    SIEVE_MESSAGE_TOO_LARGE = "sieve.message-too-large"
    """
    Sieve message too large.

    The Sieve script attempted to send a message that exceeds the configured size limit;
    the action is aborted.
    """
    SIEVE_SCRIPT_NOT_FOUND = "sieve.script-not-found"
    """
    Sieve script not found.

    A Sieve script referenced by name in a configuration rule or include action was not
    found.
    """
    SIEVE_LIST_NOT_FOUND = "sieve.list-not-found"
    """
    Sieve list not found.

    A Sieve script referenced a lookup list (e.g. for address matching) that does not
    exist.
    """
    SIEVE_RUNTIME_ERROR = "sieve.runtime-error"
    """
    Sieve runtime error.

    A Sieve script encountered a recoverable runtime error during execution; the failing
    action may be skipped.
    """
    SIEVE_UNEXPECTED_ERROR = "sieve.unexpected-error"
    """
    Unexpected Sieve error.

    An unexpected internal error occurred while executing a Sieve script; message
    processing may be incomplete.
    """
    SIEVE_NOT_SUPPORTED = "sieve.not-supported"
    """
    Sieve action not supported.

    A Sieve script attempted to use an action or extension that is not supported or not
    enabled on this server.
    """
    SIEVE_QUOTA_EXCEEDED = "sieve.quota-exceeded"
    """
    Sieve quota exceeded.

    The Sieve script exceeded the configured resource quota (e.g. redirect count or
    message size); further actions are blocked.
    """
    SMTP_CONNECTION_START = "smtp.connection-start"
    """
    SMTP connection started.

    A new SMTP connection was started.
    """
    SMTP_CONNECTION_END = "smtp.connection-end"
    """
    SMTP connection ended.

    The SMTP connection was ended.
    """
    SMTP_ERROR = "smtp.error"
    """
    SMTP error occurred.

    An error occurred during an SMTP command.
    """
    SMTP_ID_NOT_FOUND = "smtp.id-not-found"
    """
    Strategy not found.

    The strategy ID was not found in the configuration.
    """
    SMTP_CONCURRENCY_LIMIT_EXCEEDED = "smtp.concurrency-limit-exceeded"
    """
    Concurrency limit exceeded.

    The concurrency limit was exceeded.
    """
    SMTP_TRANSFER_LIMIT_EXCEEDED = "smtp.transfer-limit-exceeded"
    """
    Transfer limit exceeded.

    The remote host transferred more data than allowed.
    """
    SMTP_RATE_LIMIT_EXCEEDED = "smtp.rate-limit-exceeded"
    """
    Rate limit exceeded.

    The rate limit was exceeded.
    """
    SMTP_TIME_LIMIT_EXCEEDED = "smtp.time-limit-exceeded"
    """
    Time limit exceeded.

    The remote host kept the SMTP session open too long.
    """
    SMTP_MESSAGE_PARSE_FAILED = "smtp.message-parse-failed"
    """
    Message parsing failed.

    Failed to parse the message.
    """
    SMTP_MESSAGE_TOO_LARGE = "smtp.message-too-large"
    """
    Message too large.

    The message was rejected because it was too large.
    """
    SMTP_LOOP_DETECTED = "smtp.loop-detected"
    """
    Mail loop detected.

    A mail loop was detected, the message contains too many Received headers.
    """
    SMTP_MULTIPLE_FROM_DOMAINS = "smtp.multiple-from-domains"
    """
    Multiple From domains.

    The message was rejected because its From header lists mailboxes from more than one
    domain, which would bypass DMARC.
    """
    SMTP_DKIM_PASS = "smtp.dkim-pass"
    """
    DKIM verification passed.

    Successful DKIM verification.
    """
    SMTP_DKIM_FAIL = "smtp.dkim-fail"
    """
    DKIM verification failed.

    Failed to verify DKIM signature.
    """
    SMTP_DKIM2_PASS = "smtp.dkim2-pass"
    """
    DKIM2 verification passed.

    The DKIM2 signature chain on the incoming message verified successfully.
    """
    SMTP_DKIM2_FAIL = "smtp.dkim2-fail"
    """
    DKIM2 verification failed.

    The DKIM2 signature chain on the incoming message failed to verify.
    """
    SMTP_DKIM2_DSN_REJECTED = "smtp.dkim2-dsn-rejected"
    """
    DKIM2 DSN rejected.

    An inbound delivery status notification was rejected because its DKIM2 verification
    failed: permanently for a forged or unauthenticated bounce, or temporarily when a
    DNS error prevented verification; the details hold the reason.
    """
    SMTP_ARC_PASS = "smtp.arc-pass"
    """
    ARC verification passed.

    Successful ARC verification.
    """
    SMTP_ARC_FAIL = "smtp.arc-fail"
    """
    ARC verification failed.

    Failed to verify ARC signature.
    """
    SMTP_SPF_EHLO_PASS = "smtp.spf-ehlo-pass"
    """
    SPF EHLO check passed.

    EHLO identity passed SPF check.
    """
    SMTP_SPF_EHLO_FAIL = "smtp.spf-ehlo-fail"
    """
    SPF EHLO check failed.

    EHLO identity failed SPF check.
    """
    SMTP_SPF_FROM_PASS = "smtp.spf-from-pass"
    """
    SPF From check passed.

    MAIL FROM identity passed SPF check.
    """
    SMTP_SPF_FROM_FAIL = "smtp.spf-from-fail"
    """
    SPF From check failed.

    MAIL FROM identity failed SPF check.
    """
    SMTP_DMARC_PASS = "smtp.dmarc-pass"
    """
    DMARC check passed.

    Successful DMARC verification.
    """
    SMTP_DMARC_FAIL = "smtp.dmarc-fail"
    """
    DMARC check failed.

    Failed to verify DMARC policy.
    """
    SMTP_IPREV_PASS = "smtp.iprev-pass"
    """
    IPREV check passed.

    Reverse IP check passed.
    """
    SMTP_IPREV_FAIL = "smtp.iprev-fail"
    """
    IPREV check failed.

    Reverse IP check failed.
    """
    SMTP_TOO_MANY_MESSAGES = "smtp.too-many-messages"
    """
    Too many messages.

    The remote server exceeded the number of messages allowed per session.
    """
    SMTP_EHLO = "smtp.ehlo"
    """
    SMTP EHLO command.

    The remote server sent an EHLO command.
    """
    SMTP_INVALID_EHLO = "smtp.invalid-ehlo"
    """
    Invalid EHLO command.

    The remote server sent an invalid EHLO command.
    """
    SMTP_DID_NOT_SAY_EHLO = "smtp.did-not-say-ehlo"
    """
    Client did not say EHLO.

    The remote server did not send EHLO command.
    """
    SMTP_EHLO_EXPECTED = "smtp.ehlo-expected"
    """
    EHLO command expected.

    The remote server sent a LHLO command while EHLO was expected.
    """
    SMTP_LHLO_EXPECTED = "smtp.lhlo-expected"
    """
    LHLO command expected.

    The remote server sent an EHLO command while LHLO was expected.
    """
    SMTP_MAIL_FROM_UNAUTHENTICATED = "smtp.mail-from-unauthenticated"
    """
    MAIL FROM without authentication.

    The remote client did not authenticate before sending MAIL FROM.
    """
    SMTP_MAIL_FROM_UNAUTHORIZED = "smtp.mail-from-unauthorized"
    """
    MAIL FROM unauthorized.

    The remote client is not authorized to send mail from the given address.
    """
    SMTP_MAIL_FROM_NOT_ALLOWED = "smtp.mail-from-not-allowed"
    """
    MAIL FROM not allowed.

    The remote client is not allowed to send mail from this address.
    """
    SMTP_MAIL_FROM_REWRITTEN = "smtp.mail-from-rewritten"
    """
    MAIL FROM address rewritten.

    The envelope sender address was rewritten.
    """
    SMTP_MAIL_FROM_MISSING = "smtp.mail-from-missing"
    """
    MAIL FROM address missing.

    The remote client issued an RCPT TO command before MAIL FROM.
    """
    SMTP_MAIL_FROM = "smtp.mail-from"
    """
    SMTP MAIL FROM command.

    The remote client sent a MAIL FROM command.
    """
    SMTP_MULTIPLE_MAIL_FROM = "smtp.multiple-mail-from"
    """
    Multiple MAIL FROM commands.

    The remote client already sent a MAIL FROM command.
    """
    SMTP_MAILBOX_DOES_NOT_EXIST = "smtp.mailbox-does-not-exist"
    """
    Mailbox does not exist.

    The mailbox does not exist on the server.
    """
    SMTP_RELAY_NOT_ALLOWED = "smtp.relay-not-allowed"
    """
    Relay not allowed.

    The server does not allow relaying.
    """
    SMTP_RCPT_TO = "smtp.rcpt-to"
    """
    SMTP RCPT TO command.

    The remote client sent an RCPT TO command.
    """
    SMTP_RCPT_TO_DUPLICATE = "smtp.rcpt-to-duplicate"
    """
    Duplicate RCPT TO.

    The remote client already sent an RCPT TO command for this recipient.
    """
    SMTP_RCPT_TO_REWRITTEN = "smtp.rcpt-to-rewritten"
    """
    RCPT TO address rewritten.

    The envelope recipient address was rewritten.
    """
    SMTP_RCPT_TO_MISSING = "smtp.rcpt-to-missing"
    """
    RCPT TO address missing.

    The remote client issued a DATA command before RCPT TO.
    """
    SMTP_RCPT_TO_GREYLISTED = "smtp.rcpt-to-greylisted"
    """
    RCPT TO greylisted.

    The recipient was greylisted.
    """
    SMTP_TOO_MANY_RECIPIENTS = "smtp.too-many-recipients"
    """
    Too many recipients.

    The remote client exceeded the number of recipients allowed.
    """
    SMTP_TOO_MANY_INVALID_RCPT = "smtp.too-many-invalid-rcpt"
    """
    Too many invalid recipients.

    The remote client exceeded the number of invalid RCPT TO commands allowed.
    """
    SMTP_RAW_INPUT = "smtp.raw-input"
    """
    Raw SMTP input received.

    Raw bytes received from the remote SMTP client; logged at trace level for low-level
    SMTP session debugging.
    """
    SMTP_RAW_OUTPUT = "smtp.raw-output"
    """
    Raw SMTP output sent.

    Raw bytes sent to the remote SMTP client; logged at trace level for low-level SMTP
    session debugging.
    """
    SMTP_MISSING_LOCAL_HOSTNAME = "smtp.missing-local-hostname"
    """
    Missing local hostname.

    The local hostname is missing in the configuration.
    """
    SMTP_VRFY = "smtp.vrfy"
    """
    SMTP VRFY command.

    The remote client sent a VRFY command.
    """
    SMTP_VRFY_NOT_FOUND = "smtp.vrfy-not-found"
    """
    VRFY address not found.

    The remote client sent a VRFY command for an address that was not found.
    """
    SMTP_VRFY_DISABLED = "smtp.vrfy-disabled"
    """
    VRFY command disabled.

    The VRFY command is disabled.
    """
    SMTP_EXPN = "smtp.expn"
    """
    SMTP EXPN command.

    The remote client sent an EXPN command.
    """
    SMTP_EXPN_NOT_FOUND = "smtp.expn-not-found"
    """
    EXPN address not found.

    The remote client sent an EXPN command for an address that was not found.
    """
    SMTP_EXPN_DISABLED = "smtp.expn-disabled"
    """
    EXPN command disabled.

    The EXPN command is disabled.
    """
    SMTP_REQUIRE_TLS_DISABLED = "smtp.require-tls-disabled"
    """
    REQUIRETLS extension disabled.

    The REQUIRETLS extension is disabled.
    """
    SMTP_DELIVER_BY_DISABLED = "smtp.deliver-by-disabled"
    """
    DELIVERBY extension disabled.

    The DELIVERBY extension is disabled.
    """
    SMTP_DELIVER_BY_INVALID = "smtp.deliver-by-invalid"
    """
    Invalid DELIVERBY parameter.

    The DELIVERBY parameter is invalid.
    """
    SMTP_FUTURE_RELEASE_DISABLED = "smtp.future-release-disabled"
    """
    FUTURE RELEASE extension disabled.

    The FUTURE RELEASE extension is disabled.
    """
    SMTP_FUTURE_RELEASE_INVALID = "smtp.future-release-invalid"
    """
    Invalid FUTURE RELEASE parameter.

    The FUTURE RELEASE parameter is invalid.
    """
    SMTP_MT_PRIORITY_DISABLED = "smtp.mt-priority-disabled"
    """
    MT-PRIORITY extension disabled.

    The MT-PRIORITY extension is disabled.
    """
    SMTP_MT_PRIORITY_INVALID = "smtp.mt-priority-invalid"
    """
    Invalid MT-PRIORITY parameter.

    The MT-PRIORITY parameter is invalid.
    """
    SMTP_DSN_DISABLED = "smtp.dsn-disabled"
    """
    DSN extension disabled.

    The DSN extension is disabled.
    """
    SMTP_AUTH_NOT_ALLOWED = "smtp.auth-not-allowed"
    """
    Authentication not allowed.

    Authentication is not allowed on this listener.
    """
    SMTP_AUTH_MECHANISM_NOT_SUPPORTED = "smtp.auth-mechanism-not-supported"
    """
    Auth mechanism not supported.

    The requested authentication mechanism is not supported.
    """
    SMTP_AUTH_EXCHANGE_TOO_LONG = "smtp.auth-exchange-too-long"
    """
    Auth exchange too long.

    The authentication exchange was too long.
    """
    SMTP_ALREADY_AUTHENTICATED = "smtp.already-authenticated"
    """
    Already authenticated.

    The client is already authenticated.
    """
    SMTP_NOOP = "smtp.noop"
    """
    SMTP NOOP command.

    The remote client sent a NOOP command.
    """
    SMTP_START_TLS = "smtp.start-tls"
    """
    SMTP STARTTLS command.

    The remote client requested a TLS connection.
    """
    SMTP_START_TLS_UNAVAILABLE = "smtp.start-tls-unavailable"
    """
    STARTTLS unavailable.

    The remote client requested a TLS connection but it is not available.
    """
    SMTP_START_TLS_ALREADY = "smtp.start-tls-already"
    """
    TLS already active.

    TLS is already active.
    """
    SMTP_RSET = "smtp.rset"
    """
    SMTP RSET command.

    The remote client sent a RSET command.
    """
    SMTP_QUIT = "smtp.quit"
    """
    SMTP QUIT command.

    The remote client sent a QUIT command.
    """
    SMTP_HELP = "smtp.help"
    """
    SMTP HELP command.

    The remote client sent a HELP command.
    """
    SMTP_COMMAND_NOT_IMPLEMENTED = "smtp.command-not-implemented"
    """
    Command not implemented.

    The server does not implement the requested command.
    """
    SMTP_INVALID_COMMAND = "smtp.invalid-command"
    """
    Invalid command.

    The remote client sent an invalid command.
    """
    SMTP_INVALID_SENDER_ADDRESS = "smtp.invalid-sender-address"
    """
    Invalid sender address.

    The specified sender address is invalid.
    """
    SMTP_INVALID_RECIPIENT_ADDRESS = "smtp.invalid-recipient-address"
    """
    Invalid recipient address.

    The specified recipient address is invalid.
    """
    SMTP_INVALID_PARAMETER = "smtp.invalid-parameter"
    """
    Invalid parameter.

    The command contained an invalid parameter.
    """
    SMTP_UNSUPPORTED_PARAMETER = "smtp.unsupported-parameter"
    """
    Unsupported parameter.

    The command contained an unsupported parameter.
    """
    SMTP_SYNTAX_ERROR = "smtp.syntax-error"
    """
    Syntax error.

    The command contained a syntax error.
    """
    SMTP_REQUEST_TOO_LARGE = "smtp.request-too-large"
    """
    Request too large.

    The request was too large.
    """
    SPAM_PYZOR = "spam.pyzor"
    """
    Pyzor success.

    A Pyzor collaborative spam hash check completed successfully; the result is used as
    a spam scoring signal.
    """
    SPAM_PYZOR_ERROR = "spam.pyzor-error"
    """
    Pyzor error.

    The Pyzor network query failed; this spam signal will be unavailable for this
    message.
    """
    SPAM_DNSBL = "spam.dnsbl"
    """
    DNSBL query.

    A DNS blocklist lookup completed; the result is used as a spam scoring signal for
    the message.
    """
    SPAM_DNSBL_ERROR = "spam.dnsbl-error"
    """
    Error querying DNSBL.

    A DNS blocklist lookup failed due to a DNS error; this blocklist signal will be
    unavailable for this message.
    """
    SPAM_TRAIN_STARTED = "spam.train-started"
    """
    Spam classifier training started.

    The FTRL-Proximal logistic regression spam classifier has begun a training run on
    accumulated samples.
    """
    SPAM_TRAIN_COMPLETED = "spam.train-completed"
    """
    Spam classifier training completed.

    The FTRL-Proximal logistic regression spam classifier training run finished, was
    stopped, or had no samples to train on; when the run trained on new samples, the
    updated model is now active.
    """
    SPAM_TRAIN_SAMPLE_ADDED = "spam.train-sample-added"
    """
    New training sample added.

    A message classified as spam or ham, either by a user or automatically, was added to
    the training corpus for the next classifier training run.
    """
    SPAM_TRAIN_SAMPLE_NOT_FOUND = "spam.train-sample-not-found"
    """
    Training sample not found.

    A training sample referenced during a training run could not be found in the store;
    it will be skipped.
    """
    SPAM_CLASSIFY = "spam.classify"
    """
    Classifying message for spam.

    The spam classifier is scoring the message using the trained model and configured
    rules.
    """
    SPAM_MODEL_LOADED = "spam.model-loaded"
    """
    Spam classifier model loaded.

    The trained spam classifier model was loaded from storage and is ready to classify
    incoming messages.
    """
    SPAM_MODEL_NOT_READY = "spam.model-not-ready"
    """
    Spam classifier model not ready.

    The spam classifier has not yet been trained with enough samples to produce reliable
    results; classification is skipped.
    """
    SPAM_MODEL_NOT_FOUND = "spam.model-not-found"
    """
    Spam classifier model not found.

    No trained spam classifier model exists yet; the classifier will be unavailable
    until sufficient training samples are provided.
    """
    SPAM_RULES_UPDATED = "spam.rules-updated"
    """
    Spam filter rules updated.

    The spam filter ruleset was reloaded after a configuration or remote update.
    """
    SPF_PASS = "spf.pass"
    """
    SPF check passed.

    The sending server's IP is explicitly authorized to send mail for the domain in the
    SPF record.
    """
    SPF_FAIL = "spf.fail"
    """
    SPF check failed.

    The sending server's IP is explicitly not authorized; the message should be rejected
    or marked per DMARC policy.
    """
    SPF_SOFT_FAIL = "spf.soft-fail"
    """
    SPF soft fail.

    The sending server's IP is not authorized but the domain owner prefers the message
    be accepted with a warning rather than rejected.
    """
    SPF_NEUTRAL = "spf.neutral"
    """
    SPF neutral result.

    The domain's SPF record makes no assertion about the sending IP; the result is
    treated as if no record exists.
    """
    SPF_TEMP_ERROR = "spf.temp-error"
    """
    SPF temporary error.

    A transient DNS error prevented the SPF check from completing; the result is treated
    as neutral for this message.
    """
    SPF_PERM_ERROR = "spf.perm-error"
    """
    SPF permanent error.

    The SPF record is syntactically invalid or caused a lookup limit to be exceeded; the
    check result is indeterminate.
    """
    SPF_NONE = "spf.none"
    """
    No SPF record.

    No SPF record was published for the sending domain; the check result is none and no
    authorization decision can be made.
    """
    STORE_ASSERT_VALUE_FAILED = "store.assert-value-failed"
    """
    Another process modified the record.

    An optimistic locking conflict was detected; another process updated the same record
    concurrently and the operation must be retried.
    """
    STORE_FOUNDATIONDB_ERROR = "store.foundationdb-error"
    """
    FoundationDB error.

    An error was returned by the FoundationDB backend; check FoundationDB cluster health
    and connectivity.
    """
    STORE_FOUNDATIONDB_CLUSTER_OPENED = "store.foundationdb-cluster-opened"
    """
    FoundationDB cluster opened.

    A FoundationDB store opened its cluster; check the cluster file path and the cluster
    description and ID to confirm it is the intended cluster.
    """
    STORE_MYSQL_ERROR = "store.mysql-error"
    """
    MySQL error.

    An error was returned by the MySQL backend; check database connectivity,
    credentials, and query logs.
    """
    STORE_POSTGRESQL_ERROR = "store.postgresql-error"
    """
    PostgreSQL error.

    An error was returned by the PostgreSQL backend; check database connectivity,
    credentials, and query logs.
    """
    STORE_ROCKSDB_ERROR = "store.rocksdb-error"
    """
    RocksDB error.

    An error was returned by the RocksDB embedded store; this may indicate disk issues
    or a corrupted database file.
    """
    STORE_SQLITE_ERROR = "store.sqlite-error"
    """
    SQLite error.

    An error was returned by the SQLite backend; this may indicate a locked, corrupted,
    or missing database file.
    """
    STORE_LDAP_ERROR = "store.ldap-error"
    """
    LDAP error.

    An error was returned by the LDAP directory server; check connectivity, bind
    credentials, and server logs.
    """
    STORE_ELASTICSEARCH_ERROR = "store.elasticsearch-error"
    """
    ElasticSearch error.

    An error was returned by the Elasticsearch backend; check cluster health, index
    availability, and connectivity.
    """
    STORE_MEILISEARCH_ERROR = "store.meilisearch-error"
    """
    Meilisearch error.

    An error was returned by the Meilisearch backend; check service availability and
    index configuration.
    """
    STORE_REDIS_ERROR = "store.redis-error"
    """
    Redis error.

    An error was returned by the Redis backend; check connectivity and Redis server
    health.
    """
    STORE_KEEP_ERROR = "store.keep-error"
    """
    Stalwart Keep error.

    An error was returned by the Stalwart Keep backend; check connectivity and the
    health of the Stalwart Keep servers.
    """
    STORE_S3_ERROR = "store.s3-error"
    """
    S3 error.

    An error was returned by the S3-compatible blob store; check bucket permissions,
    credentials, and endpoint configuration.
    """
    STORE_AZURE_ERROR = "store.azure-error"
    """
    Azure error.

    An error was returned by the Azure Blob Storage backend; check container permissions
    and the configured credentials.
    """
    STORE_FILESYSTEM_ERROR = "store.filesystem-error"
    """
    Filesystem error.

    A filesystem operation failed; check disk space, file permissions, and the
    configured storage path.
    """
    STORE_POOL_ERROR = "store.pool-error"
    """
    Connection pool error.

    A database connection pool error occurred; the pool may be exhausted or the backend
    may be unreachable.
    """
    STORE_DATA_CORRUPTION = "store.data-corruption"
    """
    Data corruption detected.

    A stored value failed integrity checks; the record may be unreadable and manual
    recovery may be required.
    """
    STORE_DECOMPRESS_ERROR = "store.decompress-error"
    """
    Decompression error.

    A stored blob or record could not be decompressed; the data may be corrupt.
    """
    STORE_DECRYPT_ERROR = "store.decrypt-error"
    """
    Decryption error.

    A stored blob could not be decrypted; its encryption key may be missing or changed,
    or the data may be corrupt.
    """
    STORE_DESERIALIZE_ERROR = "store.deserialize-error"
    """
    Deserialization error.

    A stored record could not be deserialized; it may have been written by an
    incompatible version of the server.
    """
    STORE_NOT_FOUND = "store.not-found"
    """
    Record not found in database.

    A lookup for a specific record returned no result; the caller will handle this as an
    expected miss.
    """
    STORE_NOT_CONFIGURED = "store.not-configured"
    """
    Store not configured.

    An operation was attempted on a store backend that has not been configured; check
    the server configuration.
    """
    STORE_NOT_SUPPORTED = "store.not-supported"
    """
    Operation not supported by store.

    The requested operation is not supported by the currently configured store backend.
    """
    STORE_UNEXPECTED_ERROR = "store.unexpected-error"
    """
    Unexpected store error.

    An unclassified internal error occurred in the store layer; consult the server logs
    for details.
    """
    STORE_CRYPTO_ERROR = "store.crypto-error"
    """
    Store crypto error.

    An encryption or decryption operation on stored data failed; check key configuration
    and data integrity.
    """
    STORE_HTTP_STORE_ERROR = "store.http-store-error"
    """
    Error updating HTTP store.

    A download of an HTTP lookup list (e.g. a blocklist or allowlist) failed; the list
    will not be updated until the next retry.
    """
    STORE_BLOB_MISSING_MARKER = "store.blob-missing-marker"
    """
    Blob missing marker.

    A blob in storage is missing its expected format marker; the blob may be corrupt or
    from an incompatible version.
    """
    STORE_DATA_WRITE = "store.data-write"
    """
    Write batch operation.

    A batched write transaction was committed to the data store; logged at trace level
    for storage debugging.
    """
    STORE_DATA_ITERATE = "store.data-iterate"
    """
    Data store iteration operation.

    A range scan or iteration over the data store was performed; logged at trace level
    for storage debugging.
    """
    STORE_BLOB_READ = "store.blob-read"
    """
    Blob read operation.

    A blob was read from the blob store; logged at trace level for storage debugging.
    """
    STORE_BLOB_WRITE = "store.blob-write"
    """
    Blob write operation.

    A blob was written to the blob store; logged at trace level for storage debugging.
    """
    STORE_BLOB_DELETE = "store.blob-delete"
    """
    Blob delete operation.

    A blob was deleted from the blob store; logged at trace level for storage debugging.
    """
    STORE_SQL_QUERY = "store.sql-query"
    """
    SQL query executed.

    A SQL query was executed against the configured relational database backend; logged
    at trace level for query debugging.
    """
    STORE_LDAP_QUERY = "store.ldap-query"
    """
    LDAP query executed.

    An LDAP query was executed against the configured directory server; logged at trace
    level for query debugging.
    """
    STORE_LDAP_WARNING = "store.ldap-warning"
    """
    LDAP authentication warning.

    An LDAP directory operation returned a warning response; authentication may have
    partially succeeded.
    """
    STORE_HTTP_STORE_FETCH = "store.http-store-fetch"
    """
    HTTP store updated.

    An HTTP lookup list was successfully downloaded and the in-memory store has been
    updated with its contents.
    """
    STORE_AUTO_EXPUNGE = "store.auto-expunge"
    """
    Auto-expunge executed.

    Scheduled cleanup ran and deleted expired messages from Trash and Junk folders per
    the configured retention policy.
    """
    STORE_BLOB_STORE_PURGED = "store.blob-store-purged"
    """
    Blob store purge completed.

    The scheduled blob store purge finished, removing orphaned or expired blobs to
    reclaim storage space.
    """
    STORE_BLOB_STORE_RECODED = "store.blob-store-recoded"
    """
    Blob store shard recoded.

    A blob recode task finished one shard, rewriting blobs with the requested
    compression and encryption.
    """
    STORE_DATA_STORE_PURGED = "store.data-store-purged"
    """
    Data store purge completed.

    The scheduled data store purge finished, removing expired records and compacting the
    database.
    """
    STORE_DATA_STORE_BACKED_UP = "store.data-store-backed-up"
    """
    Data store backup completed.

    A data store backup finished and, when verification is enabled, passed its integrity
    check. The server never deletes old backups, so check the destination has enough
    free space for the next one.
    """
    STORE_BLOB_MIRROR_DOWN = "store.blob-mirror-down"
    """
    Mirrored blob store side down.

    One side of the mirrored blob store reached the failure threshold and is skipped for
    the configured down duration; writes go to the other side and are recorded for
    repair. Check the health of the store named in the event.
    """
    STORE_BLOB_MIRROR_UP = "store.blob-mirror-up"
    """
    Mirrored blob store side recovered.

    A side of the mirrored blob store that was down answered successfully again; blobs
    it missed are copied to it by the next repair run.
    """
    STORE_BLOB_MIRROR_TIMEOUT = "store.blob-mirror-timeout"
    """
    Mirrored blob store side timed out.

    A read, write or delete on one side of the mirrored blob store did not complete
    within the configured timeout; the operation was served by or recorded for the other
    side.
    """
    STORE_BLOB_MIRROR_REPAIR = "store.blob-mirror-repair"
    """
    Mirrored blob store repaired.

    A repair batch copied blobs to, or removed blobs from, the side of the mirrored blob
    store that missed them.
    """
    STORE_BLOB_MIRROR_LOST = "store.blob-mirror-lost"
    """
    Blob missing from both mirror sides.

    A blob still referenced by the data store was found on neither side of the mirrored
    blob store during repair; restore it from a backup.
    """
    TASK_MANAGER_TASK_ACQUIRED = "task-manager.task-acquired"
    """
    Task acquired from queue.

    A background task was dequeued and assigned to this node for execution.
    """
    TASK_MANAGER_TASK_QUEUED = "task-manager.task-queued"
    """
    Task queued for processing.

    A new background task has been placed into the task queue and is waiting for a
    worker to pick it up.
    """
    TASK_MANAGER_TASK_SCHEDULED = "task-manager.task-scheduled"
    """
    Task scheduled for future execution.

    A background task has been scheduled to run at a future time, such as a deferred
    report or maintenance job.
    """
    TASK_MANAGER_TASK_LOCKED = "task-manager.task-locked"
    """
    Task is locked by another process.

    Another cluster node has already acquired this task; this node will skip it to avoid
    duplicate execution.
    """
    TASK_MANAGER_TASK_IGNORED = "task-manager.task-ignored"
    """
    Task ignored.

    A background task was skipped or removed without running, for example because it was
    rescheduled, deleted, or its target no longer exists.
    """
    TASK_MANAGER_TASK_FAILED = "task-manager.task-failed"
    """
    Task failed permanently.

    A background task failed with an error that cannot be resolved by retrying; it is
    kept as failed until an operator retries or deletes it.
    """
    TASK_MANAGER_TASK_RETRY = "task-manager.task-retry"
    """
    Task will be retried.

    A background task failed with a transient error and has been rescheduled according
    to the retry strategy.
    """
    TASK_MANAGER_TASK_STALLED = "task-manager.task-stalled"
    """
    Task stalled.

    A background task has failed with transient errors more times than the configured
    alert threshold; it keeps retrying with the configured retry strategy until it
    succeeds.
    """
    TASK_MANAGER_TASK_EXPIRED = "task-manager.task-expired"
    """
    Task expired.

    A background task kept failing until the information it carries was no longer
    useful, so it was removed without completing.
    """
    TASK_MANAGER_BLOB_NOT_FOUND = "task-manager.blob-not-found"
    """
    Blob not found for task.

    A blob required for task execution was not found in the blob store; the task cannot
    proceed.
    """
    TASK_MANAGER_METADATA_NOT_FOUND = "task-manager.metadata-not-found"
    """
    Metadata not found for task.

    Metadata required for task execution was not found in the store; the task cannot
    proceed.
    """
    TASK_MANAGER_SCHEDULER_STARTED = "task-manager.scheduler-started"
    """
    Task scheduler started.

    The task scheduler subsystem has started and is now triggering scheduled background
    tasks.
    """
    TASK_MANAGER_MANAGER_STARTED = "task-manager.manager-started"
    """
    Task manager started.

    The task manager subsystem has started and is now processing background task queues.
    """
    TELEMETRY_ALERT_EVENT = "telemetry.alert-event"
    """
    Alert event triggered.

    A configured metric alert threshold was crossed; an alert notification will be sent
    to the configured recipients.
    """
    TELEMETRY_ALERT_MESSAGE = "telemetry.alert-message"
    """
    Alert message sent.

    An alert notification was sent to the configured channel for a triggered metric
    alert.
    """
    TELEMETRY_ALERT_ERROR = "telemetry.alert-error"
    """
    Alert notification failed.

    An alert notification could not be delivered to its channel (messaging gateway,
    webhook, ntfy, Gotify or PagerDuty) or was held back by the gateway rate limit;
    check the channel settings and credentials. The details hold the reason.
    """
    TELEMETRY_LOG_ERROR = "telemetry.log-error"
    """
    Log collector error.

    The log collector encountered an error writing to the configured log target; log
    entries may be lost.
    """
    TELEMETRY_WEBHOOK_ERROR = "telemetry.webhook-error"
    """
    Webhook collector error.

    An event could not be delivered to the configured webhook endpoint; the event may be
    dropped or retried.
    """
    TELEMETRY_OTEL_EXPORTER_ERROR = "telemetry.otel-exporter-error"
    """
    OpenTelemetry exporter error.

    An error occurred while exporting traces or spans to the configured OpenTelemetry
    collector endpoint.
    """
    TELEMETRY_OTEL_METRICS_EXPORTER_ERROR = "telemetry.otel-metrics-exporter-error"
    """
    OpenTelemetry metrics exporter error.

    An error occurred while exporting metrics to the configured OpenTelemetry metrics
    endpoint.
    """
    TELEMETRY_PROMETHEUS_EXPORTER_ERROR = "telemetry.prometheus-exporter-error"
    """
    Prometheus exporter error.

    An error occurred while serving or pushing metrics to the Prometheus scrape
    endpoint.
    """
    TELEMETRY_JOURNAL_ERROR = "telemetry.journal-error"
    """
    Journal collector error.

    An error occurred while writing events to the system journal (e.g. journald); log
    entries may be lost.
    """
    TELEMETRY_EVENTS_DROPPED = "telemetry.events-dropped"
    """
    Telemetry events dropped.

    Events were discarded because producers or tracers could not keep up with the event
    rate; logs and traces for this period are incomplete. The total key holds the number
    of events dropped since the last report.
    """
    TELEMETRY_METRICS_COLLECTED = "telemetry.metrics-collected"
    """
    Metrics collected.

    A metrics collection cycle completed; counters and histograms have been sampled and
    are ready for export.
    """
    TELEMETRY_METRICS_STORED = "telemetry.metrics-stored"
    """
    Metric store.

    Collected metrics were persisted to the internal metrics store for historical
    querying.
    """
    TELEMETRY_METRICS_PUSHED = "telemetry.metrics-pushed"
    """
    Metrics pushed.

    A batch of metrics was successfully pushed to all configured telemetry exporters.
    """
    TLS_HANDSHAKE = "tls.handshake"
    """
    TLS handshake.

    A TLS handshake with a client or server completed successfully; the connection is
    now encrypted.
    """
    TLS_HANDSHAKE_ERROR = "tls.handshake-error"
    """
    TLS handshake error.

    A TLS handshake failed; the client may not support the configured TLS version or
    cipher, or presented an invalid certificate.
    """
    TLS_NOT_CONFIGURED = "tls.not-configured"
    """
    TLS not configured.

    A TLS connection was requested but no certificate is configured for this listener;
    the connection cannot be established.
    """
    TLS_CERTIFICATE_NOT_FOUND = "tls.certificate-not-found"
    """
    TLS certificate not found.

    No certificate matching the client's SNI hostname was found; the default certificate
    will be used if one is configured.
    """
    TLS_NO_CERTIFICATES_AVAILABLE = "tls.no-certificates-available"
    """
    No TLS certificates available.

    No valid TLS certificates are available for this listener; TLS connections will fail
    until a certificate is provisioned.
    """
    TLS_MULTIPLE_CERTIFICATES_AVAILABLE = "tls.multiple-certificates-available"
    """
    Multiple TLS certificates available.

    More than one certificate matches the requested SNI hostname; the first matching
    certificate will be used.
    """
    TLS_EXPIRED_CERTIFICATE_REMOVED = "tls.expired-certificate-removed"
    """
    Certificate expired and removed.

    An expired TLS certificate was automatically removed from the active certificate
    store during a cleanup cycle.
    """
    TLS_RPT_RECORD_FETCH = "tls-rpt.record-fetch"
    """
    Fetched TLS-RPT record.

    The TLS-RPT DNS record for the recipient domain was fetched to determine where TLS
    failure reports should be sent.
    """
    TLS_RPT_RECORD_FETCH_ERROR = "tls-rpt.record-fetch-error"
    """
    Error fetching TLS-RPT record.

    A DNS error occurred while fetching the TLS-RPT record; TLS failure reports cannot
    be sent for this domain.
    """
    TLS_RPT_RECORD_NOT_FOUND = "tls-rpt.record-not-found"
    """
    TLS-RPT record not found.

    No TLS-RPT record was found for the domain; the domain has not opted into TLS
    failure reporting.
    """
    WEB_DAV_PROPFIND = "web-dav.propfind"
    """
    WebDAV PROPFIND request.

    A client requested property metadata for a resource or collection (used by
    CalDAV/CardDAV for calendar and contact discovery).
    """
    WEB_DAV_PROPPATCH = "web-dav.proppatch"
    """
    WebDAV PROPPATCH request.

    A client updated property metadata on a resource or collection.
    """
    WEB_DAV_GET = "web-dav.get"
    """
    WebDAV GET request.

    A client downloaded a resource such as a calendar event, contact, or file.
    """
    WEB_DAV_HEAD = "web-dav.head"
    """
    WebDAV HEAD request.

    A client requested headers only for a resource, typically to check existence or
    modification time without downloading the body.
    """
    WEB_DAV_REPORT = "web-dav.report"
    """
    WebDAV REPORT request.

    A client issued a REPORT query, used by CalDAV/CardDAV for calendar queries,
    free-busy lookups, and sync operations.
    """
    WEB_DAV_MKCOL = "web-dav.mkcol"
    """
    WebDAV MKCOL request.

    A client created a new collection (folder) on the server.
    """
    WEB_DAV_MKCALENDAR = "web-dav.mkcalendar"
    """
    WebDAV MKCALENDAR request.

    A CalDAV client created a new calendar collection.
    """
    WEB_DAV_DELETE = "web-dav.delete"
    """
    WebDAV DELETE request.

    A client deleted a resource or collection from the server.
    """
    WEB_DAV_PUT = "web-dav.put"
    """
    WebDAV PUT request.

    A client uploaded or updated a resource such as a calendar event or contact card.
    """
    WEB_DAV_POST = "web-dav.post"
    """
    WebDAV POST request.

    A client submitted data via POST, typically used for CalDAV scheduling or free-busy
    queries.
    """
    WEB_DAV_PATCH = "web-dav.patch"
    """
    WebDAV PATCH request.

    A client applied a partial update to a resource.
    """
    WEB_DAV_COPY = "web-dav.copy"
    """
    WebDAV COPY request.

    A client copied a resource or collection to another location on the server.
    """
    WEB_DAV_MOVE = "web-dav.move"
    """
    WebDAV MOVE request.

    A client moved or renamed a resource or collection on the server.
    """
    WEB_DAV_LOCK = "web-dav.lock"
    """
    WebDAV LOCK request.

    A client acquired a write lock on a resource to prevent concurrent modifications.
    """
    WEB_DAV_UNLOCK = "web-dav.unlock"
    """
    WebDAV UNLOCK request.

    A client released a previously acquired write lock on a resource.
    """
    WEB_DAV_ACL = "web-dav.acl"
    """
    WebDAV ACL request.

    A client modified the access control list for a resource or collection.
    """
    WEB_DAV_OPTIONS = "web-dav.options"
    """
    WebDAV OPTIONS request.

    A client requested the supported HTTP methods and WebDAV features for a resource,
    typically during capability discovery.
    """
    WEB_DAV_ERROR = "web-dav.error"
    """
    WebDAV error.

    An error occurred while processing a WebDAV request; check the associated status
    code and resource path.
    """


class FailureReportingOption(StrEnum):
    ALL = "all"
    """Generate report if all authentication mechanisms fail."""
    ANY = "any"
    """Generate report if any authentication mechanism fails."""
    DKIM_FAILURE = "dkimFailure"
    """Generate report if DKIM authentication fails."""
    SPF_FAILURE = "spfFailure"
    """Generate report if SPF authentication fails."""


class FoundationDbProtocol(StrEnum):
    NEGOTIATE = "negotiate"
    """Negotiate with the cluster."""
    V71 = "v71"
    """FoundationDB 7.1."""
    V72 = "v72"
    """FoundationDB 7.2."""
    V73 = "v73"
    """FoundationDB 7.3."""
    V74 = "v74"
    """FoundationDB 7.4."""
    V80 = "v80"
    """FoundationDB 8.0."""


class HeaderProtection(StrEnum):
    NONE = "none"
    """None."""
    NO_CONFIDENTIALITY = "noConfidentiality"
    """Protected, headers visible."""
    BASELINE = "baseline"
    """Protected, Subject hidden."""


class IpProtocol(StrEnum):
    UDP = "udp"
    """UDP."""
    TCP = "tcp"
    """TCP."""


class KeepStreamMode(StrEnum):
    EVERYWHERE = "everywhere"
    """Subscribe on every server and publish on one."""
    OWNER = "owner"
    """Subscribe and publish on one server chosen per cluster."""


class Locale(StrEnum):
    EN_US = "en-US"
    """English (USA)."""
    AA_DJ = "aa-DJ"
    """Afar (Djibouti, Cadu/Laaqo Dialects)."""
    AA_ER = "aa-ER"
    """Afar (Eritrea, Cadu/Laaqo Dialects)."""
    SSY_ER = "ssy-ER"
    """Afar (Eritrea, Saaho Dialect)."""
    AA_ET = "aa-ET"
    """Afar (Ethiopia, Cadu/Carra Dialects)."""
    AF_ZA = "af-ZA"
    """Afrikaans (South Africa)."""
    AGR_PE = "agr-PE"
    """Awajún (agr) (Peru)."""
    AK_GH = "ak-GH"
    """Akan (Ghana)."""
    AM_ET = "am-ET"
    """Amharic (Ethiopia)."""
    AN_ES = "an-ES"
    """Aragonese (Spain)."""
    ANP_IN = "anp-IN"
    """Angika (India)."""
    AR_AE = "ar-AE"
    """Arabic (United Arab Emirates)."""
    AR_BH = "ar-BH"
    """Arabic (Bahrain)."""
    AR_DZ = "ar-DZ"
    """Arabic (Algeria)."""
    AR_EG = "ar-EG"
    """Arabic (Egypt)."""
    AR_IN = "ar-IN"
    """Arabic (India)."""
    AR_IQ = "ar-IQ"
    """Arabic (Iraq)."""
    AR_JO = "ar-JO"
    """Arabic (Jordan)."""
    AR_KW = "ar-KW"
    """Arabic (Kuwait)."""
    AR_LB = "ar-LB"
    """Arabic (Lebanon)."""
    AR_LY = "ar-LY"
    """Arabic (Libyan Arab Jamahiriya)."""
    AR_MA = "ar-MA"
    """Arabic (Morocco)."""
    AR_OM = "ar-OM"
    """Arabic (Oman)."""
    AR_QA = "ar-QA"
    """Arabic (Qatar)."""
    AR_SA = "ar-SA"
    """Arabic (Saudi Arabia)."""
    AR_SD = "ar-SD"
    """Arabic (Sudan)."""
    AR_SS = "ar-SS"
    """Arabic (South Sudan)."""
    AR_SY = "ar-SY"
    """Arabic (Syrian Arab Republic)."""
    AR_TN = "ar-TN"
    """Arabic (Tunisia)."""
    AR_YE = "ar-YE"
    """Arabic (Yemen)."""
    AS_IN = "as-IN"
    """Assamese (India)."""
    AST_ES = "ast-ES"
    """Asturian (Spain)."""
    AYC_PE = "ayc-PE"
    """Aymara (ayc) (Peru)."""
    AZ_AZ = "az-AZ"
    """Azeri (Azerbaijan, latin)."""
    AZ_IR = "az-IR"
    """South Azerbaijani (Iran)."""
    BE_BY = "be-BY"
    """Belarusian (Belarus)."""
    BE_LATN_BY = "be-Latn-BY"
    """Belarusian Latin-Script (Belarus)."""
    BEM_ZM = "bem-ZM"
    """Bemba (Zambia)."""
    BER_DZ = "ber-DZ"
    """Berber (Algeria, latin)."""
    BER_MA = "ber-MA"
    """Berber (Morocco, tifinagh)."""
    BG_BG = "bg-BG"
    """Bulgarian (Bulgaria)."""
    BHB_IN = "bhb-IN"
    """Bhili(devanagari) (India)."""
    BHO_IN = "bho-IN"
    """Bhojpuri (India)."""
    BHO_NP = "bho-NP"
    """Bhojpuri (Nepal)."""
    BI_VU = "bi-VU"
    """Bislama (Vanuatu)."""
    BN_BD = "bn-BD"
    """Bangla (Bangladesh)."""
    BN_IN = "bn-IN"
    """Bangla (India)."""
    BO_CN = "bo-CN"
    """Tibetan (P.R. of China)."""
    BO_IN = "bo-IN"
    """Tibetan (India)."""
    BR_FR = "br-FR"
    """Breton (France)."""
    ES_419 = "es-419"
    """Spanish (Latin America)."""
    BRX_IN = "brx-IN"
    """Bodo (India)."""
    BS_BA = "bs-BA"
    """Bosnian (Bosnia and Herzegowina)."""
    BYN_ER = "byn-ER"
    """Blin (Eritrea)."""
    CA_AD = "ca-AD"
    """Catalan (Andorra)."""
    CA_ES = "ca-ES"
    """Catalan (Spain)."""
    EN_150 = "en-150"
    """English (Europe)."""
    CA_ES_VALENCIA = "ca-ES-valencia"
    """Valencian (southern Catalan) (Spain with Euro)."""
    CA_FR = "ca-FR"
    """Catalan (France)."""
    CA_IT = "ca-IT"
    """Catalan (Italy, L'Alguer)."""
    CE_RU = "ce-RU"
    """Chechen (Russian Federation)."""
    CHR_US = "chr-US"
    """Cherokee (United States)."""
    CMN_TW = "cmn-TW"
    """Mandarin Chinese (Republic of China)."""
    CRH_UA = "crh-UA"
    """Crimean Tatar (Crimean Turkish) (Ukraine)."""
    CS_CZ = "cs-CZ"
    """Czech (Czech Republic)."""
    CSB_PL = "csb-PL"
    """Kashubian (Poland)."""
    CV_RU = "cv-RU"
    """Chuvash (Russia)."""
    CY_GB = "cy-GB"
    """Welsh (Great Britain)."""
    DA_DK = "da-DK"
    """Danish (Denmark)."""
    DE_AT = "de-AT"
    """German (Austria)."""
    DE_BE = "de-BE"
    """German (Belgium)."""
    EN_001 = "en-001"
    """English (world)."""
    DE_CH = "de-CH"
    """German (Switzerland)."""
    DE_DE = "de-DE"
    """German (Germany)."""
    DE_IT = "de-IT"
    """German (Italy)."""
    DE_LI = "de-LI"
    """German (Liechtenstein)."""
    DE_LU = "de-LU"
    """German (Luxemburg)."""
    AR_001 = "ar-001"
    """Arabic (world)."""
    DOI_IN = "doi-IN"
    """Dogri (India)."""
    DSB_DE = "dsb-DE"
    """Lower Sorbian (Germany)."""
    DV_MV = "dv-MV"
    """Dhivehi (Maldives)."""
    DZ_BT = "dz-BT"
    """Dzongkha (Bhutan)."""
    EL_CY = "el-CY"
    """Greek (Cyprus)."""
    EL_GR = "el-GR"
    """Greek (Greece)."""
    EN_AG = "en-AG"
    """English (Antigua and Barbuda)."""
    EN_AU = "en-AU"
    """English (Australia)."""
    EN_BW = "en-BW"
    """English (Botswana)."""
    EN_CA = "en-CA"
    """English (Canada)."""
    EN_DK = "en-DK"
    """English (Denmark)."""
    EN_GB = "en-GB"
    """English (Britain)."""
    EN_HK = "en-HK"
    """English (Hong Kong)."""
    EN_IE = "en-IE"
    """English (Ireland)."""
    EN_IL = "en-IL"
    """English (Israel)."""
    EN_IN = "en-IN"
    """English (India)."""
    EN_NG = "en-NG"
    """English (Nigeria)."""
    EN_NZ = "en-NZ"
    """English (New Zealand)."""
    EN_PH = "en-PH"
    """English (Philippines)."""
    EN_SC = "en-SC"
    """English (Seychelles)."""
    EN_SG = "en-SG"
    """English (Singapore)."""
    EN_ZA = "en-ZA"
    """English (South Africa)."""
    EN_ZM = "en-ZM"
    """English (Zambia)."""
    EN_ZW = "en-ZW"
    """English (Zimbabwe)."""
    EO = "eo"
    """Esperanto."""
    ES_AR = "es-AR"
    """Spanish (Argentina)."""
    ES_BO = "es-BO"
    """Spanish (Bolivia)."""
    ES_CL = "es-CL"
    """Spanish (Chile)."""
    ES_CO = "es-CO"
    """Spanish (Colombia)."""
    ES_CR = "es-CR"
    """Spanish (Costa Rica)."""
    ES_CU = "es-CU"
    """Spanish (Cuba)."""
    ES_DO = "es-DO"
    """Spanish (Dominican Republic)."""
    ES_EC = "es-EC"
    """Spanish (Ecuador)."""
    ES_ES = "es-ES"
    """Spanish (Spain)."""
    ES_GT = "es-GT"
    """Spanish (Guatemala)."""
    ES_HN = "es-HN"
    """Spanish (Honduras)."""
    ES_MX = "es-MX"
    """Spanish (Mexico)."""
    ES_NI = "es-NI"
    """Spanish (Nicaragua)."""
    ES_PA = "es-PA"
    """Spanish (Panama)."""
    ES_PE = "es-PE"
    """Spanish (Peru)."""
    ES_PR = "es-PR"
    """Spanish (Puerto Rico)."""
    ES_PY = "es-PY"
    """Spanish (Paraguay)."""
    ES_SV = "es-SV"
    """Spanish (El Salvador)."""
    ES_US = "es-US"
    """Spanish (USA)."""
    ES_UY = "es-UY"
    """Spanish (Uruguay)."""
    ES_VE = "es-VE"
    """Spanish (Venezuela)."""
    ET_EE = "et-EE"
    """Estonian (Estonia)."""
    EU_ES = "eu-ES"
    """Basque (Spain)."""
    ZH_HANS = "zh-Hans"
    """Chinese (Simplified)."""
    FA_IR = "fa-IR"
    """Persian (Iran)."""
    FF_SN = "ff-SN"
    """Fulah (Senegal)."""
    FI_FI = "fi-FI"
    """Finnish (Finland)."""
    FIL_PH = "fil-PH"
    """Filipino (Philippines)."""
    FO_FO = "fo-FO"
    """Faroese (Faroe Islands)."""
    FR_BE = "fr-BE"
    """French (Belgium)."""
    FR_CA = "fr-CA"
    """French (Canada)."""
    FR_CH = "fr-CH"
    """French (Switzerland)."""
    FR_FR = "fr-FR"
    """French (France)."""
    FR_LU = "fr-LU"
    """French (Luxemburg)."""
    ZH_HANT = "zh-Hant"
    """Chinese (Traditional)."""
    FUR_IT = "fur-IT"
    """Furlan (Italy)."""
    FY_DE = "fy-DE"
    """Sater Frisian and North Frisian (Germany)."""
    FY_NL = "fy-NL"
    """Frisian (Netherlands)."""
    GA_IE = "ga-IE"
    """Irish (Ireland)."""
    ZH_HANT_HK = "zh-Hant-HK"
    """Chinese (Hong Kong, Traditional)."""
    GD_GB = "gd-GB"
    """Scots Gaelic (Great Britain)."""
    GEZ_ER = "gez-ER"
    """Ge'ez (Eritrea)."""
    SR_LATN_BA = "sr-Latn-BA"
    """Serbian Latin-script (Bosnia and Herzegovina)."""
    GEZ_ET = "gez-ET"
    """Ge'ez (Ethiopia)."""
    SR_LATN_ME = "sr-Latn-ME"
    """Serbian Latin-script (Montenegro)."""
    GL_ES = "gl-ES"
    """Galician (Spain)."""
    AZ_LATN_AZ = "az-Latn-AZ"
    """Azerbaijani Latin-script (Azerbaijan)."""
    GU_IN = "gu-IN"
    """Gujarati (India)."""
    GV_GB = "gv-GB"
    """Manx Gaelic (Britain)."""
    HA_NG = "ha-NG"
    """Hausa (Nigeria)."""
    HAK_TW = "hak-TW"
    """Hakka Chinese (Republic of China)."""
    HE_IL = "he-IL"
    """Hebrew (Israel)."""
    HI_IN = "hi-IN"
    """Hindi (India)."""
    HIF_FJ = "hif-FJ"
    """Fiji Hindi (Latin) (Fiji)."""
    HNE_IN = "hne-IN"
    """Chhattisgarhi (India)."""
    HR_HR = "hr-HR"
    """Croatian (Croatia)."""
    HSB_DE = "hsb-DE"
    """Upper Sorbian (Germany)."""
    HT_HT = "ht-HT"
    """Kreyol (Haiti)."""
    HU_HU = "hu-HU"
    """Hungarian (Hungary)."""
    HY_AM = "hy-AM"
    """Armenian (Armenia)."""
    IA_FR = "ia-FR"
    """Interlingua (France)."""
    ID_ID = "id-ID"
    """Indonesian (Indonesia)."""
    IG_NG = "ig-NG"
    """Igbo (Nigeria)."""
    IK_CA = "ik-CA"
    """Inupiaq (Canada)."""
    IS_IS = "is-IS"
    """Icelandic (Iceland)."""
    IT_CH = "it-CH"
    """Italian (Switzerland)."""
    IT_IT = "it-IT"
    """Italian (Italy)."""
    IU_CA = "iu-CA"
    """Inuktitut (Nunavut, Canada)."""
    JA_JP = "ja-JP"
    """Japanese (Japan)."""
    KA_GE = "ka-GE"
    """Georgian (Georgia)."""
    KAB_DZ = "kab-DZ"
    """Kabyle (Algeria)."""
    KK_KZ = "kk-KZ"
    """Kazakh (Kazakhstan)."""
    KL_GL = "kl-GL"
    """Greenlandic (Greenland)."""
    KM_KH = "km-KH"
    """Khmer (Cambodia)."""
    KN_IN = "kn-IN"
    """Kannada (India)."""
    KO_KR = "ko-KR"
    """Korean (Republic of Korea)."""
    KOK_IN = "kok-IN"
    """Konkani (India)."""
    KS_IN = "ks-IN"
    """Kashmiri (India)."""
    KS_DEVA_IN = "ks-Deva-IN"
    """Kashmiri(devanagari) (India)."""
    KU_TR = "ku-TR"
    """Kurdish (latin) (Turkey)."""
    KW_GB = "kw-GB"
    """Cornish (Britain)."""
    KY_KG = "ky-KG"
    """Kyrgyz (Kyrgyzstan)."""
    LB_LU = "lb-LU"
    """Luxembourgish (Luxembourg)."""
    LG_UG = "lg-UG"
    """Luganda (Uganda)."""
    LI_BE = "li-BE"
    """Limburgish (Belgium)."""
    LI_NL = "li-NL"
    """Limburgish (Netherlands)."""
    LIJ_IT = "lij-IT"
    """Ligurian (Italy)."""
    LN_CD = "ln-CD"
    """Lingala (Democratic Republic of the Congo)."""
    LO_LA = "lo-LA"
    """Lao (Laos)."""
    LT_LT = "lt-LT"
    """Lithuanian (Lithuania)."""
    LV_LV = "lv-LV"
    """Latvian (Latvia)."""
    LZH_TW = "lzh-TW"
    """Literary Chinese (Republic of China)."""
    MAG_IN = "mag-IN"
    """Magahi (India)."""
    MAI_IN = "mai-IN"
    """Maithili (India)."""
    MAI_NP = "mai-NP"
    """Maithili (Nepal)."""
    MFE_MU = "mfe-MU"
    """Morisyen (Mauritius)."""
    MG_MG = "mg-MG"
    """Malagasy (Madagascar)."""
    MHR_RU = "mhr-RU"
    """Mari (Russia)."""
    MI_NZ = "mi-NZ"
    """Maori (New Zealand)."""
    MIQ_NI = "miq-NI"
    """Miskito (Nicaragua)."""
    MJW_IN = "mjw-IN"
    """Karbi (India)."""
    MK_MK = "mk-MK"
    """Macedonian (Macedonia)."""
    ML_IN = "ml-IN"
    """Malayalam (India)."""
    MN_MN = "mn-MN"
    """Mongolian (Mongolia)."""
    MNI_IN = "mni-IN"
    """Manipuri (India)."""
    MNW_MM = "mnw-MM"
    """Mon (Myanmar)."""
    MR_IN = "mr-IN"
    """Marathi (India)."""
    MS_MY = "ms-MY"
    """Malay (Malaysia)."""
    MT_MT = "mt-MT"
    """Maltese (Malta)."""
    MY_MM = "my-MM"
    """Burmese (Myanmar)."""
    NAN_TW = "nan-TW"
    """Min Nan Chinese (Republic of China)."""
    NAN_LATN_TW = "nan-Latn-TW"
    """Minnan (Taiwan)."""
    NB_NO = "nb-NO"
    """Norwegian (Bokmål) (Norway)."""
    NDS_DE = "nds-DE"
    """Low(lands) Saxon (Germany)."""
    NDS_NL = "nds-NL"
    """Low(lands) Saxon (Netherlands)."""
    NE_NP = "ne-NP"
    """Nepali (Nepal)."""
    NHN_MX = "nhn-MX"
    """Central Nahuatl (Mexico)."""
    NIU_NU = "niu-NU"
    """Niuean (Vagahau Niue) (Niue)."""
    NIU_NZ = "niu-NZ"
    """Niuean (Vagahau Niue) (New Zealand)."""
    NL_AW = "nl-AW"
    """Dutch (Aruba)."""
    NL_BE = "nl-BE"
    """Dutch (Belgium)."""
    NL_NL = "nl-NL"
    """Dutch (Netherlands)."""
    NN_NO = "nn-NO"
    """Nynorsk (Norway)."""
    NR_ZA = "nr-ZA"
    """Southern Ndebele (South Africa)."""
    NSO_ZA = "nso-ZA"
    """Northern Sotho (South Africa)."""
    OC_FR = "oc-FR"
    """Occitan (France)."""
    OM_ET = "om-ET"
    """Oromo (Ethiopia)."""
    OM_KE = "om-KE"
    """Oromo (Kenya)."""
    OR_IN = "or-IN"
    """Odia (India)."""
    OS_RU = "os-RU"
    """Ossetian (Russia)."""
    PA_IN = "pa-IN"
    """Punjabi (Indian Punjabi, Gurmukhi)."""
    PA_PK = "pa-PK"
    """Punjabi (Shahmukhi) (Pakistan)."""
    PAP_AW = "pap-AW"
    """Papiamento (Aruba)."""
    PAP_CW = "pap-CW"
    """Papiamento (Curaçao)."""
    PL_PL = "pl-PL"
    """Polish (Poland)."""
    PS_AF = "ps-AF"
    """Pashto (Afghanistan)."""
    PT_BR = "pt-BR"
    """Portuguese (Brasil)."""
    PT_PT = "pt-PT"
    """Portuguese (Portugal)."""
    QUZ_PE = "quz-PE"
    """Cusco Quechua (Peru)."""
    RAJ_IN = "raj-IN"
    """Rajasthani (India)."""
    RO_RO = "ro-RO"
    """Romanian (Romania)."""
    RU_RU = "ru-RU"
    """Russian (Russia)."""
    RU_UA = "ru-UA"
    """Russian (Ukraine)."""
    RW_RW = "rw-RW"
    """Kinyarwanda (Rwanda)."""
    SA_IN = "sa-IN"
    """Sanskrit (India)."""
    SAH_RU = "sah-RU"
    """Sakha (Yakut) (Russian Federation)."""
    SAT_IN = "sat-IN"
    """Santali (India)."""
    SC_IT = "sc-IT"
    """Sardinian (Italy)."""
    SD_IN = "sd-IN"
    """Sindhi (India)."""
    SD_DEVA_IN = "sd-Deva-IN"
    """Sindhi (India)."""
    SE_NO = "se-NO"
    """Northern Saami (Norway)."""
    SGS_LT = "sgs-LT"
    """Samogitian (Lithuania)."""
    SHN_MM = "shn-MM"
    """Shan (Myanmar)."""
    SHS_CA = "shs-CA"
    """Shuswap (Canada)."""
    SI_LK = "si-LK"
    """Sinhala (Sri Lanka)."""
    SID_ET = "sid-ET"
    """Sidama (Ethiopia)."""
    SK_SK = "sk-SK"
    """Slovak (Slovak)."""
    SL_SI = "sl-SI"
    """Slovenian (Slovenia)."""
    SM_WS = "sm-WS"
    """Samoan (Samoa)."""
    SO_DJ = "so-DJ"
    """Somali (Djibouti)."""
    SO_ET = "so-ET"
    """Somali (Ethiopia)."""
    SO_KE = "so-KE"
    """Somali (Kenya)."""
    SO_SO = "so-SO"
    """Somali (Somalia)."""
    SQ_AL = "sq-AL"
    """Albanian (Albania)."""
    SQ_MK = "sq-MK"
    """Albanian (Macedonia)."""
    SR_ME = "sr-ME"
    """Serbian (Montenegro)."""
    SR_RS = "sr-RS"
    """Serbian (Serbia)."""
    SR_LATN_RS = "sr-Latn-RS"
    """Serbian Latin (Serbia)."""
    SS_ZA = "ss-ZA"
    """Swati (South Africa)."""
    ST_ZA = "st-ZA"
    """Sotho (South Africa)."""
    SV_FI = "sv-FI"
    """Swedish (Finland)."""
    SV_SE = "sv-SE"
    """Swedish (Sweden)."""
    SW_KE = "sw-KE"
    """Swahili (Kenya)."""
    SW_TZ = "sw-TZ"
    """Swahili (Tanzania)."""
    SZL_PL = "szl-PL"
    """Silesian (Poland)."""
    TA_IN = "ta-IN"
    """Tamil (India)."""
    TA_LK = "ta-LK"
    """Tamil (Sri Lanka)."""
    TCY_IN = "tcy-IN"
    """Tulu (India)."""
    TE_IN = "te-IN"
    """Telugu (India)."""
    TG_TJ = "tg-TJ"
    """Tajik (Tajikistan)."""
    TH_TH = "th-TH"
    """Thai (Thailand)."""
    THE_NP = "the-NP"
    """Tharu (Nepal)."""
    TI_ER = "ti-ER"
    """Tigrigna (Eritrea)."""
    TI_ET = "ti-ET"
    """Tigrigna (Ethiopia)."""
    TIG_ER = "tig-ER"
    """Tigre (Eritrea)."""
    TK_TM = "tk-TM"
    """Turkmen (Turkmenistan)."""
    TL_PH = "tl-PH"
    """Tagalog (Philippines)."""
    TN_ZA = "tn-ZA"
    """Tswana (South Africa)."""
    TO_TO = "to-TO"
    """Tongan (Tonga)."""
    TPI_PG = "tpi-PG"
    """Tok Pisin (Papua New Guinea)."""
    TR_CY = "tr-CY"
    """Turkish (Cyprus)."""
    TR_TR = "tr-TR"
    """Turkish (Turkey)."""
    TS_ZA = "ts-ZA"
    """Tsonga (South Africa)."""
    TT_RU = "tt-RU"
    """Tatar (Russia)."""
    TT_LATN_RU = "tt-Latn-RU"
    """Tatar (Russia, IQTElif)."""
    UG_CN = "ug-CN"
    """Uyghur (China)."""
    UK_UA = "uk-UA"
    """Ukrainian (Ukraine)."""
    UNM_US = "unm-US"
    """Unami Delaware (USA)."""
    UR_IN = "ur-IN"
    """Urdu (India)."""
    UR_PK = "ur-PK"
    """Urdu (Pakistan)."""
    UZ_UZ = "uz-UZ"
    """Uzbek (latin) (Uzbekistan)."""
    UZ_CYRL_UZ = "uz-Cyrl-UZ"
    """Uzbek (cyrillic) (Uzbekistan)."""
    VE_ZA = "ve-ZA"
    """Venda (South Africa)."""
    VI_VN = "vi-VN"
    """Vietnamese (Vietnam)."""
    WA_BE = "wa-BE"
    """Walloon (Belgium)."""
    UZ_LATN_UZ = "uz-Latn-UZ"
    """Uzbek Latin-script (Uzbekistan)."""
    WAE_CH = "wae-CH"
    """Walser (Switzerland)."""
    WAL_ET = "wal-ET"
    """Walaita (Ethiopia)."""
    WO_SN = "wo-SN"
    """Wolof (Senegal)."""
    XH_ZA = "xh-ZA"
    """Xhosa (South Africa)."""
    YI_US = "yi-US"
    """Yiddish (USA)."""
    YO_NG = "yo-NG"
    """Yoruba (Nigeria)."""
    YUE_HK = "yue-HK"
    """Yue Chinese (Cantonese) (Hong Kong)."""
    YUW_PG = "yuw-PG"
    """YauNungon (Papua New Guinea)."""
    ZH_CN = "zh-CN"
    """Chinese (Peoples Republic of China)."""
    ZH_HK = "zh-HK"
    """Chinese (Hong Kong)."""
    ZH_SG = "zh-SG"
    """Chinese (Singapore)."""
    ZH_TW = "zh-TW"
    """Chinese (Taiwan R.O.C)."""
    ZU_ZA = "zu-ZA"
    """Zulu (South Africa)."""


class MetricType(StrEnum):
    ACME_AUTH_ERROR = "acme.auth-error"
    """ACME authentication error."""
    ACME_AUTH_TOO_MANY_ATTEMPTS = "acme.auth-too-many-attempts"
    """Too many ACME authentication attempts."""
    ACME_ORDER_COMPLETED = "acme.order-completed"
    """ACME order completed."""
    ACME_ORDER_INVALID = "acme.order-invalid"
    """ACME order invalid."""
    ACME_CLIENT_MISSING_SNI = "acme.client-missing-sni"
    """ACME client missing SNI."""
    ACME_TLS_ALPN_ERROR = "acme.tls-alpn-error"
    """ACME TLS ALPN error."""
    ACME_TOKEN_NOT_FOUND = "acme.token-not-found"
    """ACME token not found."""
    ACME_ERROR = "acme.error"
    """ACME error."""
    AI_REQUEST_TIME = "ai.request-time"
    """AI request duration."""
    AI_INPUT_TOKENS = "ai.input-tokens"
    """AI input tokens per request."""
    AI_OUTPUT_TOKENS = "ai.output-tokens"
    """AI output tokens per request."""
    AI_API_ERROR = "ai.api-error"
    """AI API error."""
    AI_REQUEST = "ai.request"
    """AI request completed."""
    AI_SPAM_VERDICT = "ai.spam-verdict"
    """AI spam verdict."""
    AI_SPAM_SKIPPED = "ai.spam-skipped"
    """AI spam classifier skipped."""
    AI_BREAKER_OPEN = "ai.breaker-open"
    """AI model circuit breaker open."""
    ARC_CHAIN_INVALID = "arc.chain-invalid"
    """ARC chain invalid."""
    ARC_SIGNATURE_INVALID = "arc.signature-invalid"
    """ARC signature invalid."""
    ARC_HASH_MISMATCH = "arc.hash-mismatch"
    """ARC body hash mismatch."""
    AUTH_SUCCESS = "auth.success"
    """Authentication successful."""
    AUTH_FAILED = "auth.failed"
    """Authentication failed."""
    AUTH_TOO_MANY_ATTEMPTS = "auth.too-many-attempts"
    """Too many authentication attempts."""
    AUTH_ERROR = "auth.error"
    """Authentication error."""
    CACHE_MESSAGES_SIZE = "cache.messages-size"
    """Memory used by the e-mail data cache."""
    CACHE_MESSAGES_LARGE_SIZE = "cache.messages-large-size"
    """
    Total size of the large-account e-mail data caches held in memory, both those
    retained by the large tier and those still referenced by in-flight requests.
    """
    CACHE_SIZE = "cache.size"
    """Memory used by all other caches."""
    CACHE_SWAP_PENDING = "cache.swap-pending"
    """Cache snapshots with changes not yet written to the swap tier."""
    CACHE_MISS = "cache.miss"
    """Cache miss."""
    CACHE_HIT = "cache.hit"
    """Cache hit."""
    CACHE_STALE = "cache.stale"
    """Cache is stale."""
    CACHE_ENTRY_TOO_LARGE = "cache.entry-too-large"
    """Cache entry too large."""
    CACHE_SWAP_HIT = "cache.swap-hit"
    """Cache snapshot loaded."""
    CACHE_SWAP_MISS = "cache.swap-miss"
    """Cache snapshot unavailable."""
    CACHE_SWAP_WRITE = "cache.swap-write"
    """Cache snapshot written."""
    CACHE_SWAP_ERROR = "cache.swap-error"
    """Cache swap tier error."""
    CALENDAR_ALARM_SENT = "calendar.alarm-sent"
    """Calendar alarm sent."""
    CALENDAR_ALARM_FAILED = "calendar.alarm-failed"
    """Calendar alarm could not be sent."""
    CALENDAR_ITIP_MESSAGE_SENT = "calendar.itip-message-sent"
    """Calendar iTIP message sent."""
    CALENDAR_ITIP_MESSAGE_RECEIVED = "calendar.itip-message-received"
    """Calendar iTIP message received."""
    CALENDAR_ITIP_MESSAGE_ERROR = "calendar.itip-message-error"
    """iTIP message error."""
    CLUSTER_SUBSCRIBER_ERROR = "cluster.subscriber-error"
    """PubSub subscriber error."""
    CLUSTER_SUBSCRIBER_DISCONNECTED = "cluster.subscriber-disconnected"
    """PubSub subscriber disconnected."""
    CLUSTER_PUBLISHER_ERROR = "cluster.publisher-error"
    """PubSub publisher error."""
    DANE_AUTHENTICATION_SUCCESS = "dane.authentication-success"
    """DANE authentication successful."""
    DANE_AUTHENTICATION_FAILURE = "dane.authentication-failure"
    """DANE authentication failed."""
    DANE_NO_CERTIFICATES_FOUND = "dane.no-certificates-found"
    """No certificates found for DANE."""
    DANE_CERTIFICATE_PARSE_ERROR = "dane.certificate-parse-error"
    """Error parsing certificate for DANE."""
    DANE_TLSA_RECORD_FETCH_ERROR = "dane.tlsa-record-fetch-error"
    """Error fetching TLSA record."""
    DANE_TLSA_RECORD_NOT_FOUND = "dane.tlsa-record-not-found"
    """TLSA record not found."""
    DANE_TLSA_RECORD_NOT_DNSSEC_SIGNED = "dane.tlsa-record-not-dnssec-signed"
    """TLSA record not DNSSEC signed."""
    DANE_TLSA_RECORD_INVALID = "dane.tlsa-record-invalid"
    """Invalid TLSA record."""
    DANE_BOGUS_DNSSEC_RECORD = "dane.bogus-dnssec-record"
    """Bogus DNSSEC record."""
    DELIVERY_TOTAL_TIME = "delivery.total-time"
    """Total message delivery time from submission to delivery."""
    DELIVERY_ATTEMPT_TIME = "delivery.attempt-time"
    """Message delivery time."""
    DELIVERY_ACTIVE_CONNECTIONS = "delivery.active-connections"
    """Active delivery connections."""
    DELIVERY_ATTEMPT_START = "delivery.attempt-start"
    """Delivery attempt started."""
    DELIVERY_ATTEMPT_END = "delivery.attempt-end"
    """Delivery attempt ended."""
    DELIVERY_COMPLETED = "delivery.completed"
    """Delivery completed."""
    DELIVERY_MX_LOOKUP_FAILED = "delivery.mx-lookup-failed"
    """MX record lookup failed."""
    DELIVERY_IP_LOOKUP_FAILED = "delivery.ip-lookup-failed"
    """IP address lookup failed."""
    DELIVERY_NULL_MX = "delivery.null-mx"
    """Null MX record found."""
    DELIVERY_GREETING_FAILED = "delivery.greeting-failed"
    """SMTP greeting failed."""
    DELIVERY_EHLO_REJECTED = "delivery.ehlo-rejected"
    """SMTP EHLO rejected."""
    DELIVERY_AUTH_FAILED = "delivery.auth-failed"
    """SMTP authentication failed."""
    DELIVERY_MAIL_FROM_REJECTED = "delivery.mail-from-rejected"
    """SMTP MAIL FROM rejected."""
    DELIVERY_DELIVERED = "delivery.delivered"
    """Message delivered."""
    DELIVERY_RCPT_TO_REJECTED = "delivery.rcpt-to-rejected"
    """SMTP RCPT TO rejected."""
    DELIVERY_RCPT_TO_FAILED = "delivery.rcpt-to-failed"
    """SMTP RCPT TO failed."""
    DELIVERY_MESSAGE_REJECTED = "delivery.message-rejected"
    """Message rejected by remote server."""
    DELIVERY_START_TLS_UNAVAILABLE = "delivery.start-tls-unavailable"
    """STARTTLS unavailable."""
    DELIVERY_START_TLS_ERROR = "delivery.start-tls-error"
    """STARTTLS error."""
    DELIVERY_START_TLS_DISABLED = "delivery.start-tls-disabled"
    """STARTTLS disabled."""
    DELIVERY_IMPLICIT_TLS_ERROR = "delivery.implicit-tls-error"
    """Implicit TLS error."""
    DELIVERY_CONCURRENCY_LIMIT_EXCEEDED = "delivery.concurrency-limit-exceeded"
    """Concurrency limit exceeded."""
    DELIVERY_RATE_LIMIT_EXCEEDED = "delivery.rate-limit-exceeded"
    """Rate limit exceeded."""
    DELIVERY_DOUBLE_BOUNCE = "delivery.double-bounce"
    """Discarding message after double bounce."""
    DELIVERY_DSN_SUCCESS = "delivery.dsn-success"
    """DSN success notification."""
    DELIVERY_DSN_TEMP_FAIL = "delivery.dsn-temp-fail"
    """DSN temporary failure notification."""
    DELIVERY_DSN_PERM_FAIL = "delivery.dsn-perm-fail"
    """DSN permanent failure notification."""
    DKIM_PASS = "dkim.pass"
    """DKIM verification passed."""
    DKIM_NEUTRAL = "dkim.neutral"
    """DKIM verification neutral."""
    DKIM_FAIL = "dkim.fail"
    """DKIM verification failed."""
    DKIM_PERM_ERROR = "dkim.perm-error"
    """DKIM permanent error."""
    DKIM_TEMP_ERROR = "dkim.temp-error"
    """DKIM temporary error."""
    DKIM_NONE = "dkim.none"
    """No DKIM signature."""
    DKIM_SIGNATURE_INVALID = "dkim.signature-invalid"
    """DKIM signature invalid."""
    DKIM_PUBLIC_KEY_ERROR = "dkim.public-key-error"
    """DKIM public key error."""
    DKIM_VERIFICATION_FAILED = "dkim.verification-failed"
    """DKIM signature verification failed."""
    DKIM_HASH_MISMATCH = "dkim.hash-mismatch"
    """DKIM body hash mismatch."""
    DKIM_SIGNER_NOT_FOUND = "dkim.signer-not-found"
    """DKIM signer not found."""
    DKIM2_INSTANCE_INVALID = "dkim2.instance-invalid"
    """DKIM2 Message-Instance invalid."""
    DKIM2_SIGNATURE_INVALID = "dkim2.signature-invalid"
    """DKIM2 signature invalid."""
    DKIM2_CHAIN_INVALID = "dkim2.chain-invalid"
    """DKIM2 chain invalid."""
    DKIM2_TIMESTAMP_INVALID = "dkim2.timestamp-invalid"
    """DKIM2 timestamp invalid."""
    DKIM2_ENVELOPE_MISMATCH = "dkim2.envelope-mismatch"
    """DKIM2 envelope mismatch."""
    DKIM2_CUSTODY_BROKEN = "dkim2.custody-broken"
    """DKIM2 chain of custody broken."""
    DKIM2_PUBLIC_KEY_ERROR = "dkim2.public-key-error"
    """DKIM2 public key error."""
    DKIM2_VERIFICATION_FAILED = "dkim2.verification-failed"
    """DKIM2 signature verification failed."""
    DKIM2_HASH_MISMATCH = "dkim2.hash-mismatch"
    """DKIM2 hash mismatch."""
    DKIM2_RECIPE_ERROR = "dkim2.recipe-error"
    """DKIM2 recipe error."""
    DKIM2_SIGNING_FAILED = "dkim2.signing-failed"
    """DKIM2 signing failed."""
    DKIM2_DSN_NOT_ALIGNED = "dkim2.dsn-not-aligned"
    """DKIM2 DSN signer not aligned."""
    DKIM2_DSN_PROPAGATED = "dkim2.dsn-propagated"
    """DKIM2 DSN propagated."""
    DMARC_PASS = "dmarc.pass"
    """DMARC check passed."""
    DMARC_FAIL = "dmarc.fail"
    """DMARC check failed."""
    DMARC_PERM_ERROR = "dmarc.perm-error"
    """DMARC permanent error."""
    DMARC_TEMP_ERROR = "dmarc.temp-error"
    """DMARC temporary error."""
    DMARC_NONE = "dmarc.none"
    """No DMARC record."""
    DNS_LOOKUP_TIME = "dns.lookup-time"
    """DNS lookup time."""
    DNS_RECORD_CREATION_FAILED = "dns.record-creation-failed"
    """DNS record creation failed."""
    DNS_RECORD_DELETION_FAILED = "dns.record-deletion-failed"
    """DNS record deletion failed."""
    DNS_RECORD_LOOKUP_FAILED = "dns.record-lookup-failed"
    """DNS record lookup failed."""
    DNS_RECORD_PROPAGATION_TIMEOUT = "dns.record-propagation-timeout"
    """DNS record propagation timeout."""
    DOMAIN_COUNT = "domain.count"
    """Total number of domains."""
    ENCRYPTION_KEY_LOOKUP_TIME = "encryption.key-lookup-time"
    """Recipient key discovery lookup time."""
    ENCRYPTION_ENCRYPTION_SKIPPED = "encryption.encryption-skipped"
    """Encryption skipped."""
    ENCRYPTION_AT_REST_ENCRYPTED = "encryption.at-rest-encrypted"
    """Message encrypted at rest."""
    ENCRYPTION_GATEWAY_ENCRYPTED = "encryption.gateway-encrypted"
    """Gateway encrypted message."""
    ENCRYPTION_GATEWAY_PLAINTEXT = "encryption.gateway-plaintext"
    """Gateway sent plaintext."""
    ENCRYPTION_GATEWAY_BOUNCED = "encryption.gateway-bounced"
    """Gateway bounced message."""
    ENCRYPTION_KEY_LOOKUP = "encryption.key-lookup"
    """Key lookup."""
    ENCRYPTION_KEY_HARVESTED = "encryption.key-harvested"
    """Key harvested."""
    ENCRYPTION_KEY_CHANGE = "encryption.key-change"
    """Key change pending approval."""
    ENCRYPTION_CRL_FETCH_FAILED = "encryption.crl-fetch-failed"
    """CRL download failed."""
    ENCRYPTION_DNSSEC_BOGUS = "encryption.dnssec-bogus"
    """DNSSEC validation failed."""
    EVAL_ERROR = "eval.error"
    """Expression evaluation error."""
    EVAL_DIRECTORY_NOT_FOUND = "eval.directory-not-found"
    """Directory not found while evaluating expression."""
    EVAL_STORE_NOT_FOUND = "eval.store-not-found"
    """Store not found while evaluating expression."""
    HTTP_REQUEST_TIME = "http.request-time"
    """HTTP connection duration."""
    HTTP_ACTIVE_CONNECTIONS = "http.active-connections"
    """Active HTTP connections."""
    HTTP_CONNECTION_START = "http.connection-start"
    """HTTP connection started."""
    HTTP_ERROR = "http.error"
    """HTTP error occurred."""
    HTTP_REQUEST_BODY = "http.request-body"
    """HTTP request body."""
    HTTP_RESPONSE_BODY = "http.response-body"
    """HTTP response body."""
    HTTP_X_FORWARDED_MISSING = "http.x-forwarded-missing"
    """X-Forwarded-For header is missing."""
    HTTP_X_FORWARDED_INVALID = "http.x-forwarded-invalid"
    """Invalid forwarding header."""
    IMAP_REQUEST_TIME = "imap.request-time"
    """IMAP connection duration."""
    IMAP_ACTIVE_CONNECTIONS = "imap.active-connections"
    """Active IMAP connections."""
    IMAP_CONNECTION_START = "imap.connection-start"
    """IMAP connection started."""
    IMAP_CONNECTION_END = "imap.connection-end"
    """IMAP connection ended."""
    INCOMING_REPORT_DMARC_REPORT = "incoming-report.dmarc-report"
    """DMARC report received."""
    INCOMING_REPORT_DMARC_REPORT_WITH_WARNINGS = (
        "incoming-report.dmarc-report-with-warnings"
    )
    """DMARC report received with warnings."""
    INCOMING_REPORT_TLS_REPORT = "incoming-report.tls-report"
    """TLS report received."""
    INCOMING_REPORT_TLS_REPORT_WITH_WARNINGS = (
        "incoming-report.tls-report-with-warnings"
    )
    """TLS report received with warnings."""
    INCOMING_REPORT_ABUSE_REPORT = "incoming-report.abuse-report"
    """Abuse report received."""
    INCOMING_REPORT_AUTH_FAILURE_REPORT = "incoming-report.auth-failure-report"
    """Authentication failure report received."""
    INCOMING_REPORT_FRAUD_REPORT = "incoming-report.fraud-report"
    """Fraud report received."""
    INCOMING_REPORT_NOT_SPAM_REPORT = "incoming-report.not-spam-report"
    """Not spam report received."""
    INCOMING_REPORT_VIRUS_REPORT = "incoming-report.virus-report"
    """Virus report received."""
    INCOMING_REPORT_OTHER_REPORT = "incoming-report.other-report"
    """Other type of report received."""
    INCOMING_REPORT_MESSAGE_PARSE_FAILED = "incoming-report.message-parse-failed"
    """Failed to parse incoming report message."""
    INCOMING_REPORT_DMARC_PARSE_FAILED = "incoming-report.dmarc-parse-failed"
    """Failed to parse DMARC report."""
    INCOMING_REPORT_TLS_RPC_PARSE_FAILED = "incoming-report.tls-rpc-parse-failed"
    """Failed to parse TLS RPC report."""
    INCOMING_REPORT_ARF_PARSE_FAILED = "incoming-report.arf-parse-failed"
    """Failed to parse ARF report."""
    INCOMING_REPORT_DECOMPRESS_ERROR = "incoming-report.decompress-error"
    """Error decompressing report."""
    IPREV_PASS = "iprev.pass"
    """IPREV check passed."""
    IPREV_FAIL = "iprev.fail"
    """IPREV check failed."""
    IPREV_PERM_ERROR = "iprev.perm-error"
    """IPREV permanent error."""
    IPREV_TEMP_ERROR = "iprev.temp-error"
    """IPREV temporary error."""
    IPREV_NONE = "iprev.none"
    """No IPREV record."""
    JMAP_METHOD_CALL = "jmap.method-call"
    """JMAP method call."""
    JMAP_INVALID_ARGUMENTS = "jmap.invalid-arguments"
    """Invalid JMAP arguments."""
    JMAP_REQUEST_TOO_LARGE = "jmap.request-too-large"
    """JMAP request too large."""
    JMAP_UNSUPPORTED_FILTER = "jmap.unsupported-filter"
    """Unsupported JMAP filter."""
    JMAP_UNSUPPORTED_SORT = "jmap.unsupported-sort"
    """Unsupported JMAP sort."""
    JMAP_UNKNOWN_METHOD = "jmap.unknown-method"
    """Unknown JMAP method."""
    JMAP_FORBIDDEN = "jmap.forbidden"
    """JMAP operation forbidden."""
    JMAP_NOT_JSON = "jmap.not-json"
    """JMAP request is not JSON."""
    JMAP_NOT_REQUEST = "jmap.not-request"
    """JMAP input is not a request."""
    JMAP_WEBSOCKET_START = "jmap.websocket-start"
    """JMAP WebSocket connection started."""
    JMAP_WEBSOCKET_ERROR = "jmap.websocket-error"
    """JMAP WebSocket error."""
    LIMIT_SIZE_REQUEST = "limit.size-request"
    """Request size limit reached."""
    LIMIT_SIZE_UPLOAD = "limit.size-upload"
    """Upload size limit reached."""
    LIMIT_CALLS_IN = "limit.calls-in"
    """Incoming calls limit reached."""
    LIMIT_CONCURRENT_REQUEST = "limit.concurrent-request"
    """Concurrent request limit reached."""
    LIMIT_CONCURRENT_UPLOAD = "limit.concurrent-upload"
    """Concurrent upload limit reached."""
    LIMIT_CONCURRENT_CONNECTION = "limit.concurrent-connection"
    """Concurrent connection limit reached."""
    LIMIT_QUOTA = "limit.quota"
    """Quota limit reached."""
    LIMIT_BLOB_QUOTA = "limit.blob-quota"
    """Blob quota limit reached."""
    LIMIT_TENANT_QUOTA = "limit.tenant-quota"
    """Tenant quota limit reached."""
    LIMIT_TOO_MANY_REQUESTS = "limit.too-many-requests"
    """Too many requests."""
    LIMIT_MEMORY_BUDGET = "limit.memory-budget"
    """Memory budget exceeded."""
    MAIL_AUTH_PARSE_ERROR = "mail-auth.parse-error"
    """Mail authentication parse error."""
    MAIL_AUTH_MISSING_PARAMETERS = "mail-auth.missing-parameters"
    """Missing mail authentication parameters."""
    MAIL_AUTH_NO_HEADERS_FOUND = "mail-auth.no-headers-found"
    """No headers found in message."""
    MAIL_AUTH_CRYPTO = "mail-auth.crypto"
    """Crypto error during mail authentication."""
    MAIL_AUTH_IO = "mail-auth.io"
    """I/O error during mail authentication."""
    MAIL_AUTH_BASE64 = "mail-auth.base64"
    """Base64 error during mail authentication."""
    MAIL_AUTH_DNS_ERROR = "mail-auth.dns-error"
    """DNS error."""
    MAIL_AUTH_DNS_RECORD_NOT_FOUND = "mail-auth.dns-record-not-found"
    """DNS record not found."""
    MAIL_AUTH_DNS_INVALID_RECORD_TYPE = "mail-auth.dns-invalid-record-type"
    """Invalid DNS record type."""
    MAIL_AUTH_POLICY_NOT_ALIGNED = "mail-auth.policy-not-aligned"
    """Policy not aligned."""
    MANAGE_SIEVE_CONNECTION_START = "manage-sieve.connection-start"
    """ManageSieve connection started."""
    MANAGE_SIEVE_CONNECTION_END = "manage-sieve.connection-end"
    """ManageSieve connection ended."""
    MESSAGE_SIZE = "message.size"
    """Received message size."""
    MESSAGE_AUTHENTICATED_SIZE = "message.authenticated-size"
    """Received message size from authenticated users."""
    MESSAGE_INGEST_TIME = "message-ingest.time"
    """Message ingestion time."""
    MESSAGE_INGEST_HAM = "message-ingest.ham"
    """Message ingested."""
    MESSAGE_INGEST_SPAM = "message-ingest.spam"
    """Possible spam message ingested."""
    MESSAGE_INGEST_IMAP_APPEND = "message-ingest.imap-append"
    """Message appended via IMAP."""
    MESSAGE_INGEST_JMAP_APPEND = "message-ingest.jmap-append"
    """Message appended via JMAP."""
    MESSAGE_INGEST_DUPLICATE = "message-ingest.duplicate"
    """Skipping duplicate message."""
    MESSAGE_INGEST_ERROR = "message-ingest.error"
    """Message ingestion error."""
    MILTER_ACTION_ACCEPT = "milter.action-accept"
    """Milter action: Accept."""
    MILTER_ACTION_DISCARD = "milter.action-discard"
    """Milter action: Discard."""
    MILTER_ACTION_REJECT = "milter.action-reject"
    """Milter action: Reject."""
    MILTER_ACTION_TEMP_FAIL = "milter.action-temp-fail"
    """Milter action: Temporary failure."""
    MILTER_ACTION_REPLY_CODE = "milter.action-reply-code"
    """Milter action: Reply code."""
    MILTER_ACTION_CONNECTION_FAILURE = "milter.action-connection-failure"
    """Milter action: Connection failure."""
    MILTER_ACTION_SHUTDOWN = "milter.action-shutdown"
    """Milter action: Shutdown."""
    MTA_HOOK_ACTION_ACCEPT = "mta-hook.action-accept"
    """MTA hook action: Accept."""
    MTA_HOOK_ACTION_DISCARD = "mta-hook.action-discard"
    """MTA hook action: Discard."""
    MTA_HOOK_ACTION_REJECT = "mta-hook.action-reject"
    """MTA hook action: Reject."""
    MTA_HOOK_ACTION_QUARANTINE = "mta-hook.action-quarantine"
    """MTA hook action: Quarantine."""
    MTA_HOOK_ERROR = "mta-hook.error"
    """MTA hook error."""
    MTA_STS_AUTHORIZED = "mta-sts.authorized"
    """Host authorized by MTA-STS policy."""
    MTA_STS_NOT_AUTHORIZED = "mta-sts.not-authorized"
    """Host not authorized by MTA-STS policy."""
    MTA_STS_INVALID_POLICY = "mta-sts.invalid-policy"
    """Invalid MTA-STS policy."""
    NETWORK_TIMEOUT = "network.timeout"
    """Network timeout."""
    OUTGOING_REPORT_SIZE = "outgoing-report.size"
    """Outgoing report size."""
    OUTGOING_REPORT_SPF_REPORT = "outgoing-report.spf-report"
    """SPF report sent."""
    OUTGOING_REPORT_SPF_RATE_LIMITED = "outgoing-report.spf-rate-limited"
    """SPF report rate limited."""
    OUTGOING_REPORT_DKIM_REPORT = "outgoing-report.dkim-report"
    """DKIM report sent."""
    OUTGOING_REPORT_DKIM_RATE_LIMITED = "outgoing-report.dkim-rate-limited"
    """DKIM report rate limited."""
    OUTGOING_REPORT_DMARC_REPORT = "outgoing-report.dmarc-report"
    """DMARC report sent."""
    OUTGOING_REPORT_DMARC_RATE_LIMITED = "outgoing-report.dmarc-rate-limited"
    """DMARC report rate limited."""
    OUTGOING_REPORT_DMARC_AGGREGATE_REPORT = "outgoing-report.dmarc-aggregate-report"
    """DMARC aggregate is being prepared."""
    OUTGOING_REPORT_TLS_AGGREGATE = "outgoing-report.tls-aggregate"
    """TLS aggregate report is being prepared."""
    OUTGOING_REPORT_HTTP_SUBMISSION = "outgoing-report.http-submission"
    """Report submitted via HTTP."""
    OUTGOING_REPORT_UNAUTHORIZED_REPORTING_ADDRESS = (
        "outgoing-report.unauthorized-reporting-address"
    )
    """Unauthorized reporting address."""
    OUTGOING_REPORT_REPORTING_ADDRESS_VALIDATION_ERROR = (
        "outgoing-report.reporting-address-validation-error"
    )
    """Error validating reporting address."""
    OUTGOING_REPORT_NOT_FOUND = "outgoing-report.not-found"
    """Report not found."""
    OUTGOING_REPORT_SUBMISSION_ERROR = "outgoing-report.submission-error"
    """Error submitting report."""
    OUTGOING_REPORT_NO_RECIPIENTS_FOUND = "outgoing-report.no-recipients-found"
    """No recipients found for report."""
    POP3_REQUEST_TIME = "pop3.request-time"
    """POP3 connection duration."""
    POP3_ACTIVE_CONNECTIONS = "pop3.active-connections"
    """Active POP3 connections."""
    POP3_CONNECTION_START = "pop3.connection-start"
    """POP3 connection started."""
    POP3_CONNECTION_END = "pop3.connection-end"
    """POP3 connection ended."""
    PUSH_SUBSCRIPTION_SUCCESS = "push-subscription.success"
    """Push subscription successful."""
    PUSH_SUBSCRIPTION_ERROR = "push-subscription.error"
    """Push subscription error."""
    PUSH_SUBSCRIPTION_NOT_FOUND = "push-subscription.not-found"
    """Push subscription not found."""
    QUEUE_COUNT = "queue.count"
    """Total number of messages in the queue."""
    QUEUE_MESSAGE_QUEUED = "queue.message-queued"
    """Queued message for delivery."""
    QUEUE_AUTHENTICATED_MESSAGE_QUEUED = "queue.authenticated-message-queued"
    """Queued message submission for delivery."""
    QUEUE_REPORT_QUEUED = "queue.report-queued"
    """Queued report for delivery."""
    QUEUE_DSN_QUEUED = "queue.dsn-queued"
    """Queued DSN for delivery."""
    QUEUE_AUTOGENERATED_QUEUED = "queue.autogenerated-queued"
    """Queued autogenerated message for delivery."""
    QUEUE_RESCHEDULED = "queue.rescheduled"
    """Message rescheduled for delivery."""
    QUEUE_BLOB_NOT_FOUND = "queue.blob-not-found"
    """Message blob not found."""
    QUEUE_RATE_LIMIT_EXCEEDED = "queue.rate-limit-exceeded"
    """Rate limit exceeded."""
    QUEUE_CONCURRENCY_LIMIT_EXCEEDED = "queue.concurrency-limit-exceeded"
    """Concurrency limit exceeded."""
    QUEUE_QUOTA_EXCEEDED = "queue.quota-exceeded"
    """Quota exceeded."""
    QUEUE_BACK_PRESSURE = "queue.back-pressure"
    """Queue backpressure detected."""
    RESOURCE_NOT_FOUND = "resource.not-found"
    """Resource not found."""
    RESOURCE_BAD_PARAMETERS = "resource.bad-parameters"
    """Bad resource parameters."""
    RESOURCE_ERROR = "resource.error"
    """Resource error."""
    SEARCH_INDEX_INDEX_TIME = "search-index.index-time"
    """Time to build and write one batch of documents to the full-text index."""
    SEARCH_INDEX_PENDING_EMAIL = "search-index.pending-email"
    """E-mail messages waiting to be indexed."""
    SEARCH_INDEX_PENDING_CALENDAR = "search-index.pending-calendar"
    """Calendar events waiting to be indexed."""
    SEARCH_INDEX_PENDING_CONTACTS = "search-index.pending-contacts"
    """Contacts waiting to be indexed."""
    SEARCH_INDEX_PENDING_FILE = "search-index.pending-file"
    """Files waiting to be indexed."""
    SEARCH_INDEX_PENDING_TRACING = "search-index.pending-tracing"
    """Traces waiting to be indexed."""
    SEARCH_INDEX_PARTITION_RETRY = "search-index.partition-retry"
    """Index partition will be retried."""
    SEARCH_INDEX_BATCH_INDEXED = "search-index.batch-indexed"
    """Search index batch written."""
    SEARCH_INDEX_DOCUMENT_TRUNCATED = "search-index.document-truncated"
    """Search document truncated."""
    SECURITY_AUTHENTICATION_BAN = "security.authentication-ban"
    """Banned due to authentication errors."""
    SECURITY_ABUSE_BAN = "security.abuse-ban"
    """Banned due to abuse."""
    SECURITY_SCAN_BAN = "security.scan-ban"
    """Banned due to scan."""
    SECURITY_LOITER_BAN = "security.loiter-ban"
    """Banned due to loitering."""
    SECURITY_IP_BLOCKED = "security.ip-blocked"
    """Blocked IP address."""
    SECURITY_UNAUTHORIZED = "security.unauthorized"
    """Unauthorized access."""
    SERVER_MEMORY = "server.memory"
    """Server memory usage."""
    SERVER_BUFFERED_MEMORY_SMTP = "server.buffered-memory-smtp"
    """Memory reserved for buffering inbound SMTP messages."""
    SERVER_BUFFERED_MEMORY_READ = "server.buffered-memory-read"
    """Memory reserved for blobs read from the blob store."""
    SERVER_THREAD_ERROR = "server.thread-error"
    """Server thread error."""
    SIEVE_REQUEST_TIME = "sieve.request-time"
    """ManageSieve connection duration."""
    SIEVE_ACTIVE_CONNECTIONS = "sieve.active-connections"
    """Active ManageSieve connections."""
    SIEVE_ACTION_ACCEPT = "sieve.action-accept"
    """Sieve action: Accept."""
    SIEVE_ACTION_ACCEPT_REPLACE = "sieve.action-accept-replace"
    """Sieve action: Accept and replace."""
    SIEVE_ACTION_DISCARD = "sieve.action-discard"
    """Sieve action: Discard."""
    SIEVE_ACTION_REJECT = "sieve.action-reject"
    """Sieve action: Reject."""
    SIEVE_SEND_MESSAGE = "sieve.send-message"
    """Sieve sending message."""
    SIEVE_MESSAGE_TOO_LARGE = "sieve.message-too-large"
    """Sieve message too large."""
    SIEVE_RUNTIME_ERROR = "sieve.runtime-error"
    """Sieve runtime error."""
    SIEVE_UNEXPECTED_ERROR = "sieve.unexpected-error"
    """Unexpected Sieve error."""
    SIEVE_NOT_SUPPORTED = "sieve.not-supported"
    """Sieve action not supported."""
    SIEVE_QUOTA_EXCEEDED = "sieve.quota-exceeded"
    """Sieve quota exceeded."""
    SMTP_REQUEST_TIME = "smtp.request-time"
    """SMTP connection duration."""
    SMTP_ACTIVE_CONNECTIONS = "smtp.active-connections"
    """Active SMTP connections."""
    SMTP_CONNECTION_START = "smtp.connection-start"
    """SMTP connection started."""
    SMTP_CONNECTION_END = "smtp.connection-end"
    """SMTP connection ended."""
    SMTP_ERROR = "smtp.error"
    """SMTP error occurred."""
    SMTP_CONCURRENCY_LIMIT_EXCEEDED = "smtp.concurrency-limit-exceeded"
    """Concurrency limit exceeded."""
    SMTP_TRANSFER_LIMIT_EXCEEDED = "smtp.transfer-limit-exceeded"
    """Transfer limit exceeded."""
    SMTP_RATE_LIMIT_EXCEEDED = "smtp.rate-limit-exceeded"
    """Rate limit exceeded."""
    SMTP_TIME_LIMIT_EXCEEDED = "smtp.time-limit-exceeded"
    """Time limit exceeded."""
    SMTP_MESSAGE_PARSE_FAILED = "smtp.message-parse-failed"
    """Message parsing failed."""
    SMTP_MESSAGE_TOO_LARGE = "smtp.message-too-large"
    """Message too large."""
    SMTP_LOOP_DETECTED = "smtp.loop-detected"
    """Mail loop detected."""
    SMTP_MULTIPLE_FROM_DOMAINS = "smtp.multiple-from-domains"
    """Multiple From domains."""
    SMTP_DKIM_PASS = "smtp.dkim-pass"
    """DKIM verification passed."""
    SMTP_DKIM_FAIL = "smtp.dkim-fail"
    """DKIM verification failed."""
    SMTP_DKIM2_PASS = "smtp.dkim2-pass"
    """DKIM2 verification passed."""
    SMTP_DKIM2_FAIL = "smtp.dkim2-fail"
    """DKIM2 verification failed."""
    SMTP_DKIM2_DSN_REJECTED = "smtp.dkim2-dsn-rejected"
    """DKIM2 DSN rejected."""
    SMTP_ARC_PASS = "smtp.arc-pass"
    """ARC verification passed."""
    SMTP_ARC_FAIL = "smtp.arc-fail"
    """ARC verification failed."""
    SMTP_SPF_EHLO_PASS = "smtp.spf-ehlo-pass"
    """SPF EHLO check passed."""
    SMTP_SPF_EHLO_FAIL = "smtp.spf-ehlo-fail"
    """SPF EHLO check failed."""
    SMTP_SPF_FROM_PASS = "smtp.spf-from-pass"
    """SPF From check passed."""
    SMTP_SPF_FROM_FAIL = "smtp.spf-from-fail"
    """SPF From check failed."""
    SMTP_DMARC_PASS = "smtp.dmarc-pass"
    """DMARC check passed."""
    SMTP_DMARC_FAIL = "smtp.dmarc-fail"
    """DMARC check failed."""
    SMTP_IPREV_PASS = "smtp.iprev-pass"
    """IPREV check passed."""
    SMTP_IPREV_FAIL = "smtp.iprev-fail"
    """IPREV check failed."""
    SMTP_TOO_MANY_MESSAGES = "smtp.too-many-messages"
    """Too many messages."""
    SMTP_INVALID_EHLO = "smtp.invalid-ehlo"
    """Invalid EHLO command."""
    SMTP_DID_NOT_SAY_EHLO = "smtp.did-not-say-ehlo"
    """Client did not say EHLO."""
    SMTP_MAIL_FROM_UNAUTHENTICATED = "smtp.mail-from-unauthenticated"
    """MAIL FROM without authentication."""
    SMTP_MAIL_FROM_UNAUTHORIZED = "smtp.mail-from-unauthorized"
    """MAIL FROM unauthorized."""
    SMTP_MAIL_FROM_MISSING = "smtp.mail-from-missing"
    """MAIL FROM address missing."""
    SMTP_MULTIPLE_MAIL_FROM = "smtp.multiple-mail-from"
    """Multiple MAIL FROM commands."""
    SMTP_MAILBOX_DOES_NOT_EXIST = "smtp.mailbox-does-not-exist"
    """Mailbox does not exist."""
    SMTP_RELAY_NOT_ALLOWED = "smtp.relay-not-allowed"
    """Relay not allowed."""
    SMTP_RCPT_TO_DUPLICATE = "smtp.rcpt-to-duplicate"
    """Duplicate RCPT TO."""
    SMTP_RCPT_TO_MISSING = "smtp.rcpt-to-missing"
    """RCPT TO address missing."""
    SMTP_TOO_MANY_RECIPIENTS = "smtp.too-many-recipients"
    """Too many recipients."""
    SMTP_TOO_MANY_INVALID_RCPT = "smtp.too-many-invalid-rcpt"
    """Too many invalid recipients."""
    SMTP_AUTH_MECHANISM_NOT_SUPPORTED = "smtp.auth-mechanism-not-supported"
    """Auth mechanism not supported."""
    SMTP_AUTH_EXCHANGE_TOO_LONG = "smtp.auth-exchange-too-long"
    """Auth exchange too long."""
    SMTP_COMMAND_NOT_IMPLEMENTED = "smtp.command-not-implemented"
    """Command not implemented."""
    SMTP_INVALID_COMMAND = "smtp.invalid-command"
    """Invalid command."""
    SMTP_SYNTAX_ERROR = "smtp.syntax-error"
    """Syntax error."""
    SMTP_REQUEST_TOO_LARGE = "smtp.request-too-large"
    """Request too large."""
    SPAM_PYZOR_ERROR = "spam.pyzor-error"
    """Pyzor error."""
    SPAM_DNSBL_ERROR = "spam.dnsbl-error"
    """Error querying DNSBL."""
    SPAM_TRAIN_COMPLETED = "spam.train-completed"
    """Spam classifier training completed."""
    SPAM_TRAIN_SAMPLE_ADDED = "spam.train-sample-added"
    """New training sample added."""
    SPAM_CLASSIFY = "spam.classify"
    """Classifying message for spam."""
    SPAM_MODEL_NOT_READY = "spam.model-not-ready"
    """Spam classifier model not ready."""
    SPF_PASS = "spf.pass"
    """SPF check passed."""
    SPF_FAIL = "spf.fail"
    """SPF check failed."""
    SPF_SOFT_FAIL = "spf.soft-fail"
    """SPF soft fail."""
    SPF_NEUTRAL = "spf.neutral"
    """SPF neutral result."""
    SPF_TEMP_ERROR = "spf.temp-error"
    """SPF temporary error."""
    SPF_PERM_ERROR = "spf.perm-error"
    """SPF permanent error."""
    SPF_NONE = "spf.none"
    """No SPF record."""
    STORE_DATA_READ_TIME = "store.data-read-time"
    """Data store read time."""
    STORE_DATA_WRITE_TIME = "store.data-write-time"
    """Data store write time."""
    STORE_BLOB_READ_TIME = "store.blob-read-time"
    """Blob store read time."""
    STORE_BLOB_WRITE_TIME = "store.blob-write-time"
    """Blob store write time."""
    STORE_ASSERT_VALUE_FAILED = "store.assert-value-failed"
    """Another process modified the record."""
    STORE_FOUNDATIONDB_ERROR = "store.foundationdb-error"
    """FoundationDB error."""
    STORE_MYSQL_ERROR = "store.mysql-error"
    """MySQL error."""
    STORE_POSTGRESQL_ERROR = "store.postgresql-error"
    """PostgreSQL error."""
    STORE_ROCKSDB_ERROR = "store.rocksdb-error"
    """RocksDB error."""
    STORE_SQLITE_ERROR = "store.sqlite-error"
    """SQLite error."""
    STORE_LDAP_ERROR = "store.ldap-error"
    """LDAP error."""
    STORE_ELASTICSEARCH_ERROR = "store.elasticsearch-error"
    """ElasticSearch error."""
    STORE_REDIS_ERROR = "store.redis-error"
    """Redis error."""
    STORE_S3_ERROR = "store.s3-error"
    """S3 error."""
    STORE_AZURE_ERROR = "store.azure-error"
    """Azure error."""
    STORE_FILESYSTEM_ERROR = "store.filesystem-error"
    """Filesystem error."""
    STORE_POOL_ERROR = "store.pool-error"
    """Connection pool error."""
    STORE_DATA_CORRUPTION = "store.data-corruption"
    """Data corruption detected."""
    STORE_DECOMPRESS_ERROR = "store.decompress-error"
    """Decompression error."""
    STORE_DECRYPT_ERROR = "store.decrypt-error"
    """Decryption error."""
    STORE_DESERIALIZE_ERROR = "store.deserialize-error"
    """Deserialization error."""
    STORE_NOT_FOUND = "store.not-found"
    """Record not found in database."""
    STORE_NOT_CONFIGURED = "store.not-configured"
    """Store not configured."""
    STORE_NOT_SUPPORTED = "store.not-supported"
    """Operation not supported by store."""
    STORE_UNEXPECTED_ERROR = "store.unexpected-error"
    """Unexpected store error."""
    STORE_CRYPTO_ERROR = "store.crypto-error"
    """Store crypto error."""
    STORE_HTTP_STORE_ERROR = "store.http-store-error"
    """Error updating HTTP store."""
    STORE_BLOB_MISSING_MARKER = "store.blob-missing-marker"
    """Blob missing marker."""
    STORE_DATA_WRITE = "store.data-write"
    """Write batch operation."""
    STORE_DATA_ITERATE = "store.data-iterate"
    """Data store iteration operation."""
    STORE_BLOB_READ = "store.blob-read"
    """Blob read operation."""
    STORE_BLOB_WRITE = "store.blob-write"
    """Blob write operation."""
    STORE_BLOB_DELETE = "store.blob-delete"
    """Blob delete operation."""
    STORE_BLOB_MIRROR_DOWN = "store.blob-mirror-down"
    """Mirrored blob store side down."""
    STORE_BLOB_MIRROR_TIMEOUT = "store.blob-mirror-timeout"
    """Mirrored blob store side timed out."""
    STORE_BLOB_MIRROR_LOST = "store.blob-mirror-lost"
    """Blob missing from both mirror sides."""
    TASK_MANAGER_PENDING = "task-manager.pending"
    """Tasks queued in the task manager."""
    TASK_MANAGER_DUE = "task-manager.due"
    """Tasks due for execution that have not run yet."""
    TASK_MANAGER_TASK_FAILED = "task-manager.task-failed"
    """Task failed permanently."""
    TASK_MANAGER_TASK_RETRY = "task-manager.task-retry"
    """Task will be retried."""
    TASK_MANAGER_TASK_STALLED = "task-manager.task-stalled"
    """Task stalled."""
    TASK_MANAGER_TASK_EXPIRED = "task-manager.task-expired"
    """Task expired."""
    TASK_MANAGER_BLOB_NOT_FOUND = "task-manager.blob-not-found"
    """Blob not found for task."""
    TASK_MANAGER_METADATA_NOT_FOUND = "task-manager.metadata-not-found"
    """Metadata not found for task."""
    TELEMETRY_ALERT_EVENT = "telemetry.alert-event"
    """Alert event triggered."""
    TELEMETRY_ALERT_MESSAGE = "telemetry.alert-message"
    """Alert message sent."""
    TELEMETRY_LOG_ERROR = "telemetry.log-error"
    """Log collector error."""
    TELEMETRY_WEBHOOK_ERROR = "telemetry.webhook-error"
    """Webhook collector error."""
    TELEMETRY_OTEL_EXPORTER_ERROR = "telemetry.otel-exporter-error"
    """OpenTelemetry exporter error."""
    TELEMETRY_OTEL_METRICS_EXPORTER_ERROR = "telemetry.otel-metrics-exporter-error"
    """OpenTelemetry metrics exporter error."""
    TELEMETRY_PROMETHEUS_EXPORTER_ERROR = "telemetry.prometheus-exporter-error"
    """Prometheus exporter error."""
    TELEMETRY_JOURNAL_ERROR = "telemetry.journal-error"
    """Journal collector error."""
    TELEMETRY_EVENTS_DROPPED = "telemetry.events-dropped"
    """Telemetry events dropped."""
    TLS_HANDSHAKE_ERROR = "tls.handshake-error"
    """TLS handshake error."""
    USER_COUNT = "user.count"
    """Total number of users."""


class MtaStage(StrEnum):
    CONNECT = "connect"
    """Connect."""
    EHLO = "ehlo"
    """EHLO."""
    AUTH = "auth"
    """AUTH."""
    MAIL = "mail"
    """MAIL FROM."""
    RCPT = "rcpt"
    """RCPT TO."""
    DATA = "data"
    """DATA."""


class OAuthScope(StrEnum):
    MAIL = "mail"
    """Mail (IMAP, POP3, SMTP submission, ManageSieve, JMAP Mail)."""
    CONTACTS = "contacts"
    """Contacts (CardDAV, JMAP Contacts)."""
    CALENDARS = "calendars"
    """Calendars (CalDAV, JMAP Calendars)."""
    FILES = "files"
    """Files (WebDAV, JMAP File Storage)."""
    FULL = "full"
    """
    Full access (everything the account is allowed to do, including administration).
    """
    SECURITY = "security"
    """
    Security (password, two-factor authentication, app passwords, API keys, connected
    applications).
    """
    SETTINGS = "settings"
    """Settings (account settings, encryption, public keys, masked addresses)."""


class OidcIntrospectionAuth(StrEnum):
    CLIENT_SECRET_BASIC = "clientSecretBasic"
    """HTTP Basic (client_secret_basic)."""
    CLIENT_SECRET_POST = "clientSecretPost"
    """Form parameters (client_secret_post)."""
    NONE = "none"
    """No authentication."""


class OidcOpaqueTokenValidation(StrEnum):
    NONE = "none"
    """Disabled."""
    USER_INFO = "userInfo"
    """UserInfo endpoint (no audience or scope checks)."""
    INTROSPECTION = "introspection"
    """Token introspection (RFC 7662)."""


class OidcUnscopedTokenPolicy(StrEnum):
    REJECT = "reject"
    """Reject."""
    INTEROPERABLE = "interoperable"
    """Interoperable services only."""
    FULL = "full"
    """Full access (unsafe)."""


class OvhEndpoint(StrEnum):
    OVH_EU = "ovh-eu"
    """OVH EU."""
    OVH_CA = "ovh-ca"
    """OVH CA."""
    KIMSUFI_EU = "kimsufi-eu"
    """Kimsufi EU."""
    KIMSUFI_CA = "kimsufi-ca"
    """Kimsufi CA."""
    SOYOUSTART_EU = "soyoustart-eu"
    """Soyoustart EU."""
    SOYOUSTART_CA = "soyoustart-ca"
    """Soyoustart CA."""


class Permission(StrEnum):
    AUTHENTICATE = "authenticate"
    """Sign in to the server."""
    AUTHENTICATE_WITH_ALIAS = "authenticateWithAlias"
    """Sign in using email alias addresses."""
    INTERACT_AI = "interactAi"
    """Interact with AI models."""
    IMPERSONATE = "impersonate"
    """Act on behalf of another user."""
    UNLIMITED_REQUESTS = "unlimitedRequests"
    """Bypass request rate limits."""
    UNLIMITED_UPLOADS = "unlimitedUploads"
    """Bypass upload size and rate limits."""
    FETCH_ANY_BLOB = "fetchAnyBlob"
    """Retrieve arbitrary blobs, even those not owned by the account."""
    EMAIL_SEND = "emailSend"
    """Email: Send emails."""
    EMAIL_RECEIVE = "emailReceive"
    """Email: Receive emails."""
    CALENDAR_ALARMS_SEND = "calendarAlarmsSend"
    """Calendar: Send calendar alarm notifications via email."""
    CALENDAR_SCHEDULING_SEND = "calendarSchedulingSend"
    """Calendar: Send calendar invitations and updates via email."""
    CALENDAR_SCHEDULING_RECEIVE = "calendarSchedulingReceive"
    """Calendar: Process incoming calendar invitations and replies."""
    CALENDAR_BOOKING_PUBLISH = "calendarBookingPublish"
    """
    Calendar: Serve the booking profile and booking pages; without it, no page of the
    account is reachable.
    """
    CALENDAR_BOOKING_MANAGE_TEMPLATES = "calendarBookingManageTemplates"
    """
    Calendar: Create managed booking page templates for other accounts of the tenant.
    """
    CALENDAR_POLL_PUBLIC_LINK = "calendarPollPublicLink"
    """Calendar: Create polls anyone with the link can vote in."""
    CALENDAR_POLL_INVITE = "calendarPollInvite"
    """Calendar: Invite poll participants by email."""
    JMAP_PUSH_SUBSCRIPTION_GET = "jmapPushSubscriptionGet"
    """JMAP: Retrieve push subscription details."""
    JMAP_PUSH_SUBSCRIPTION_CREATE = "jmapPushSubscriptionCreate"
    """JMAP: Create new push subscriptions."""
    JMAP_PUSH_SUBSCRIPTION_UPDATE = "jmapPushSubscriptionUpdate"
    """JMAP: Modify existing push subscriptions."""
    JMAP_PUSH_SUBSCRIPTION_DESTROY = "jmapPushSubscriptionDestroy"
    """JMAP: Remove push subscriptions."""
    JMAP_MAILBOX_GET = "jmapMailboxGet"
    """JMAP: Retrieve mailbox details and properties."""
    JMAP_MAILBOX_CHANGES = "jmapMailboxChanges"
    """JMAP: Track changes to mailboxes since a given state."""
    JMAP_MAILBOX_QUERY = "jmapMailboxQuery"
    """JMAP: Search for mailboxes matching criteria."""
    JMAP_MAILBOX_QUERY_CHANGES = "jmapMailboxQueryChanges"
    """JMAP: Track changes to mailbox query results."""
    JMAP_MAILBOX_CREATE = "jmapMailboxCreate"
    """JMAP: Create new mailboxes."""
    JMAP_MAILBOX_UPDATE = "jmapMailboxUpdate"
    """JMAP: Modify existing mailboxes."""
    JMAP_MAILBOX_DESTROY = "jmapMailboxDestroy"
    """JMAP: Remove mailboxes."""
    JMAP_THREAD_GET = "jmapThreadGet"
    """JMAP: Retrieve email thread details."""
    JMAP_THREAD_CHANGES = "jmapThreadChanges"
    """JMAP: Track changes to threads since a given state."""
    JMAP_EMAIL_GET = "jmapEmailGet"
    """JMAP: Retrieve email details and properties."""
    JMAP_EMAIL_CHANGES = "jmapEmailChanges"
    """JMAP: Track changes to emails since a given state."""
    JMAP_EMAIL_QUERY = "jmapEmailQuery"
    """JMAP: Search for emails matching criteria."""
    JMAP_EMAIL_QUERY_CHANGES = "jmapEmailQueryChanges"
    """JMAP: Track changes to email query results."""
    JMAP_EMAIL_CREATE = "jmapEmailCreate"
    """JMAP: Create new emails."""
    JMAP_EMAIL_UPDATE = "jmapEmailUpdate"
    """JMAP: Modify existing emails."""
    JMAP_EMAIL_DESTROY = "jmapEmailDestroy"
    """JMAP: Remove emails."""
    JMAP_EMAIL_COPY = "jmapEmailCopy"
    """JMAP: Copy emails to another account."""
    JMAP_EMAIL_IMPORT = "jmapEmailImport"
    """JMAP: Import emails from blob data."""
    JMAP_EMAIL_PARSE = "jmapEmailParse"
    """JMAP: Parse raw email data without storing."""
    JMAP_SEARCH_SNIPPET_GET = "jmapSearchSnippetGet"
    """JMAP: Retrieve search result snippets for emails."""
    JMAP_IDENTITY_GET = "jmapIdentityGet"
    """JMAP: Retrieve sender identity details."""
    JMAP_IDENTITY_CHANGES = "jmapIdentityChanges"
    """JMAP: Track changes to identities since a given state."""
    JMAP_IDENTITY_CREATE = "jmapIdentityCreate"
    """JMAP: Create new sender identities."""
    JMAP_IDENTITY_UPDATE = "jmapIdentityUpdate"
    """JMAP: Modify existing sender identities."""
    JMAP_IDENTITY_DESTROY = "jmapIdentityDestroy"
    """JMAP: Remove sender identities."""
    JMAP_EMAIL_SUBMISSION_GET = "jmapEmailSubmissionGet"
    """JMAP: Retrieve email submission details."""
    JMAP_EMAIL_SUBMISSION_CHANGES = "jmapEmailSubmissionChanges"
    """JMAP: Track changes to email submissions since a given state."""
    JMAP_EMAIL_SUBMISSION_QUERY = "jmapEmailSubmissionQuery"
    """JMAP: Search for email submissions matching criteria."""
    JMAP_EMAIL_SUBMISSION_QUERY_CHANGES = "jmapEmailSubmissionQueryChanges"
    """JMAP: Track changes to email submission query results."""
    JMAP_EMAIL_SUBMISSION_CREATE = "jmapEmailSubmissionCreate"
    """JMAP: Create new email submissions for sending."""
    JMAP_EMAIL_SUBMISSION_UPDATE = "jmapEmailSubmissionUpdate"
    """JMAP: Modify existing email submissions."""
    JMAP_EMAIL_SUBMISSION_DESTROY = "jmapEmailSubmissionDestroy"
    """JMAP: Remove email submissions."""
    JMAP_VACATION_RESPONSE_GET = "jmapVacationResponseGet"
    """JMAP: Retrieve vacation response configuration."""
    JMAP_VACATION_RESPONSE_CREATE = "jmapVacationResponseCreate"
    """JMAP: Create vacation response settings."""
    JMAP_VACATION_RESPONSE_UPDATE = "jmapVacationResponseUpdate"
    """JMAP: Modify vacation response settings."""
    JMAP_VACATION_RESPONSE_DESTROY = "jmapVacationResponseDestroy"
    """JMAP: Remove vacation response settings."""
    JMAP_SIEVE_SCRIPT_GET = "jmapSieveScriptGet"
    """JMAP: Retrieve Sieve filter script details."""
    JMAP_SIEVE_SCRIPT_QUERY = "jmapSieveScriptQuery"
    """JMAP: Search for Sieve scripts matching criteria."""
    JMAP_SIEVE_SCRIPT_VALIDATE = "jmapSieveScriptValidate"
    """JMAP: Validate a Sieve script without storing."""
    JMAP_SIEVE_SCRIPT_CREATE = "jmapSieveScriptCreate"
    """JMAP: Create new Sieve filter scripts."""
    JMAP_SIEVE_SCRIPT_UPDATE = "jmapSieveScriptUpdate"
    """JMAP: Modify existing Sieve filter scripts."""
    JMAP_SIEVE_SCRIPT_DESTROY = "jmapSieveScriptDestroy"
    """JMAP: Remove Sieve filter scripts."""
    JMAP_PRINCIPAL_GET = "jmapPrincipalGet"
    """JMAP: Retrieve principal details and properties."""
    JMAP_PRINCIPAL_QUERY = "jmapPrincipalQuery"
    """JMAP: Search for principals matching criteria."""
    JMAP_PRINCIPAL_CHANGES = "jmapPrincipalChanges"
    """JMAP: Track changes to principals since a given state."""
    JMAP_PRINCIPAL_QUERY_CHANGES = "jmapPrincipalQueryChanges"
    """JMAP: Track changes to principal query results."""
    JMAP_PRINCIPAL_GET_AVAILABILITY = "jmapPrincipalGetAvailability"
    """JMAP: Query availability information for principals."""
    JMAP_QUOTA_GET = "jmapQuotaGet"
    """JMAP: Retrieve quota usage and limits."""
    JMAP_QUOTA_CHANGES = "jmapQuotaChanges"
    """JMAP: Track changes to quotas since a given state."""
    JMAP_QUOTA_QUERY = "jmapQuotaQuery"
    """JMAP: Search for quotas matching criteria."""
    JMAP_QUOTA_QUERY_CHANGES = "jmapQuotaQueryChanges"
    """JMAP: Track changes to quota query results."""
    JMAP_BLOB_GET = "jmapBlobGet"
    """JMAP: Download blob data."""
    JMAP_BLOB_COPY = "jmapBlobCopy"
    """JMAP: Copy blobs to another account."""
    JMAP_BLOB_LOOKUP = "jmapBlobLookup"
    """JMAP: Look up blob usage across data types."""
    JMAP_BLOB_UPLOAD = "jmapBlobUpload"
    """JMAP: Upload new blob data."""
    JMAP_ADDRESS_BOOK_GET = "jmapAddressBookGet"
    """JMAP: Retrieve address book details and properties."""
    JMAP_ADDRESS_BOOK_CHANGES = "jmapAddressBookChanges"
    """JMAP: Track changes to address books since a given state."""
    JMAP_ADDRESS_BOOK_CREATE = "jmapAddressBookCreate"
    """JMAP: Create new address books."""
    JMAP_ADDRESS_BOOK_UPDATE = "jmapAddressBookUpdate"
    """JMAP: Modify existing address books."""
    JMAP_ADDRESS_BOOK_DESTROY = "jmapAddressBookDestroy"
    """JMAP: Remove address books."""
    JMAP_CONTACT_CARD_GET = "jmapContactCardGet"
    """JMAP: Retrieve contact card details."""
    JMAP_CONTACT_CARD_CHANGES = "jmapContactCardChanges"
    """JMAP: Track changes to contact cards since a given state."""
    JMAP_CONTACT_CARD_QUERY = "jmapContactCardQuery"
    """JMAP: Search for contact cards matching criteria."""
    JMAP_CONTACT_CARD_QUERY_CHANGES = "jmapContactCardQueryChanges"
    """JMAP: Track changes to contact card query results."""
    JMAP_CONTACT_CARD_CREATE = "jmapContactCardCreate"
    """JMAP: Create new contact cards."""
    JMAP_CONTACT_CARD_UPDATE = "jmapContactCardUpdate"
    """JMAP: Modify existing contact cards."""
    JMAP_CONTACT_CARD_DESTROY = "jmapContactCardDestroy"
    """JMAP: Remove contact cards."""
    JMAP_CONTACT_CARD_COPY = "jmapContactCardCopy"
    """JMAP: Copy contact cards to another account."""
    JMAP_CONTACT_CARD_PARSE = "jmapContactCardParse"
    """JMAP: Parse raw contact card data without storing."""
    JMAP_FILE_NODE_GET = "jmapFileNodeGet"
    """JMAP: Retrieve file node details and properties."""
    JMAP_FILE_NODE_CHANGES = "jmapFileNodeChanges"
    """JMAP: Track changes to file nodes since a given state."""
    JMAP_FILE_NODE_QUERY = "jmapFileNodeQuery"
    """JMAP: Search for file nodes matching criteria."""
    JMAP_FILE_NODE_QUERY_CHANGES = "jmapFileNodeQueryChanges"
    """JMAP: Track changes to file node query results."""
    JMAP_FILE_NODE_CREATE = "jmapFileNodeCreate"
    """JMAP: Create new file nodes."""
    JMAP_FILE_NODE_UPDATE = "jmapFileNodeUpdate"
    """JMAP: Modify existing file nodes."""
    JMAP_FILE_NODE_DESTROY = "jmapFileNodeDestroy"
    """JMAP: Remove file nodes."""
    JMAP_FILE_NODE_COPY = "jmapFileNodeCopy"
    """JMAP: Copy file nodes to another account."""
    JMAP_SHARE_NOTIFICATION_GET = "jmapShareNotificationGet"
    """JMAP: Retrieve share notification details."""
    JMAP_SHARE_NOTIFICATION_CHANGES = "jmapShareNotificationChanges"
    """JMAP: Track changes to share notifications since a given state."""
    JMAP_SHARE_NOTIFICATION_QUERY = "jmapShareNotificationQuery"
    """JMAP: Search for share notifications matching criteria."""
    JMAP_SHARE_NOTIFICATION_QUERY_CHANGES = "jmapShareNotificationQueryChanges"
    """JMAP: Track changes to share notification query results."""
    JMAP_SHARE_NOTIFICATION_CREATE = "jmapShareNotificationCreate"
    """JMAP: Create new share notifications."""
    JMAP_SHARE_NOTIFICATION_UPDATE = "jmapShareNotificationUpdate"
    """JMAP: Modify existing share notifications."""
    JMAP_SHARE_NOTIFICATION_DESTROY = "jmapShareNotificationDestroy"
    """JMAP: Remove share notifications."""
    JMAP_CALENDAR_GET = "jmapCalendarGet"
    """JMAP: Retrieve calendar details and properties."""
    JMAP_CALENDAR_CHANGES = "jmapCalendarChanges"
    """JMAP: Track changes to calendars since a given state."""
    JMAP_CALENDAR_CREATE = "jmapCalendarCreate"
    """JMAP: Create new calendars."""
    JMAP_CALENDAR_UPDATE = "jmapCalendarUpdate"
    """JMAP: Modify existing calendars."""
    JMAP_CALENDAR_DESTROY = "jmapCalendarDestroy"
    """JMAP: Remove calendars."""
    JMAP_CALENDAR_EVENT_GET = "jmapCalendarEventGet"
    """JMAP: Retrieve calendar event details."""
    JMAP_CALENDAR_EVENT_CHANGES = "jmapCalendarEventChanges"
    """JMAP: Track changes to calendar events since a given state."""
    JMAP_CALENDAR_EVENT_QUERY = "jmapCalendarEventQuery"
    """JMAP: Search for calendar events matching criteria."""
    JMAP_CALENDAR_EVENT_QUERY_CHANGES = "jmapCalendarEventQueryChanges"
    """JMAP: Track changes to calendar event query results."""
    JMAP_CALENDAR_EVENT_CREATE = "jmapCalendarEventCreate"
    """JMAP: Create new calendar events."""
    JMAP_CALENDAR_EVENT_UPDATE = "jmapCalendarEventUpdate"
    """JMAP: Modify existing calendar events."""
    JMAP_CALENDAR_EVENT_DESTROY = "jmapCalendarEventDestroy"
    """JMAP: Remove calendar events."""
    JMAP_CALENDAR_EVENT_COPY = "jmapCalendarEventCopy"
    """JMAP: Copy calendar events to another account."""
    JMAP_CALENDAR_EVENT_PARSE = "jmapCalendarEventParse"
    """JMAP: Parse raw calendar event data without storing."""
    JMAP_CALENDAR_EVENT_NOTIFICATION_GET = "jmapCalendarEventNotificationGet"
    """JMAP: Retrieve calendar event notification details."""
    JMAP_CALENDAR_EVENT_NOTIFICATION_CHANGES = "jmapCalendarEventNotificationChanges"
    """JMAP: Track changes to calendar event notifications since a given state."""
    JMAP_CALENDAR_EVENT_NOTIFICATION_QUERY = "jmapCalendarEventNotificationQuery"
    """JMAP: Search for calendar event notifications matching criteria."""
    JMAP_CALENDAR_EVENT_NOTIFICATION_QUERY_CHANGES = (
        "jmapCalendarEventNotificationQueryChanges"
    )
    """JMAP: Track changes to calendar event notification query results."""
    JMAP_CALENDAR_EVENT_NOTIFICATION_CREATE = "jmapCalendarEventNotificationCreate"
    """JMAP: Create new calendar event notifications."""
    JMAP_CALENDAR_EVENT_NOTIFICATION_UPDATE = "jmapCalendarEventNotificationUpdate"
    """JMAP: Modify existing calendar event notifications."""
    JMAP_CALENDAR_EVENT_NOTIFICATION_DESTROY = "jmapCalendarEventNotificationDestroy"
    """JMAP: Remove calendar event notifications."""
    JMAP_PARTICIPANT_IDENTITY_GET = "jmapParticipantIdentityGet"
    """JMAP: Retrieve participant identity details."""
    JMAP_PARTICIPANT_IDENTITY_CHANGES = "jmapParticipantIdentityChanges"
    """JMAP: Track changes to participant identities since a given state."""
    JMAP_PARTICIPANT_IDENTITY_CREATE = "jmapParticipantIdentityCreate"
    """JMAP: Create new participant identities."""
    JMAP_PARTICIPANT_IDENTITY_UPDATE = "jmapParticipantIdentityUpdate"
    """JMAP: Modify existing participant identities."""
    JMAP_PARTICIPANT_IDENTITY_DESTROY = "jmapParticipantIdentityDestroy"
    """JMAP: Remove participant identities."""
    JMAP_CORE_ECHO = "jmapCoreEcho"
    """JMAP: Echo back input data for testing."""
    JMAP_METADATA_GET = "jmapMetadataGet"
    """JMAP: Read shared object metadata."""
    JMAP_METADATA_SET = "jmapMetadataSet"
    """JMAP: Modify shared object metadata."""
    JMAP_METADATA_PRIVATE = "jmapMetadataPrivate"
    """JMAP: Read and modify private object metadata."""
    IMAP_AUTHENTICATE = "imapAuthenticate"
    """IMAP: Sign in to the IMAP server."""
    IMAP_ACL_GET = "imapAclGet"
    """IMAP: View mailbox access control lists."""
    IMAP_ACL_SET = "imapAclSet"
    """IMAP: Modify mailbox access control lists."""
    IMAP_MY_RIGHTS = "imapMyRights"
    """IMAP: View own permissions on a mailbox."""
    IMAP_LIST_RIGHTS = "imapListRights"
    """IMAP: List available permission flags for a mailbox."""
    IMAP_APPEND = "imapAppend"
    """IMAP: Upload messages to a mailbox."""
    IMAP_CAPABILITY = "imapCapability"
    """IMAP: Query supported IMAP extensions."""
    IMAP_ID = "imapId"
    """IMAP: Query server identification and version."""
    IMAP_COPY = "imapCopy"
    """IMAP: Copy messages between mailboxes."""
    IMAP_MOVE = "imapMove"
    """IMAP: Move messages between mailboxes."""
    IMAP_CREATE = "imapCreate"
    """IMAP: Create new mailboxes."""
    IMAP_DELETE = "imapDelete"
    """IMAP: Delete mailboxes or mark messages for deletion."""
    IMAP_ENABLE = "imapEnable"
    """IMAP: Activate optional IMAP extensions."""
    IMAP_EXPUNGE = "imapExpunge"
    """IMAP: Permanently remove messages marked for deletion."""
    IMAP_FETCH = "imapFetch"
    """IMAP: Download message content and metadata."""
    IMAP_IDLE = "imapIdle"
    """IMAP: Receive real-time notifications for mailbox changes."""
    IMAP_LIST = "imapList"
    """IMAP: List available mailboxes and their attributes."""
    IMAP_LSUB = "imapLsub"
    """IMAP: List mailboxes the user is subscribed to."""
    IMAP_NAMESPACE = "imapNamespace"
    """IMAP: Query available mailbox namespace prefixes."""
    IMAP_RENAME = "imapRename"
    """IMAP: Rename or move mailboxes."""
    IMAP_SEARCH = "imapSearch"
    """IMAP: Search messages by criteria."""
    IMAP_SORT = "imapSort"
    """IMAP: Retrieve messages in a specified sort order."""
    IMAP_SELECT = "imapSelect"
    """IMAP: Open a mailbox for read-write access."""
    IMAP_EXAMINE = "imapExamine"
    """IMAP: Open a mailbox for read-only access."""
    IMAP_STATUS = "imapStatus"
    """IMAP: Query mailbox message counts and state."""
    IMAP_STORE = "imapStore"
    """IMAP: Set or clear message flags (read, flagged, deleted, etc.)."""
    IMAP_SUBSCRIBE = "imapSubscribe"
    """IMAP: Subscribe or unsubscribe to mailboxes."""
    IMAP_THREAD = "imapThread"
    """IMAP: Group messages into conversation threads."""
    IMAP_METADATA_GET = "imapMetadataGet"
    """IMAP: Read shared mailbox and server annotations."""
    IMAP_METADATA_SET = "imapMetadataSet"
    """IMAP: Modify shared mailbox and server annotations."""
    IMAP_METADATA_PRIVATE = "imapMetadataPrivate"
    """IMAP: Read and modify private mailbox and server annotations."""
    POP3_AUTHENTICATE = "pop3Authenticate"
    """POP3: Sign in to the POP3 server."""
    POP3_LIST = "pop3List"
    """POP3: List messages and their sizes."""
    POP3_UIDL = "pop3Uidl"
    """POP3: Retrieve unique message identifiers."""
    POP3_STAT = "pop3Stat"
    """POP3: Query mailbox message count and total size."""
    POP3_RETR = "pop3Retr"
    """POP3: Download message content."""
    POP3_DELE = "pop3Dele"
    """POP3: Mark messages for deletion on disconnect."""
    SIEVE_AUTHENTICATE = "sieveAuthenticate"
    """ManageSieve: Sign in to the ManageSieve server."""
    SIEVE_LIST_SCRIPTS = "sieveListScripts"
    """ManageSieve: List uploaded Sieve scripts."""
    SIEVE_SET_ACTIVE = "sieveSetActive"
    """ManageSieve: Designate which Sieve script is active."""
    SIEVE_GET_SCRIPT = "sieveGetScript"
    """ManageSieve: Download Sieve script content."""
    SIEVE_PUT_SCRIPT = "sievePutScript"
    """ManageSieve: Upload or replace a Sieve script."""
    SIEVE_DELETE_SCRIPT = "sieveDeleteScript"
    """ManageSieve: Remove a Sieve script."""
    SIEVE_RENAME_SCRIPT = "sieveRenameScript"
    """ManageSieve: Rename a Sieve script."""
    SIEVE_CHECK_SCRIPT = "sieveCheckScript"
    """ManageSieve: Validate Sieve script syntax without saving."""
    SIEVE_HAVE_SPACE = "sieveHaveSpace"
    """ManageSieve: Check if quota allows uploading a script of a given size."""
    DAV_SYNC_COLLECTION = "davSyncCollection"
    """WebDAV: Synchronize collection changes with client."""
    DAV_EXPAND_PROPERTY = "davExpandProperty"
    """WebDAV: Expand properties that reference other resources."""
    DAV_PRINCIPAL_ACL = "davPrincipalAcl"
    """WebDAV: Manage access control properties on principals."""
    DAV_PRINCIPAL_LIST = "davPrincipalList"
    """WebDAV: List available principals in the system."""
    DAV_PRINCIPAL_MATCH = "davPrincipalMatch"
    """WebDAV: Match principals based on specified criteria."""
    DAV_PRINCIPAL_SEARCH = "davPrincipalSearch"
    """WebDAV: Search for principals by property values."""
    DAV_PRINCIPAL_SEARCH_PROP_SET = "davPrincipalSearchPropSet"
    """WebDAV: Query which properties can be searched on principals."""
    DAV_FILE_PROP_FIND = "davFilePropFind"
    """WebDAV: Retrieve properties of file resources."""
    DAV_FILE_PROP_PATCH = "davFilePropPatch"
    """WebDAV: Modify properties of file resources."""
    DAV_FILE_GET = "davFileGet"
    """WebDAV: Download file resources."""
    DAV_FILE_MK_COL = "davFileMkCol"
    """WebDAV: Create new file collections or directories."""
    DAV_FILE_DELETE = "davFileDelete"
    """WebDAV: Remove file resources."""
    DAV_FILE_PUT = "davFilePut"
    """WebDAV: Upload or modify file resources."""
    DAV_FILE_COPY = "davFileCopy"
    """WebDAV: Copy file resources to new locations."""
    DAV_FILE_MOVE = "davFileMove"
    """WebDAV: Move file resources to new locations."""
    DAV_FILE_LOCK = "davFileLock"
    """WebDAV: Lock file resources to prevent concurrent modifications."""
    DAV_FILE_ACL = "davFileAcl"
    """WebDAV: Manage access control lists for file resources."""
    DAV_CARD_PROP_FIND = "davCardPropFind"
    """WebDAV: Retrieve properties of address book entries."""
    DAV_CARD_PROP_PATCH = "davCardPropPatch"
    """WebDAV: Modify properties of address book entries."""
    DAV_CARD_GET = "davCardGet"
    """WebDAV: Download address book entries."""
    DAV_CARD_MK_COL = "davCardMkCol"
    """WebDAV: Create new address book collections."""
    DAV_CARD_DELETE = "davCardDelete"
    """WebDAV: Remove address book entries or collections."""
    DAV_CARD_PUT = "davCardPut"
    """WebDAV: Upload or modify address book entries."""
    DAV_CARD_COPY = "davCardCopy"
    """WebDAV: Copy address book entries to new locations."""
    DAV_CARD_MOVE = "davCardMove"
    """WebDAV: Move address book entries to new locations."""
    DAV_CARD_LOCK = "davCardLock"
    """WebDAV: Lock address book entries to prevent concurrent modifications."""
    DAV_CARD_ACL = "davCardAcl"
    """WebDAV: Manage access control lists for address book entries."""
    DAV_CARD_QUERY = "davCardQuery"
    """WebDAV: Search for address book entries matching criteria."""
    DAV_CARD_MULTI_GET = "davCardMultiGet"
    """WebDAV: Retrieve multiple address book entries in a single request."""
    DAV_CAL_PROP_FIND = "davCalPropFind"
    """WebDAV: Retrieve properties of calendar entries."""
    DAV_CAL_PROP_PATCH = "davCalPropPatch"
    """WebDAV: Modify properties of calendar entries."""
    DAV_CAL_GET = "davCalGet"
    """WebDAV: Download calendar entries."""
    DAV_CAL_MK_COL = "davCalMkCol"
    """WebDAV: Create new calendar collections."""
    DAV_CAL_DELETE = "davCalDelete"
    """WebDAV: Remove calendar entries or collections."""
    DAV_CAL_PUT = "davCalPut"
    """WebDAV: Upload or modify calendar entries."""
    DAV_CAL_COPY = "davCalCopy"
    """WebDAV: Copy calendar entries to new locations."""
    DAV_CAL_MOVE = "davCalMove"
    """WebDAV: Move calendar entries to new locations."""
    DAV_CAL_LOCK = "davCalLock"
    """WebDAV: Lock calendar entries to prevent concurrent modifications."""
    DAV_CAL_ACL = "davCalAcl"
    """WebDAV: Manage access control lists for calendar entries."""
    DAV_CAL_QUERY = "davCalQuery"
    """WebDAV: Search for calendar entries matching criteria."""
    DAV_CAL_MULTI_GET = "davCalMultiGet"
    """WebDAV: Retrieve multiple calendar entries in a single request."""
    DAV_CAL_FREE_BUSY_QUERY = "davCalFreeBusyQuery"
    """WebDAV: Query free/busy time information for scheduling."""
    LIVE_TRACING = "liveTracing"
    """View real-time server event traces."""
    LIVE_METRICS = "liveMetrics"
    """View real-time server performance metrics."""
    LIVE_DELIVERY_TEST = "liveDeliveryTest"
    """Send test emails to verify delivery configuration."""
    SCIM_ACCESS = "scimAccess"
    """Provision users and groups through the SCIM endpoint."""
    SYS_ACCOUNT_GET = "sysAccountGet"
    """Accounts Management: Get accounts."""
    SYS_ACCOUNT_CREATE = "sysAccountCreate"
    """Accounts Management: Create accounts."""
    SYS_ACCOUNT_UPDATE = "sysAccountUpdate"
    """Accounts Management: Update accounts."""
    SYS_ACCOUNT_DESTROY = "sysAccountDestroy"
    """Accounts Management: Destroy accounts."""
    SYS_ACCOUNT_QUERY = "sysAccountQuery"
    """Accounts Management: Query accounts."""
    SYS_ACCOUNT_PASSWORD_GET = "sysAccountPasswordGet"
    """Settings: Get account password settings."""
    SYS_ACCOUNT_PASSWORD_UPDATE = "sysAccountPasswordUpdate"
    """Settings: Update account password settings."""
    SYS_ACCOUNT_SETTINGS_GET = "sysAccountSettingsGet"
    """Settings: Get account settings settings."""
    SYS_ACCOUNT_SETTINGS_UPDATE = "sysAccountSettingsUpdate"
    """Settings: Update account settings settings."""
    SYS_ACME_PROVIDER_GET = "sysAcmeProviderGet"
    """Providers Management: Get providers."""
    SYS_ACME_PROVIDER_CREATE = "sysAcmeProviderCreate"
    """Providers Management: Create providers."""
    SYS_ACME_PROVIDER_UPDATE = "sysAcmeProviderUpdate"
    """Providers Management: Update providers."""
    SYS_ACME_PROVIDER_DESTROY = "sysAcmeProviderDestroy"
    """Providers Management: Destroy providers."""
    SYS_ACME_PROVIDER_QUERY = "sysAcmeProviderQuery"
    """Providers Management: Query providers."""
    ACTION_RELOAD_SETTINGS = "actionReloadSettings"
    """Action: Reload: Server settings."""
    ACTION_RELOAD_TLS_CERTIFICATES = "actionReloadTlsCertificates"
    """Action: Reload: TLS certificates."""
    ACTION_RELOAD_LOOKUP_STORES = "actionReloadLookupStores"
    """Action: Reload: Lookup stores."""
    ACTION_RELOAD_BLOCKED_IPS = "actionReloadBlockedIps"
    """Action: Reload: Blocked IPs list."""
    ACTION_UPDATE_APPS = "actionUpdateApps"
    """Action: Application Management: Update applications."""
    ACTION_TROUBLESHOOT_DMARC = "actionTroubleshootDmarc"
    """Action: DMARC: Troubleshooting."""
    ACTION_CLASSIFY_SPAM = "actionClassifySpam"
    """Action: Spam Filter: Classify a message."""
    ACTION_INVALIDATE_CACHES = "actionInvalidateCaches"
    """Action: Cache: Invalidate all caches."""
    ACTION_INVALIDATE_NEGATIVE_CACHES = "actionInvalidateNegativeCaches"
    """Action: Cache: Invalidate negative caches."""
    ACTION_PAUSE_MTA_QUEUE = "actionPauseMtaQueue"
    """Action: MTA: Pause queue processing."""
    ACTION_RESUME_MTA_QUEUE = "actionResumeMtaQueue"
    """Action: MTA: Resume queue processing."""
    SYS_ACTION_CREATE = "sysActionCreate"
    """Actions Management: Create actions."""
    SYS_ADDRESS_BOOK_GET = "sysAddressBookGet"
    """Settings: Get address book settings."""
    SYS_ADDRESS_BOOK_UPDATE = "sysAddressBookUpdate"
    """Settings: Update address book settings."""
    SYS_AI_MODEL_GET = "sysAiModelGet"
    """AI models Management: Get AI models."""
    SYS_AI_MODEL_CREATE = "sysAiModelCreate"
    """AI models Management: Create AI models."""
    SYS_AI_MODEL_UPDATE = "sysAiModelUpdate"
    """AI models Management: Update AI models."""
    SYS_AI_MODEL_DESTROY = "sysAiModelDestroy"
    """AI models Management: Destroy AI models."""
    SYS_AI_MODEL_QUERY = "sysAiModelQuery"
    """AI models Management: Query AI models."""
    SYS_ALERT_GET = "sysAlertGet"
    """Alerts Management: Get alerts."""
    SYS_ALERT_CREATE = "sysAlertCreate"
    """Alerts Management: Create alerts."""
    SYS_ALERT_UPDATE = "sysAlertUpdate"
    """Alerts Management: Update alerts."""
    SYS_ALERT_DESTROY = "sysAlertDestroy"
    """Alerts Management: Destroy alerts."""
    SYS_ALERT_QUERY = "sysAlertQuery"
    """Alerts Management: Query alerts."""
    SYS_ALLOWED_IP_GET = "sysAllowedIpGet"
    """Addresses Management: Get addresses."""
    SYS_ALLOWED_IP_CREATE = "sysAllowedIpCreate"
    """Addresses Management: Create addresses."""
    SYS_ALLOWED_IP_UPDATE = "sysAllowedIpUpdate"
    """Addresses Management: Update addresses."""
    SYS_ALLOWED_IP_DESTROY = "sysAllowedIpDestroy"
    """Addresses Management: Destroy addresses."""
    SYS_ALLOWED_IP_QUERY = "sysAllowedIpQuery"
    """Addresses Management: Query addresses."""
    SYS_API_KEY_GET = "sysApiKeyGet"
    """API keys Management: Get API keys."""
    SYS_API_KEY_CREATE = "sysApiKeyCreate"
    """API keys Management: Create API keys."""
    SYS_API_KEY_UPDATE = "sysApiKeyUpdate"
    """API keys Management: Update API keys."""
    SYS_API_KEY_DESTROY = "sysApiKeyDestroy"
    """API keys Management: Destroy API keys."""
    SYS_API_KEY_QUERY = "sysApiKeyQuery"
    """API keys Management: Query API keys."""
    SYS_APP_PASSWORD_GET = "sysAppPasswordGet"
    """App passwords Management: Get App passwords."""
    SYS_APP_PASSWORD_CREATE = "sysAppPasswordCreate"
    """App passwords Management: Create App passwords."""
    SYS_APP_PASSWORD_UPDATE = "sysAppPasswordUpdate"
    """App passwords Management: Update App passwords."""
    SYS_APP_PASSWORD_DESTROY = "sysAppPasswordDestroy"
    """App passwords Management: Destroy App passwords."""
    SYS_APP_PASSWORD_QUERY = "sysAppPasswordQuery"
    """App passwords Management: Query App passwords."""
    SYS_APPLICATION_GET = "sysApplicationGet"
    """Applications Management: Get applications."""
    SYS_APPLICATION_CREATE = "sysApplicationCreate"
    """Applications Management: Create applications."""
    SYS_APPLICATION_UPDATE = "sysApplicationUpdate"
    """Applications Management: Update applications."""
    SYS_APPLICATION_DESTROY = "sysApplicationDestroy"
    """Applications Management: Destroy applications."""
    SYS_APPLICATION_QUERY = "sysApplicationQuery"
    """Applications Management: Query applications."""
    SYS_ARCHIVED_ITEM_GET = "sysArchivedItemGet"
    """Archived items Management: Get archived items."""
    SYS_ARCHIVED_ITEM_UPDATE = "sysArchivedItemUpdate"
    """Archived items Management: Update archived items."""
    SYS_ARCHIVED_ITEM_DESTROY = "sysArchivedItemDestroy"
    """Archived items Management: Destroy archived items."""
    SYS_ARCHIVED_ITEM_QUERY = "sysArchivedItemQuery"
    """Archived items Management: Query archived items."""
    SYS_ARF_EXTERNAL_REPORT_GET = "sysArfExternalReportGet"
    """Reports Management: Get reports."""
    SYS_ARF_EXTERNAL_REPORT_DESTROY = "sysArfExternalReportDestroy"
    """Reports Management: Destroy reports."""
    SYS_ARF_EXTERNAL_REPORT_QUERY = "sysArfExternalReportQuery"
    """Reports Management: Query reports."""
    SYS_ASN_GET = "sysAsnGet"
    """Settings: Get asn settings."""
    SYS_ASN_UPDATE = "sysAsnUpdate"
    """Settings: Update asn settings."""
    SYS_AUTHENTICATION_GET = "sysAuthenticationGet"
    """Settings: Get authentication settings."""
    SYS_AUTHENTICATION_UPDATE = "sysAuthenticationUpdate"
    """Settings: Update authentication settings."""
    SYS_BLOB_STORE_GET = "sysBlobStoreGet"
    """Settings: Get blob store settings."""
    SYS_BLOB_STORE_UPDATE = "sysBlobStoreUpdate"
    """Settings: Update blob store settings."""
    SYS_BLOCKED_IP_GET = "sysBlockedIpGet"
    """Addresses Management: Get addresses."""
    SYS_BLOCKED_IP_CREATE = "sysBlockedIpCreate"
    """Addresses Management: Create addresses."""
    SYS_BLOCKED_IP_UPDATE = "sysBlockedIpUpdate"
    """Addresses Management: Update addresses."""
    SYS_BLOCKED_IP_DESTROY = "sysBlockedIpDestroy"
    """Addresses Management: Destroy addresses."""
    SYS_BLOCKED_IP_QUERY = "sysBlockedIpQuery"
    """Addresses Management: Query addresses."""
    SYS_BLOCKED_SENDER_GET = "sysBlockedSenderGet"
    """Blocked senders Management: Get blocked senders."""
    SYS_BLOCKED_SENDER_CREATE = "sysBlockedSenderCreate"
    """Blocked senders Management: Create blocked senders."""
    SYS_BLOCKED_SENDER_DESTROY = "sysBlockedSenderDestroy"
    """Blocked senders Management: Destroy blocked senders."""
    SYS_BLOCKED_SENDER_QUERY = "sysBlockedSenderQuery"
    """Blocked senders Management: Query blocked senders."""
    SYS_BOOKING_GET = "sysBookingGet"
    """Bookings Management: Get bookings."""
    SYS_BOOKING_CREATE = "sysBookingCreate"
    """Bookings Management: Create bookings."""
    SYS_BOOKING_UPDATE = "sysBookingUpdate"
    """Bookings Management: Update bookings."""
    SYS_BOOKING_DESTROY = "sysBookingDestroy"
    """Bookings Management: Destroy bookings."""
    SYS_BOOKING_QUERY = "sysBookingQuery"
    """Bookings Management: Query bookings."""
    SYS_BOOKING_PAGE_GET = "sysBookingPageGet"
    """Booking pages Management: Get booking pages."""
    SYS_BOOKING_PAGE_CREATE = "sysBookingPageCreate"
    """Booking pages Management: Create booking pages."""
    SYS_BOOKING_PAGE_UPDATE = "sysBookingPageUpdate"
    """Booking pages Management: Update booking pages."""
    SYS_BOOKING_PAGE_DESTROY = "sysBookingPageDestroy"
    """Booking pages Management: Destroy booking pages."""
    SYS_BOOKING_PAGE_QUERY = "sysBookingPageQuery"
    """Booking pages Management: Query booking pages."""
    SYS_BOOKING_PROFILE_GET = "sysBookingProfileGet"
    """Settings: Get booking profile settings."""
    SYS_BOOKING_PROFILE_UPDATE = "sysBookingProfileUpdate"
    """Settings: Update booking profile settings."""
    SYS_BOOKING_SLOT_GET = "sysBookingSlotGet"
    """Booking slots Management: Get booking slots."""
    SYS_BOOKING_SLOT_QUERY = "sysBookingSlotQuery"
    """Booking slots Management: Query booking slots."""
    SYS_BOOTSTRAP_GET = "sysBootstrapGet"
    """Settings: Get bootstrap settings."""
    SYS_BOOTSTRAP_UPDATE = "sysBootstrapUpdate"
    """Settings: Update bootstrap settings."""
    SYS_BRANDING_GET = "sysBrandingGet"
    """Settings: Get branding settings."""
    SYS_BRANDING_UPDATE = "sysBrandingUpdate"
    """Settings: Update branding settings."""
    SYS_CACHE_GET = "sysCacheGet"
    """Settings: Get cache settings."""
    SYS_CACHE_UPDATE = "sysCacheUpdate"
    """Settings: Update cache settings."""
    SYS_CALENDAR_GET = "sysCalendarGet"
    """Settings: Get calendar settings."""
    SYS_CALENDAR_UPDATE = "sysCalendarUpdate"
    """Settings: Update calendar settings."""
    SYS_CALENDAR_ALARM_GET = "sysCalendarAlarmGet"
    """Settings: Get calendar alarm settings."""
    SYS_CALENDAR_ALARM_UPDATE = "sysCalendarAlarmUpdate"
    """Settings: Update calendar alarm settings."""
    SYS_CALENDAR_SCHEDULING_GET = "sysCalendarSchedulingGet"
    """Settings: Get calendar scheduling settings."""
    SYS_CALENDAR_SCHEDULING_UPDATE = "sysCalendarSchedulingUpdate"
    """Settings: Update calendar scheduling settings."""
    SYS_CALENDAR_SETTINGS_GET = "sysCalendarSettingsGet"
    """Settings: Get calendar settings settings."""
    SYS_CALENDAR_SETTINGS_UPDATE = "sysCalendarSettingsUpdate"
    """Settings: Update calendar settings settings."""
    SYS_CERTIFICATE_GET = "sysCertificateGet"
    """Certificates Management: Get certificates."""
    SYS_CERTIFICATE_CREATE = "sysCertificateCreate"
    """Certificates Management: Create certificates."""
    SYS_CERTIFICATE_UPDATE = "sysCertificateUpdate"
    """Certificates Management: Update certificates."""
    SYS_CERTIFICATE_DESTROY = "sysCertificateDestroy"
    """Certificates Management: Destroy certificates."""
    SYS_CERTIFICATE_QUERY = "sysCertificateQuery"
    """Certificates Management: Query certificates."""
    SYS_CLUSTER_NODE_GET = "sysClusterNodeGet"
    """Cluster nodes Management: Get cluster nodes."""
    SYS_CLUSTER_NODE_QUERY = "sysClusterNodeQuery"
    """Cluster nodes Management: Query cluster nodes."""
    SYS_CLUSTER_ROLE_GET = "sysClusterRoleGet"
    """Roles Management: Get roles."""
    SYS_CLUSTER_ROLE_CREATE = "sysClusterRoleCreate"
    """Roles Management: Create roles."""
    SYS_CLUSTER_ROLE_UPDATE = "sysClusterRoleUpdate"
    """Roles Management: Update roles."""
    SYS_CLUSTER_ROLE_DESTROY = "sysClusterRoleDestroy"
    """Roles Management: Destroy roles."""
    SYS_CLUSTER_ROLE_QUERY = "sysClusterRoleQuery"
    """Roles Management: Query roles."""
    SYS_COORDINATOR_GET = "sysCoordinatorGet"
    """Settings: Get coordinator settings."""
    SYS_COORDINATOR_UPDATE = "sysCoordinatorUpdate"
    """Settings: Update coordinator settings."""
    SYS_DATA_RETENTION_GET = "sysDataRetentionGet"
    """Settings: Get data retention settings."""
    SYS_DATA_RETENTION_UPDATE = "sysDataRetentionUpdate"
    """Settings: Update data retention settings."""
    SYS_DATA_STORE_GET = "sysDataStoreGet"
    """Settings: Get data store settings."""
    SYS_DATA_STORE_UPDATE = "sysDataStoreUpdate"
    """Settings: Update data store settings."""
    SYS_DIRECTORY_GET = "sysDirectoryGet"
    """Directories Management: Get directories."""
    SYS_DIRECTORY_CREATE = "sysDirectoryCreate"
    """Directories Management: Create directories."""
    SYS_DIRECTORY_UPDATE = "sysDirectoryUpdate"
    """Directories Management: Update directories."""
    SYS_DIRECTORY_DESTROY = "sysDirectoryDestroy"
    """Directories Management: Destroy directories."""
    SYS_DIRECTORY_QUERY = "sysDirectoryQuery"
    """Directories Management: Query directories."""
    SYS_DKIM_REPORT_SETTINGS_GET = "sysDkimReportSettingsGet"
    """Settings: Get dkim report settings settings."""
    SYS_DKIM_REPORT_SETTINGS_UPDATE = "sysDkimReportSettingsUpdate"
    """Settings: Update dkim report settings settings."""
    SYS_DKIM_SIGNATURE_GET = "sysDkimSignatureGet"
    """Signatures Management: Get signatures."""
    SYS_DKIM_SIGNATURE_CREATE = "sysDkimSignatureCreate"
    """Signatures Management: Create signatures."""
    SYS_DKIM_SIGNATURE_UPDATE = "sysDkimSignatureUpdate"
    """Signatures Management: Update signatures."""
    SYS_DKIM_SIGNATURE_DESTROY = "sysDkimSignatureDestroy"
    """Signatures Management: Destroy signatures."""
    SYS_DKIM_SIGNATURE_QUERY = "sysDkimSignatureQuery"
    """Signatures Management: Query signatures."""
    SYS_DMARC_EXTERNAL_REPORT_GET = "sysDmarcExternalReportGet"
    """Reports Management: Get reports."""
    SYS_DMARC_EXTERNAL_REPORT_DESTROY = "sysDmarcExternalReportDestroy"
    """Reports Management: Destroy reports."""
    SYS_DMARC_EXTERNAL_REPORT_QUERY = "sysDmarcExternalReportQuery"
    """Reports Management: Query reports."""
    SYS_DMARC_INTERNAL_REPORT_GET = "sysDmarcInternalReportGet"
    """Reports Management: Get reports."""
    SYS_DMARC_INTERNAL_REPORT_UPDATE = "sysDmarcInternalReportUpdate"
    """Reports Management: Update reports."""
    SYS_DMARC_INTERNAL_REPORT_DESTROY = "sysDmarcInternalReportDestroy"
    """Reports Management: Destroy reports."""
    SYS_DMARC_INTERNAL_REPORT_QUERY = "sysDmarcInternalReportQuery"
    """Reports Management: Query reports."""
    SYS_DMARC_REPORT_SETTINGS_GET = "sysDmarcReportSettingsGet"
    """Settings: Get dmarc report settings settings."""
    SYS_DMARC_REPORT_SETTINGS_UPDATE = "sysDmarcReportSettingsUpdate"
    """Settings: Update dmarc report settings settings."""
    SYS_DNS_RESOLVER_GET = "sysDnsResolverGet"
    """Settings: Get dns resolver settings."""
    SYS_DNS_RESOLVER_UPDATE = "sysDnsResolverUpdate"
    """Settings: Update dns resolver settings."""
    SYS_DNS_SERVER_GET = "sysDnsServerGet"
    """DNS servers Management: Get DNS servers."""
    SYS_DNS_SERVER_CREATE = "sysDnsServerCreate"
    """DNS servers Management: Create DNS servers."""
    SYS_DNS_SERVER_UPDATE = "sysDnsServerUpdate"
    """DNS servers Management: Update DNS servers."""
    SYS_DNS_SERVER_DESTROY = "sysDnsServerDestroy"
    """DNS servers Management: Destroy DNS servers."""
    SYS_DNS_SERVER_QUERY = "sysDnsServerQuery"
    """DNS servers Management: Query DNS servers."""
    SYS_DOMAIN_GET = "sysDomainGet"
    """Domains Management: Get domains."""
    SYS_DOMAIN_CREATE = "sysDomainCreate"
    """Domains Management: Create domains."""
    SYS_DOMAIN_UPDATE = "sysDomainUpdate"
    """Domains Management: Update domains."""
    SYS_DOMAIN_DESTROY = "sysDomainDestroy"
    """Domains Management: Destroy domains."""
    SYS_DOMAIN_QUERY = "sysDomainQuery"
    """Domains Management: Query domains."""
    SYS_DSN_REPORT_SETTINGS_GET = "sysDsnReportSettingsGet"
    """Settings: Get dsn report settings settings."""
    SYS_DSN_REPORT_SETTINGS_UPDATE = "sysDsnReportSettingsUpdate"
    """Settings: Update dsn report settings settings."""
    SYS_EMAIL_GET = "sysEmailGet"
    """Settings: Get email settings."""
    SYS_EMAIL_UPDATE = "sysEmailUpdate"
    """Settings: Update email settings."""
    SYS_ENCRYPTION_GET = "sysEncryptionGet"
    """Settings: Get encryption settings."""
    SYS_ENCRYPTION_UPDATE = "sysEncryptionUpdate"
    """Settings: Update encryption settings."""
    SYS_ENTERPRISE_GET = "sysEnterpriseGet"
    """Settings: Get enterprise settings."""
    SYS_ENTERPRISE_UPDATE = "sysEnterpriseUpdate"
    """Settings: Update enterprise settings."""
    SYS_EVENT_TRACING_LEVEL_GET = "sysEventTracingLevelGet"
    """Events Management: Get events."""
    SYS_EVENT_TRACING_LEVEL_CREATE = "sysEventTracingLevelCreate"
    """Events Management: Create events."""
    SYS_EVENT_TRACING_LEVEL_UPDATE = "sysEventTracingLevelUpdate"
    """Events Management: Update events."""
    SYS_EVENT_TRACING_LEVEL_DESTROY = "sysEventTracingLevelDestroy"
    """Events Management: Destroy events."""
    SYS_EVENT_TRACING_LEVEL_QUERY = "sysEventTracingLevelQuery"
    """Events Management: Query events."""
    SYS_EXCHANGE_GET = "sysExchangeGet"
    """Settings: Get exchange settings."""
    SYS_EXCHANGE_UPDATE = "sysExchangeUpdate"
    """Settings: Update exchange settings."""
    SYS_EXTERNAL_PUBLIC_KEY_GET = "sysExternalPublicKeyGet"
    """External public keys Management: Get external public keys."""
    SYS_EXTERNAL_PUBLIC_KEY_CREATE = "sysExternalPublicKeyCreate"
    """External public keys Management: Create external public keys."""
    SYS_EXTERNAL_PUBLIC_KEY_UPDATE = "sysExternalPublicKeyUpdate"
    """External public keys Management: Update external public keys."""
    SYS_EXTERNAL_PUBLIC_KEY_DESTROY = "sysExternalPublicKeyDestroy"
    """External public keys Management: Destroy external public keys."""
    SYS_EXTERNAL_PUBLIC_KEY_QUERY = "sysExternalPublicKeyQuery"
    """External public keys Management: Query external public keys."""
    SYS_FILE_STORAGE_GET = "sysFileStorageGet"
    """Settings: Get file storage settings."""
    SYS_FILE_STORAGE_UPDATE = "sysFileStorageUpdate"
    """Settings: Update file storage settings."""
    SYS_HTTP_GET = "sysHttpGet"
    """Settings: Get http settings."""
    SYS_HTTP_UPDATE = "sysHttpUpdate"
    """Settings: Update http settings."""
    SYS_HTTP_FORM_GET = "sysHttpFormGet"
    """Settings: Get http form settings."""
    SYS_HTTP_FORM_UPDATE = "sysHttpFormUpdate"
    """Settings: Update http form settings."""
    SYS_HTTP_LOOKUP_GET = "sysHttpLookupGet"
    """Lists Management: Get lists."""
    SYS_HTTP_LOOKUP_CREATE = "sysHttpLookupCreate"
    """Lists Management: Create lists."""
    SYS_HTTP_LOOKUP_UPDATE = "sysHttpLookupUpdate"
    """Lists Management: Update lists."""
    SYS_HTTP_LOOKUP_DESTROY = "sysHttpLookupDestroy"
    """Lists Management: Destroy lists."""
    SYS_HTTP_LOOKUP_QUERY = "sysHttpLookupQuery"
    """Lists Management: Query lists."""
    SYS_IMAP_GET = "sysImapGet"
    """Settings: Get imap settings."""
    SYS_IMAP_UPDATE = "sysImapUpdate"
    """Settings: Update imap settings."""
    SYS_IN_MEMORY_STORE_GET = "sysInMemoryStoreGet"
    """Settings: Get in memory store settings."""
    SYS_IN_MEMORY_STORE_UPDATE = "sysInMemoryStoreUpdate"
    """Settings: Update in memory store settings."""
    SYS_INDEX_QUEUE_STATUS_GET = "sysIndexQueueStatusGet"
    """Index queues Management: Get index queues."""
    SYS_INDEX_QUEUE_STATUS_UPDATE = "sysIndexQueueStatusUpdate"
    """Index queues Management: Update index queues."""
    SYS_INDEX_QUEUE_STATUS_QUERY = "sysIndexQueueStatusQuery"
    """Index queues Management: Query index queues."""
    SYS_JMAP_GET = "sysJmapGet"
    """Settings: Get jmap settings."""
    SYS_JMAP_UPDATE = "sysJmapUpdate"
    """Settings: Update jmap settings."""
    SYS_LOG_GET = "sysLogGet"
    """Log entries Management: Get log entries."""
    SYS_LOG_QUERY = "sysLogQuery"
    """Log entries Management: Query log entries."""
    SYS_MAIL_RULE_GET = "sysMailRuleGet"
    """Mail rules Management: Get mail rules."""
    SYS_MAIL_RULE_CREATE = "sysMailRuleCreate"
    """Mail rules Management: Create mail rules."""
    SYS_MAIL_RULE_UPDATE = "sysMailRuleUpdate"
    """Mail rules Management: Update mail rules."""
    SYS_MAIL_RULE_DESTROY = "sysMailRuleDestroy"
    """Mail rules Management: Destroy mail rules."""
    SYS_MAIL_RULE_QUERY = "sysMailRuleQuery"
    """Mail rules Management: Query mail rules."""
    SYS_MAILING_LIST_GET = "sysMailingListGet"
    """Mailing lists Management: Get mailing lists."""
    SYS_MAILING_LIST_CREATE = "sysMailingListCreate"
    """Mailing lists Management: Create mailing lists."""
    SYS_MAILING_LIST_UPDATE = "sysMailingListUpdate"
    """Mailing lists Management: Update mailing lists."""
    SYS_MAILING_LIST_DESTROY = "sysMailingListDestroy"
    """Mailing lists Management: Destroy mailing lists."""
    SYS_MAILING_LIST_QUERY = "sysMailingListQuery"
    """Mailing lists Management: Query mailing lists."""
    SYS_MASKED_EMAIL_GET = "sysMaskedEmailGet"
    """Masked emails Management: Get masked emails."""
    SYS_MASKED_EMAIL_CREATE = "sysMaskedEmailCreate"
    """Masked emails Management: Create masked emails."""
    SYS_MASKED_EMAIL_UPDATE = "sysMaskedEmailUpdate"
    """Masked emails Management: Update masked emails."""
    SYS_MASKED_EMAIL_DESTROY = "sysMaskedEmailDestroy"
    """Masked emails Management: Destroy masked emails."""
    SYS_MASKED_EMAIL_QUERY = "sysMaskedEmailQuery"
    """Masked emails Management: Query masked emails."""
    SYS_MEMORY_LOOKUP_KEY_GET = "sysMemoryLookupKeyGet"
    """Keys Management: Get keys."""
    SYS_MEMORY_LOOKUP_KEY_CREATE = "sysMemoryLookupKeyCreate"
    """Keys Management: Create keys."""
    SYS_MEMORY_LOOKUP_KEY_UPDATE = "sysMemoryLookupKeyUpdate"
    """Keys Management: Update keys."""
    SYS_MEMORY_LOOKUP_KEY_DESTROY = "sysMemoryLookupKeyDestroy"
    """Keys Management: Destroy keys."""
    SYS_MEMORY_LOOKUP_KEY_QUERY = "sysMemoryLookupKeyQuery"
    """Keys Management: Query keys."""
    SYS_MEMORY_LOOKUP_KEY_VALUE_GET = "sysMemoryLookupKeyValueGet"
    """Keys Management: Get keys."""
    SYS_MEMORY_LOOKUP_KEY_VALUE_CREATE = "sysMemoryLookupKeyValueCreate"
    """Keys Management: Create keys."""
    SYS_MEMORY_LOOKUP_KEY_VALUE_UPDATE = "sysMemoryLookupKeyValueUpdate"
    """Keys Management: Update keys."""
    SYS_MEMORY_LOOKUP_KEY_VALUE_DESTROY = "sysMemoryLookupKeyValueDestroy"
    """Keys Management: Destroy keys."""
    SYS_MEMORY_LOOKUP_KEY_VALUE_QUERY = "sysMemoryLookupKeyValueQuery"
    """Keys Management: Query keys."""
    SYS_MESSAGING_GATEWAY_GET = "sysMessagingGatewayGet"
    """Messaging gateways Management: Get messaging gateways."""
    SYS_MESSAGING_GATEWAY_CREATE = "sysMessagingGatewayCreate"
    """Messaging gateways Management: Create messaging gateways."""
    SYS_MESSAGING_GATEWAY_UPDATE = "sysMessagingGatewayUpdate"
    """Messaging gateways Management: Update messaging gateways."""
    SYS_MESSAGING_GATEWAY_DESTROY = "sysMessagingGatewayDestroy"
    """Messaging gateways Management: Destroy messaging gateways."""
    SYS_MESSAGING_GATEWAY_QUERY = "sysMessagingGatewayQuery"
    """Messaging gateways Management: Query messaging gateways."""
    SYS_METADATA_GET = "sysMetadataGet"
    """Settings: Get metadata settings."""
    SYS_METADATA_UPDATE = "sysMetadataUpdate"
    """Settings: Update metadata settings."""
    SYS_METRIC_GET = "sysMetricGet"
    """Metrics Management: Get metrics."""
    SYS_METRIC_QUERY = "sysMetricQuery"
    """Metrics Management: Query metrics."""
    SYS_METRICS_GET = "sysMetricsGet"
    """Settings: Get metrics settings."""
    SYS_METRICS_UPDATE = "sysMetricsUpdate"
    """Settings: Update metrics settings."""
    SYS_METRICS_STORE_GET = "sysMetricsStoreGet"
    """Settings: Get metrics store settings."""
    SYS_METRICS_STORE_UPDATE = "sysMetricsStoreUpdate"
    """Settings: Update metrics store settings."""
    SYS_MTA_CONNECTION_STRATEGY_GET = "sysMtaConnectionStrategyGet"
    """Strategies Management: Get strategies."""
    SYS_MTA_CONNECTION_STRATEGY_CREATE = "sysMtaConnectionStrategyCreate"
    """Strategies Management: Create strategies."""
    SYS_MTA_CONNECTION_STRATEGY_UPDATE = "sysMtaConnectionStrategyUpdate"
    """Strategies Management: Update strategies."""
    SYS_MTA_CONNECTION_STRATEGY_DESTROY = "sysMtaConnectionStrategyDestroy"
    """Strategies Management: Destroy strategies."""
    SYS_MTA_CONNECTION_STRATEGY_QUERY = "sysMtaConnectionStrategyQuery"
    """Strategies Management: Query strategies."""
    SYS_MTA_DELIVERY_SCHEDULE_GET = "sysMtaDeliveryScheduleGet"
    """Schedules Management: Get schedules."""
    SYS_MTA_DELIVERY_SCHEDULE_CREATE = "sysMtaDeliveryScheduleCreate"
    """Schedules Management: Create schedules."""
    SYS_MTA_DELIVERY_SCHEDULE_UPDATE = "sysMtaDeliveryScheduleUpdate"
    """Schedules Management: Update schedules."""
    SYS_MTA_DELIVERY_SCHEDULE_DESTROY = "sysMtaDeliveryScheduleDestroy"
    """Schedules Management: Destroy schedules."""
    SYS_MTA_DELIVERY_SCHEDULE_QUERY = "sysMtaDeliveryScheduleQuery"
    """Schedules Management: Query schedules."""
    SYS_MTA_EXTENSIONS_GET = "sysMtaExtensionsGet"
    """Settings: Get mta extensions settings."""
    SYS_MTA_EXTENSIONS_UPDATE = "sysMtaExtensionsUpdate"
    """Settings: Update mta extensions settings."""
    SYS_MTA_HOOK_GET = "sysMtaHookGet"
    """Hooks Management: Get hooks."""
    SYS_MTA_HOOK_CREATE = "sysMtaHookCreate"
    """Hooks Management: Create hooks."""
    SYS_MTA_HOOK_UPDATE = "sysMtaHookUpdate"
    """Hooks Management: Update hooks."""
    SYS_MTA_HOOK_DESTROY = "sysMtaHookDestroy"
    """Hooks Management: Destroy hooks."""
    SYS_MTA_HOOK_QUERY = "sysMtaHookQuery"
    """Hooks Management: Query hooks."""
    SYS_MTA_INBOUND_SESSION_GET = "sysMtaInboundSessionGet"
    """Settings: Get mta inbound session settings."""
    SYS_MTA_INBOUND_SESSION_UPDATE = "sysMtaInboundSessionUpdate"
    """Settings: Update mta inbound session settings."""
    SYS_MTA_INBOUND_THROTTLE_GET = "sysMtaInboundThrottleGet"
    """Throttles Management: Get throttles."""
    SYS_MTA_INBOUND_THROTTLE_CREATE = "sysMtaInboundThrottleCreate"
    """Throttles Management: Create throttles."""
    SYS_MTA_INBOUND_THROTTLE_UPDATE = "sysMtaInboundThrottleUpdate"
    """Throttles Management: Update throttles."""
    SYS_MTA_INBOUND_THROTTLE_DESTROY = "sysMtaInboundThrottleDestroy"
    """Throttles Management: Destroy throttles."""
    SYS_MTA_INBOUND_THROTTLE_QUERY = "sysMtaInboundThrottleQuery"
    """Throttles Management: Query throttles."""
    SYS_MTA_MILTER_GET = "sysMtaMilterGet"
    """Milters Management: Get milters."""
    SYS_MTA_MILTER_CREATE = "sysMtaMilterCreate"
    """Milters Management: Create milters."""
    SYS_MTA_MILTER_UPDATE = "sysMtaMilterUpdate"
    """Milters Management: Update milters."""
    SYS_MTA_MILTER_DESTROY = "sysMtaMilterDestroy"
    """Milters Management: Destroy milters."""
    SYS_MTA_MILTER_QUERY = "sysMtaMilterQuery"
    """Milters Management: Query milters."""
    SYS_MTA_OUTBOUND_STRATEGY_GET = "sysMtaOutboundStrategyGet"
    """Settings: Get mta outbound strategy settings."""
    SYS_MTA_OUTBOUND_STRATEGY_UPDATE = "sysMtaOutboundStrategyUpdate"
    """Settings: Update mta outbound strategy settings."""
    SYS_MTA_OUTBOUND_THROTTLE_GET = "sysMtaOutboundThrottleGet"
    """Throttles Management: Get throttles."""
    SYS_MTA_OUTBOUND_THROTTLE_CREATE = "sysMtaOutboundThrottleCreate"
    """Throttles Management: Create throttles."""
    SYS_MTA_OUTBOUND_THROTTLE_UPDATE = "sysMtaOutboundThrottleUpdate"
    """Throttles Management: Update throttles."""
    SYS_MTA_OUTBOUND_THROTTLE_DESTROY = "sysMtaOutboundThrottleDestroy"
    """Throttles Management: Destroy throttles."""
    SYS_MTA_OUTBOUND_THROTTLE_QUERY = "sysMtaOutboundThrottleQuery"
    """Throttles Management: Query throttles."""
    SYS_MTA_QUEUE_QUOTA_GET = "sysMtaQueueQuotaGet"
    """Quotas Management: Get quotas."""
    SYS_MTA_QUEUE_QUOTA_CREATE = "sysMtaQueueQuotaCreate"
    """Quotas Management: Create quotas."""
    SYS_MTA_QUEUE_QUOTA_UPDATE = "sysMtaQueueQuotaUpdate"
    """Quotas Management: Update quotas."""
    SYS_MTA_QUEUE_QUOTA_DESTROY = "sysMtaQueueQuotaDestroy"
    """Quotas Management: Destroy quotas."""
    SYS_MTA_QUEUE_QUOTA_QUERY = "sysMtaQueueQuotaQuery"
    """Quotas Management: Query quotas."""
    SYS_MTA_ROUTE_GET = "sysMtaRouteGet"
    """Routes Management: Get routes."""
    SYS_MTA_ROUTE_CREATE = "sysMtaRouteCreate"
    """Routes Management: Create routes."""
    SYS_MTA_ROUTE_UPDATE = "sysMtaRouteUpdate"
    """Routes Management: Update routes."""
    SYS_MTA_ROUTE_DESTROY = "sysMtaRouteDestroy"
    """Routes Management: Destroy routes."""
    SYS_MTA_ROUTE_QUERY = "sysMtaRouteQuery"
    """Routes Management: Query routes."""
    SYS_MTA_STAGE_AUTH_GET = "sysMtaStageAuthGet"
    """Settings: Get mta stage auth settings."""
    SYS_MTA_STAGE_AUTH_UPDATE = "sysMtaStageAuthUpdate"
    """Settings: Update mta stage auth settings."""
    SYS_MTA_STAGE_CONNECT_GET = "sysMtaStageConnectGet"
    """Settings: Get mta stage connect settings."""
    SYS_MTA_STAGE_CONNECT_UPDATE = "sysMtaStageConnectUpdate"
    """Settings: Update mta stage connect settings."""
    SYS_MTA_STAGE_DATA_GET = "sysMtaStageDataGet"
    """Settings: Get mta stage data settings."""
    SYS_MTA_STAGE_DATA_UPDATE = "sysMtaStageDataUpdate"
    """Settings: Update mta stage data settings."""
    SYS_MTA_STAGE_EHLO_GET = "sysMtaStageEhloGet"
    """Settings: Get mta stage ehlo settings."""
    SYS_MTA_STAGE_EHLO_UPDATE = "sysMtaStageEhloUpdate"
    """Settings: Update mta stage ehlo settings."""
    SYS_MTA_STAGE_MAIL_GET = "sysMtaStageMailGet"
    """Settings: Get mta stage mail settings."""
    SYS_MTA_STAGE_MAIL_UPDATE = "sysMtaStageMailUpdate"
    """Settings: Update mta stage mail settings."""
    SYS_MTA_STAGE_RCPT_GET = "sysMtaStageRcptGet"
    """Settings: Get mta stage rcpt settings."""
    SYS_MTA_STAGE_RCPT_UPDATE = "sysMtaStageRcptUpdate"
    """Settings: Update mta stage rcpt settings."""
    SYS_MTA_STS_GET = "sysMtaStsGet"
    """Settings: Get mta sts settings."""
    SYS_MTA_STS_UPDATE = "sysMtaStsUpdate"
    """Settings: Update mta sts settings."""
    SYS_MTA_TLS_STRATEGY_GET = "sysMtaTlsStrategyGet"
    """Strategies Management: Get strategies."""
    SYS_MTA_TLS_STRATEGY_CREATE = "sysMtaTlsStrategyCreate"
    """Strategies Management: Create strategies."""
    SYS_MTA_TLS_STRATEGY_UPDATE = "sysMtaTlsStrategyUpdate"
    """Strategies Management: Update strategies."""
    SYS_MTA_TLS_STRATEGY_DESTROY = "sysMtaTlsStrategyDestroy"
    """Strategies Management: Destroy strategies."""
    SYS_MTA_TLS_STRATEGY_QUERY = "sysMtaTlsStrategyQuery"
    """Strategies Management: Query strategies."""
    SYS_MTA_VIRTUAL_QUEUE_GET = "sysMtaVirtualQueueGet"
    """Queues Management: Get queues."""
    SYS_MTA_VIRTUAL_QUEUE_CREATE = "sysMtaVirtualQueueCreate"
    """Queues Management: Create queues."""
    SYS_MTA_VIRTUAL_QUEUE_UPDATE = "sysMtaVirtualQueueUpdate"
    """Queues Management: Update queues."""
    SYS_MTA_VIRTUAL_QUEUE_DESTROY = "sysMtaVirtualQueueDestroy"
    """Queues Management: Destroy queues."""
    SYS_MTA_VIRTUAL_QUEUE_QUERY = "sysMtaVirtualQueueQuery"
    """Queues Management: Query queues."""
    SYS_NETWORK_LISTENER_GET = "sysNetworkListenerGet"
    """Listeners Management: Get listeners."""
    SYS_NETWORK_LISTENER_CREATE = "sysNetworkListenerCreate"
    """Listeners Management: Create listeners."""
    SYS_NETWORK_LISTENER_UPDATE = "sysNetworkListenerUpdate"
    """Listeners Management: Update listeners."""
    SYS_NETWORK_LISTENER_DESTROY = "sysNetworkListenerDestroy"
    """Listeners Management: Destroy listeners."""
    SYS_NETWORK_LISTENER_QUERY = "sysNetworkListenerQuery"
    """Listeners Management: Query listeners."""
    SYS_OAUTH_CLIENT_GET = "sysOAuthClientGet"
    """OAuth clients Management: Get OAuth clients."""
    SYS_OAUTH_CLIENT_CREATE = "sysOAuthClientCreate"
    """OAuth clients Management: Create OAuth clients."""
    SYS_OAUTH_CLIENT_UPDATE = "sysOAuthClientUpdate"
    """OAuth clients Management: Update OAuth clients."""
    SYS_OAUTH_CLIENT_DESTROY = "sysOAuthClientDestroy"
    """OAuth clients Management: Destroy OAuth clients."""
    SYS_OAUTH_CLIENT_QUERY = "sysOAuthClientQuery"
    """OAuth clients Management: Query OAuth clients."""
    SYS_OAUTH_GRANT_GET = "sysOAuthGrantGet"
    """Connected applications Management: Get connected applications."""
    SYS_OAUTH_GRANT_DESTROY = "sysOAuthGrantDestroy"
    """Connected applications Management: Destroy connected applications."""
    SYS_OAUTH_GRANT_QUERY = "sysOAuthGrantQuery"
    """Connected applications Management: Query connected applications."""
    SYS_OIDC_PROVIDER_GET = "sysOidcProviderGet"
    """Settings: Get oidc provider settings."""
    SYS_OIDC_PROVIDER_UPDATE = "sysOidcProviderUpdate"
    """Settings: Update oidc provider settings."""
    SYS_PASSKEY_GET = "sysPasskeyGet"
    """Passkeys Management: Get passkeys."""
    SYS_PASSKEY_CREATE = "sysPasskeyCreate"
    """Passkeys Management: Create passkeys."""
    SYS_PASSKEY_UPDATE = "sysPasskeyUpdate"
    """Passkeys Management: Update passkeys."""
    SYS_PASSKEY_DESTROY = "sysPasskeyDestroy"
    """Passkeys Management: Destroy passkeys."""
    SYS_PASSKEY_QUERY = "sysPasskeyQuery"
    """Passkeys Management: Query passkeys."""
    SYS_POLL_GET = "sysPollGet"
    """Polls Management: Get polls."""
    SYS_POLL_CREATE = "sysPollCreate"
    """Polls Management: Create polls."""
    SYS_POLL_UPDATE = "sysPollUpdate"
    """Polls Management: Update polls."""
    SYS_POLL_DESTROY = "sysPollDestroy"
    """Polls Management: Destroy polls."""
    SYS_POLL_QUERY = "sysPollQuery"
    """Polls Management: Query polls."""
    SYS_POLL_RESPONSE_GET = "sysPollResponseGet"
    """Poll responses Management: Get poll responses."""
    SYS_POLL_RESPONSE_CREATE = "sysPollResponseCreate"
    """Poll responses Management: Create poll responses."""
    SYS_POLL_RESPONSE_UPDATE = "sysPollResponseUpdate"
    """Poll responses Management: Update poll responses."""
    SYS_POLL_RESPONSE_DESTROY = "sysPollResponseDestroy"
    """Poll responses Management: Destroy poll responses."""
    SYS_POLL_RESPONSE_QUERY = "sysPollResponseQuery"
    """Poll responses Management: Query poll responses."""
    SYS_PUBLIC_KEY_GET = "sysPublicKeyGet"
    """Public keys Management: Get public keys."""
    SYS_PUBLIC_KEY_CREATE = "sysPublicKeyCreate"
    """Public keys Management: Create public keys."""
    SYS_PUBLIC_KEY_UPDATE = "sysPublicKeyUpdate"
    """Public keys Management: Update public keys."""
    SYS_PUBLIC_KEY_DESTROY = "sysPublicKeyDestroy"
    """Public keys Management: Destroy public keys."""
    SYS_PUBLIC_KEY_QUERY = "sysPublicKeyQuery"
    """Public keys Management: Query public keys."""
    SYS_PUBLIC_OPT_OUT_GET = "sysPublicOptOutGet"
    """Email opt-outs Management: Get email opt-outs."""
    SYS_PUBLIC_OPT_OUT_CREATE = "sysPublicOptOutCreate"
    """Email opt-outs Management: Create email opt-outs."""
    SYS_PUBLIC_OPT_OUT_UPDATE = "sysPublicOptOutUpdate"
    """Email opt-outs Management: Update email opt-outs."""
    SYS_PUBLIC_OPT_OUT_DESTROY = "sysPublicOptOutDestroy"
    """Email opt-outs Management: Destroy email opt-outs."""
    SYS_PUBLIC_OPT_OUT_QUERY = "sysPublicOptOutQuery"
    """Email opt-outs Management: Query email opt-outs."""
    SYS_QUEUED_MESSAGE_GET = "sysQueuedMessageGet"
    """Messages Management: Get messages."""
    SYS_QUEUED_MESSAGE_UPDATE = "sysQueuedMessageUpdate"
    """Messages Management: Update messages."""
    SYS_QUEUED_MESSAGE_DESTROY = "sysQueuedMessageDestroy"
    """Messages Management: Destroy messages."""
    SYS_QUEUED_MESSAGE_QUERY = "sysQueuedMessageQuery"
    """Messages Management: Query messages."""
    SYS_REPORT_SETTINGS_GET = "sysReportSettingsGet"
    """Settings: Get report settings settings."""
    SYS_REPORT_SETTINGS_UPDATE = "sysReportSettingsUpdate"
    """Settings: Update report settings settings."""
    SYS_ROLE_GET = "sysRoleGet"
    """Roles Management: Get roles."""
    SYS_ROLE_CREATE = "sysRoleCreate"
    """Roles Management: Create roles."""
    SYS_ROLE_UPDATE = "sysRoleUpdate"
    """Roles Management: Update roles."""
    SYS_ROLE_DESTROY = "sysRoleDestroy"
    """Roles Management: Destroy roles."""
    SYS_ROLE_QUERY = "sysRoleQuery"
    """Roles Management: Query roles."""
    SYS_SAFE_SENDER_GET = "sysSafeSenderGet"
    """Safe senders Management: Get safe senders."""
    SYS_SAFE_SENDER_CREATE = "sysSafeSenderCreate"
    """Safe senders Management: Create safe senders."""
    SYS_SAFE_SENDER_DESTROY = "sysSafeSenderDestroy"
    """Safe senders Management: Destroy safe senders."""
    SYS_SAFE_SENDER_QUERY = "sysSafeSenderQuery"
    """Safe senders Management: Query safe senders."""
    SYS_SEARCH_GET = "sysSearchGet"
    """Settings: Get search settings."""
    SYS_SEARCH_UPDATE = "sysSearchUpdate"
    """Settings: Update search settings."""
    SYS_SEARCH_STORE_GET = "sysSearchStoreGet"
    """Settings: Get search store settings."""
    SYS_SEARCH_STORE_UPDATE = "sysSearchStoreUpdate"
    """Settings: Update search store settings."""
    SYS_SECURITY_GET = "sysSecurityGet"
    """Settings: Get security settings."""
    SYS_SECURITY_UPDATE = "sysSecurityUpdate"
    """Settings: Update security settings."""
    SYS_SENDER_AUTH_GET = "sysSenderAuthGet"
    """Settings: Get sender auth settings."""
    SYS_SENDER_AUTH_UPDATE = "sysSenderAuthUpdate"
    """Settings: Update sender auth settings."""
    SYS_SHARING_GET = "sysSharingGet"
    """Settings: Get sharing settings."""
    SYS_SHARING_UPDATE = "sysSharingUpdate"
    """Settings: Update sharing settings."""
    SYS_SIEVE_SYSTEM_INTERPRETER_GET = "sysSieveSystemInterpreterGet"
    """Settings: Get sieve system interpreter settings."""
    SYS_SIEVE_SYSTEM_INTERPRETER_UPDATE = "sysSieveSystemInterpreterUpdate"
    """Settings: Update sieve system interpreter settings."""
    SYS_SIEVE_SYSTEM_SCRIPT_GET = "sysSieveSystemScriptGet"
    """Scripts Management: Get scripts."""
    SYS_SIEVE_SYSTEM_SCRIPT_CREATE = "sysSieveSystemScriptCreate"
    """Scripts Management: Create scripts."""
    SYS_SIEVE_SYSTEM_SCRIPT_UPDATE = "sysSieveSystemScriptUpdate"
    """Scripts Management: Update scripts."""
    SYS_SIEVE_SYSTEM_SCRIPT_DESTROY = "sysSieveSystemScriptDestroy"
    """Scripts Management: Destroy scripts."""
    SYS_SIEVE_SYSTEM_SCRIPT_QUERY = "sysSieveSystemScriptQuery"
    """Scripts Management: Query scripts."""
    SYS_SIEVE_USER_INTERPRETER_GET = "sysSieveUserInterpreterGet"
    """Settings: Get sieve user interpreter settings."""
    SYS_SIEVE_USER_INTERPRETER_UPDATE = "sysSieveUserInterpreterUpdate"
    """Settings: Update sieve user interpreter settings."""
    SYS_SIEVE_USER_SCRIPT_GET = "sysSieveUserScriptGet"
    """Scripts Management: Get scripts."""
    SYS_SIEVE_USER_SCRIPT_CREATE = "sysSieveUserScriptCreate"
    """Scripts Management: Create scripts."""
    SYS_SIEVE_USER_SCRIPT_UPDATE = "sysSieveUserScriptUpdate"
    """Scripts Management: Update scripts."""
    SYS_SIEVE_USER_SCRIPT_DESTROY = "sysSieveUserScriptDestroy"
    """Scripts Management: Destroy scripts."""
    SYS_SIEVE_USER_SCRIPT_QUERY = "sysSieveUserScriptQuery"
    """Scripts Management: Query scripts."""
    SYS_SMIME_TRUST_ANCHOR_GET = "sysSmimeTrustAnchorGet"
    """Trust anchors Management: Get trust anchors."""
    SYS_SMIME_TRUST_ANCHOR_CREATE = "sysSmimeTrustAnchorCreate"
    """Trust anchors Management: Create trust anchors."""
    SYS_SMIME_TRUST_ANCHOR_UPDATE = "sysSmimeTrustAnchorUpdate"
    """Trust anchors Management: Update trust anchors."""
    SYS_SMIME_TRUST_ANCHOR_DESTROY = "sysSmimeTrustAnchorDestroy"
    """Trust anchors Management: Destroy trust anchors."""
    SYS_SMIME_TRUST_ANCHOR_QUERY = "sysSmimeTrustAnchorQuery"
    """Trust anchors Management: Query trust anchors."""
    SYS_SPAM_AI_GET = "sysSpamAiGet"
    """Settings: Get spam ai settings."""
    SYS_SPAM_AI_UPDATE = "sysSpamAiUpdate"
    """Settings: Update spam ai settings."""
    SYS_SPAM_CLASSIFIER_GET = "sysSpamClassifierGet"
    """Settings: Get spam classifier settings."""
    SYS_SPAM_CLASSIFIER_UPDATE = "sysSpamClassifierUpdate"
    """Settings: Update spam classifier settings."""
    SYS_SPAM_DNSBL_SERVER_GET = "sysSpamDnsblServerGet"
    """Servers Management: Get servers."""
    SYS_SPAM_DNSBL_SERVER_CREATE = "sysSpamDnsblServerCreate"
    """Servers Management: Create servers."""
    SYS_SPAM_DNSBL_SERVER_UPDATE = "sysSpamDnsblServerUpdate"
    """Servers Management: Update servers."""
    SYS_SPAM_DNSBL_SERVER_DESTROY = "sysSpamDnsblServerDestroy"
    """Servers Management: Destroy servers."""
    SYS_SPAM_DNSBL_SERVER_QUERY = "sysSpamDnsblServerQuery"
    """Servers Management: Query servers."""
    SYS_SPAM_DNSBL_SETTINGS_GET = "sysSpamDnsblSettingsGet"
    """Settings: Get spam dnsbl settings settings."""
    SYS_SPAM_DNSBL_SETTINGS_UPDATE = "sysSpamDnsblSettingsUpdate"
    """Settings: Update spam dnsbl settings settings."""
    SYS_SPAM_FILE_EXTENSION_GET = "sysSpamFileExtensionGet"
    """Extensions Management: Get extensions."""
    SYS_SPAM_FILE_EXTENSION_CREATE = "sysSpamFileExtensionCreate"
    """Extensions Management: Create extensions."""
    SYS_SPAM_FILE_EXTENSION_UPDATE = "sysSpamFileExtensionUpdate"
    """Extensions Management: Update extensions."""
    SYS_SPAM_FILE_EXTENSION_DESTROY = "sysSpamFileExtensionDestroy"
    """Extensions Management: Destroy extensions."""
    SYS_SPAM_FILE_EXTENSION_QUERY = "sysSpamFileExtensionQuery"
    """Extensions Management: Query extensions."""
    SYS_SPAM_PYZOR_GET = "sysSpamPyzorGet"
    """Settings: Get spam pyzor settings."""
    SYS_SPAM_PYZOR_UPDATE = "sysSpamPyzorUpdate"
    """Settings: Update spam pyzor settings."""
    SYS_SPAM_RULE_GET = "sysSpamRuleGet"
    """Rules Management: Get rules."""
    SYS_SPAM_RULE_CREATE = "sysSpamRuleCreate"
    """Rules Management: Create rules."""
    SYS_SPAM_RULE_UPDATE = "sysSpamRuleUpdate"
    """Rules Management: Update rules."""
    SYS_SPAM_RULE_DESTROY = "sysSpamRuleDestroy"
    """Rules Management: Destroy rules."""
    SYS_SPAM_RULE_QUERY = "sysSpamRuleQuery"
    """Rules Management: Query rules."""
    SYS_SPAM_SETTINGS_GET = "sysSpamSettingsGet"
    """Settings: Get spam settings settings."""
    SYS_SPAM_SETTINGS_UPDATE = "sysSpamSettingsUpdate"
    """Settings: Update spam settings settings."""
    SYS_SPAM_TAG_GET = "sysSpamTagGet"
    """Tags Management: Get tags."""
    SYS_SPAM_TAG_CREATE = "sysSpamTagCreate"
    """Tags Management: Create tags."""
    SYS_SPAM_TAG_UPDATE = "sysSpamTagUpdate"
    """Tags Management: Update tags."""
    SYS_SPAM_TAG_DESTROY = "sysSpamTagDestroy"
    """Tags Management: Destroy tags."""
    SYS_SPAM_TAG_QUERY = "sysSpamTagQuery"
    """Tags Management: Query tags."""
    SYS_SPAM_TRAINING_SAMPLE_GET = "sysSpamTrainingSampleGet"
    """Samples Management: Get samples."""
    SYS_SPAM_TRAINING_SAMPLE_CREATE = "sysSpamTrainingSampleCreate"
    """Samples Management: Create samples."""
    SYS_SPAM_TRAINING_SAMPLE_DESTROY = "sysSpamTrainingSampleDestroy"
    """Samples Management: Destroy samples."""
    SYS_SPAM_TRAINING_SAMPLE_QUERY = "sysSpamTrainingSampleQuery"
    """Samples Management: Query samples."""
    SYS_SPF_REPORT_SETTINGS_GET = "sysSpfReportSettingsGet"
    """Settings: Get spf report settings settings."""
    SYS_SPF_REPORT_SETTINGS_UPDATE = "sysSpfReportSettingsUpdate"
    """Settings: Update spf report settings settings."""
    SYS_STORE_LOOKUP_GET = "sysStoreLookupGet"
    """Lookups Management: Get lookups."""
    SYS_STORE_LOOKUP_CREATE = "sysStoreLookupCreate"
    """Lookups Management: Create lookups."""
    SYS_STORE_LOOKUP_UPDATE = "sysStoreLookupUpdate"
    """Lookups Management: Update lookups."""
    SYS_STORE_LOOKUP_DESTROY = "sysStoreLookupDestroy"
    """Lookups Management: Destroy lookups."""
    SYS_STORE_LOOKUP_QUERY = "sysStoreLookupQuery"
    """Lookups Management: Query lookups."""
    SYS_SYMMETRIC_KEY_GET = "sysSymmetricKeyGet"
    """Keys Management: Get keys."""
    SYS_SYMMETRIC_KEY_CREATE = "sysSymmetricKeyCreate"
    """Keys Management: Create keys."""
    SYS_SYMMETRIC_KEY_UPDATE = "sysSymmetricKeyUpdate"
    """Keys Management: Update keys."""
    SYS_SYMMETRIC_KEY_DESTROY = "sysSymmetricKeyDestroy"
    """Keys Management: Destroy keys."""
    SYS_SYMMETRIC_KEY_QUERY = "sysSymmetricKeyQuery"
    """Keys Management: Query keys."""
    SYS_SYSTEM_SETTINGS_GET = "sysSystemSettingsGet"
    """Settings: Get system settings settings."""
    SYS_SYSTEM_SETTINGS_UPDATE = "sysSystemSettingsUpdate"
    """Settings: Update system settings settings."""
    TASK_CALENDAR_ALARM_EMAIL = "taskCalendarAlarmEmail"
    """Task: Calendar alarm e-mail."""
    TASK_CALENDAR_ALARM_NOTIFICATION = "taskCalendarAlarmNotification"
    """Task: Calendar alarm notification."""
    TASK_CALENDAR_ITIP_MESSAGE = "taskCalendarItipMessage"
    """Task: Calendar iTIP message."""
    TASK_MERGE_THREADS = "taskMergeThreads"
    """Task: Merge email threads."""
    TASK_DMARC_REPORT = "taskDmarcReport"
    """Task: Send DMARC report to remote server."""
    TASK_TLS_REPORT = "taskTlsReport"
    """Task: Send TLS report to remote server."""
    TASK_RESTORE_ARCHIVED_ITEM = "taskRestoreArchivedItem"
    """Task: Restore archived item."""
    TASK_DESTROY_ACCOUNT = "taskDestroyAccount"
    """Task: Destroy account and all associated data."""
    TASK_ACCOUNT_MAINTENANCE = "taskAccountMaintenance"
    """Task: Perform account maintenance operations."""
    TASK_TENANT_MAINTENANCE = "taskTenantMaintenance"
    """Task: Perform tenant maintenance operations."""
    TASK_STORE_MAINTENANCE = "taskStoreMaintenance"
    """Task: Perform store maintenance operations."""
    TASK_SPAM_FILTER_MAINTENANCE = "taskSpamFilterMaintenance"
    """Task: Perform spam filter maintenance operations."""
    TASK_ACME_RENEWAL = "taskAcmeRenewal"
    """Task: Perform ACME certificate renewal for a domain."""
    TASK_DKIM_MANAGEMENT = "taskDkimManagement"
    """Task: Perform DKIM key rotation for a domain."""
    TASK_DNS_MANAGEMENT = "taskDnsManagement"
    """Task: Perform DNS management for a domain."""
    TASK_SHARE_REVOKE_CLEANUP = "taskShareRevokeCleanup"
    """Task: Remove per-user data left behind by a revoked share."""
    TASK_DMARC_REPORT_WINDOW = "taskDmarcReportWindow"
    """Task: Create the DMARC aggregate reports of an ended window."""
    TASK_TLS_REPORT_WINDOW = "taskTlsReportWindow"
    """Task: Create the TLS aggregate reports of an ended window."""
    TASK_EXTERNAL_PUBLIC_KEY_MAINTENANCE = "taskExternalPublicKeyMaintenance"
    """Task: Fetch external public keys and recheck S/MIME certificates."""
    TASK_BLOB_RECODE = "taskBlobRecode"
    """Task: Rewrite stored blobs with new compression and encryption settings."""
    TASK_BOOKING_MESSAGE = "taskBookingMessage"
    """Task: Send a booking reminder."""
    TASK_BOOKING_TIMEOUT = "taskBookingTimeout"
    """
    Task: Release a booking that was not verified, approved or rescheduled in time.
    """
    TASK_POLL_MESSAGE = "taskPollMessage"
    """
    Task: Send poll reminders and digests, close polls at their deadline and clean up
    votes and holds.
    """
    SYS_TASK_GET = "sysTaskGet"
    """Tasks Management: Get tasks."""
    SYS_TASK_CREATE = "sysTaskCreate"
    """Tasks Management: Create tasks."""
    SYS_TASK_UPDATE = "sysTaskUpdate"
    """Tasks Management: Update tasks."""
    SYS_TASK_DESTROY = "sysTaskDestroy"
    """Tasks Management: Destroy tasks."""
    SYS_TASK_QUERY = "sysTaskQuery"
    """Tasks Management: Query tasks."""
    SYS_TASK_MANAGER_GET = "sysTaskManagerGet"
    """Settings: Get task manager settings."""
    SYS_TASK_MANAGER_UPDATE = "sysTaskManagerUpdate"
    """Settings: Update task manager settings."""
    SYS_TENANT_GET = "sysTenantGet"
    """Tenants Management: Get tenants."""
    SYS_TENANT_CREATE = "sysTenantCreate"
    """Tenants Management: Create tenants."""
    SYS_TENANT_UPDATE = "sysTenantUpdate"
    """Tenants Management: Update tenants."""
    SYS_TENANT_DESTROY = "sysTenantDestroy"
    """Tenants Management: Destroy tenants."""
    SYS_TENANT_QUERY = "sysTenantQuery"
    """Tenants Management: Query tenants."""
    SYS_TLS_EXTERNAL_REPORT_GET = "sysTlsExternalReportGet"
    """Reports Management: Get reports."""
    SYS_TLS_EXTERNAL_REPORT_DESTROY = "sysTlsExternalReportDestroy"
    """Reports Management: Destroy reports."""
    SYS_TLS_EXTERNAL_REPORT_QUERY = "sysTlsExternalReportQuery"
    """Reports Management: Query reports."""
    SYS_TLS_INTERNAL_REPORT_GET = "sysTlsInternalReportGet"
    """Reports Management: Get reports."""
    SYS_TLS_INTERNAL_REPORT_UPDATE = "sysTlsInternalReportUpdate"
    """Reports Management: Update reports."""
    SYS_TLS_INTERNAL_REPORT_DESTROY = "sysTlsInternalReportDestroy"
    """Reports Management: Destroy reports."""
    SYS_TLS_INTERNAL_REPORT_QUERY = "sysTlsInternalReportQuery"
    """Reports Management: Query reports."""
    SYS_TLS_REPORT_SETTINGS_GET = "sysTlsReportSettingsGet"
    """Settings: Get tls report settings settings."""
    SYS_TLS_REPORT_SETTINGS_UPDATE = "sysTlsReportSettingsUpdate"
    """Settings: Update tls report settings settings."""
    SYS_TRACE_GET = "sysTraceGet"
    """Traces Management: Get traces."""
    SYS_TRACE_QUERY = "sysTraceQuery"
    """Traces Management: Query traces."""
    SYS_TRACER_GET = "sysTracerGet"
    """Tracers Management: Get tracers."""
    SYS_TRACER_CREATE = "sysTracerCreate"
    """Tracers Management: Create tracers."""
    SYS_TRACER_UPDATE = "sysTracerUpdate"
    """Tracers Management: Update tracers."""
    SYS_TRACER_DESTROY = "sysTracerDestroy"
    """Tracers Management: Destroy tracers."""
    SYS_TRACER_QUERY = "sysTracerQuery"
    """Tracers Management: Query tracers."""
    SYS_TRACING_STORE_GET = "sysTracingStoreGet"
    """Settings: Get tracing store settings."""
    SYS_TRACING_STORE_UPDATE = "sysTracingStoreUpdate"
    """Settings: Update tracing store settings."""
    SYS_VIDEO_PROVIDER_GET = "sysVideoProviderGet"
    """Video providers Management: Get video providers."""
    SYS_VIDEO_PROVIDER_CREATE = "sysVideoProviderCreate"
    """Video providers Management: Create video providers."""
    SYS_VIDEO_PROVIDER_UPDATE = "sysVideoProviderUpdate"
    """Video providers Management: Update video providers."""
    SYS_VIDEO_PROVIDER_DESTROY = "sysVideoProviderDestroy"
    """Video providers Management: Destroy video providers."""
    SYS_VIDEO_PROVIDER_QUERY = "sysVideoProviderQuery"
    """Video providers Management: Query video providers."""
    SYS_WEB_DAV_GET = "sysWebDavGet"
    """Settings: Get web dav settings."""
    SYS_WEB_DAV_UPDATE = "sysWebDavUpdate"
    """Settings: Update web dav settings."""
    SYS_WEB_HOOK_GET = "sysWebHookGet"
    """Webhooks Management: Get webhooks."""
    SYS_WEB_HOOK_CREATE = "sysWebHookCreate"
    """Webhooks Management: Create webhooks."""
    SYS_WEB_HOOK_UPDATE = "sysWebHookUpdate"
    """Webhooks Management: Update webhooks."""
    SYS_WEB_HOOK_DESTROY = "sysWebHookDestroy"
    """Webhooks Management: Destroy webhooks."""
    SYS_WEB_HOOK_QUERY = "sysWebHookQuery"
    """Webhooks Management: Query webhooks."""


class PollEditPolicy(StrEnum):
    OWN = "own"
    """Their own."""
    NONE = "none"
    """None; votes are final."""
    ANY = "any"
    """Any response, for shared devices."""


class PollEmailMode(StrEnum):
    REQUIRED = "required"
    """Required."""
    OPTIONAL = "optional"
    """Optional."""
    OFF = "off"
    """
    Not asked.

    Voters are not asked for an email address, but their names are still shown to the
    organizer and to other voters.
    """


class PollNotifyMode(StrEnum):
    EACH = "each"
    """Every new or changed vote."""
    DIGEST = "digest"
    """Digest."""
    OFF = "off"
    """Off."""


class PollParticipation(StrEnum):
    OPEN_LINK = "openLink"
    """Anyone with the link."""
    INVITED_ONLY = "invitedOnly"
    """Invited participants only."""


class PostgreSqlRecyclingMethod(StrEnum):
    FAST = "fast"
    """Fast recycling method."""
    VERIFIED = "verified"
    """Verified recycling method."""
    CLEAN = "clean"
    """Clean recycling method."""


class PublicKeyCapability(StrEnum):
    AEAD = "aead"
    """Authenticated encryption."""
    POST_QUANTUM = "postQuantum"
    """Post-quantum."""


class PublicKeyKind(StrEnum):
    OPEN_PGP = "openPgp"
    """OpenPGP."""
    SMIME = "smime"
    """S/MIME."""


class PublicLinkKind(StrEnum):
    PRIVACY = "privacy"
    """Privacy notice."""
    IMPRINT = "imprint"
    """Imprint."""
    TERMS = "terms"
    """Terms of service."""
    ACCESSIBILITY = "accessibility"
    """Accessibility statement."""
    COOKIES = "cookies"
    """Cookie policy."""
    SUPPORT = "support"
    """Support."""
    CONTACT = "contact"
    """Contact."""
    ABUSE = "abuse"
    """Abuse contact."""
    OTHER = "other"
    """Other."""


class RedisProtocol(StrEnum):
    RESP2 = "resp2"
    """RESP2."""
    RESP3 = "resp3"
    """RESP3."""


class SpfAuthResult(StrEnum):
    NONE = "none"
    """No SPF record found."""
    NEUTRAL = "neutral"
    """SPF record returned neutral."""
    PASS = "pass"
    """SPF check passed."""
    FAIL = "fail"
    """SPF check failed (hard fail)."""
    SOFT_FAIL = "softFail"
    """SPF check returned soft fail."""
    TEMP_ERROR = "tempError"
    """Temporary error during SPF check."""
    PERM_ERROR = "permError"
    """Permanent error in SPF record."""


class SpfDomainScope(StrEnum):
    HELO = "helo"
    """SPF check performed on HELO/EHLO identity."""
    MAIL_FROM = "mailFrom"
    """SPF check performed on MAIL FROM identity."""
    UNSPECIFIED = "unspecified"
    """Scope not specified."""


class TimeZone(StrEnum):
    AFRICA_ABIDJAN = "Africa/Abidjan"
    """Africa/Abidjan."""
    AFRICA_ACCRA = "Africa/Accra"
    """Africa/Accra."""
    AFRICA_ADDIS_ABABA = "Africa/Addis_Ababa"
    """Africa/Addis Ababa."""
    AFRICA_ALGIERS = "Africa/Algiers"
    """Africa/Algiers."""
    AFRICA_ASMARA = "Africa/Asmara"
    """Africa/Asmara."""
    AFRICA_ASMERA = "Africa/Asmera"
    """Africa/Asmera."""
    AFRICA_BAMAKO = "Africa/Bamako"
    """Africa/Bamako."""
    AFRICA_BANGUI = "Africa/Bangui"
    """Africa/Bangui."""
    AFRICA_BANJUL = "Africa/Banjul"
    """Africa/Banjul."""
    AFRICA_BISSAU = "Africa/Bissau"
    """Africa/Bissau."""
    AFRICA_BLANTYRE = "Africa/Blantyre"
    """Africa/Blantyre."""
    AFRICA_BRAZZAVILLE = "Africa/Brazzaville"
    """Africa/Brazzaville."""
    AFRICA_BUJUMBURA = "Africa/Bujumbura"
    """Africa/Bujumbura."""
    AFRICA_CAIRO = "Africa/Cairo"
    """Africa/Cairo."""
    AFRICA_CASABLANCA = "Africa/Casablanca"
    """Africa/Casablanca."""
    AFRICA_CEUTA = "Africa/Ceuta"
    """Africa/Ceuta."""
    AFRICA_CONAKRY = "Africa/Conakry"
    """Africa/Conakry."""
    AFRICA_DAKAR = "Africa/Dakar"
    """Africa/Dakar."""
    AFRICA_DAR_ES_SALAAM = "Africa/Dar_es_Salaam"
    """Africa/Dar es Salaam."""
    AFRICA_DJIBOUTI = "Africa/Djibouti"
    """Africa/Djibouti."""
    AFRICA_DOUALA = "Africa/Douala"
    """Africa/Douala."""
    AFRICA_EL_AAIUN = "Africa/El_Aaiun"
    """Africa/El Aaiun."""
    AFRICA_FREETOWN = "Africa/Freetown"
    """Africa/Freetown."""
    AFRICA_GABORONE = "Africa/Gaborone"
    """Africa/Gaborone."""
    AFRICA_HARARE = "Africa/Harare"
    """Africa/Harare."""
    AFRICA_JOHANNESBURG = "Africa/Johannesburg"
    """Africa/Johannesburg."""
    AFRICA_JUBA = "Africa/Juba"
    """Africa/Juba."""
    AFRICA_KAMPALA = "Africa/Kampala"
    """Africa/Kampala."""
    AFRICA_KHARTOUM = "Africa/Khartoum"
    """Africa/Khartoum."""
    AFRICA_KIGALI = "Africa/Kigali"
    """Africa/Kigali."""
    AFRICA_KINSHASA = "Africa/Kinshasa"
    """Africa/Kinshasa."""
    AFRICA_LAGOS = "Africa/Lagos"
    """Africa/Lagos."""
    AFRICA_LIBREVILLE = "Africa/Libreville"
    """Africa/Libreville."""
    AFRICA_LOME = "Africa/Lome"
    """Africa/Lome."""
    AFRICA_LUANDA = "Africa/Luanda"
    """Africa/Luanda."""
    AFRICA_LUBUMBASHI = "Africa/Lubumbashi"
    """Africa/Lubumbashi."""
    AFRICA_LUSAKA = "Africa/Lusaka"
    """Africa/Lusaka."""
    AFRICA_MALABO = "Africa/Malabo"
    """Africa/Malabo."""
    AFRICA_MAPUTO = "Africa/Maputo"
    """Africa/Maputo."""
    AFRICA_MASERU = "Africa/Maseru"
    """Africa/Maseru."""
    AFRICA_MBABANE = "Africa/Mbabane"
    """Africa/Mbabane."""
    AFRICA_MOGADISHU = "Africa/Mogadishu"
    """Africa/Mogadishu."""
    AFRICA_MONROVIA = "Africa/Monrovia"
    """Africa/Monrovia."""
    AFRICA_NAIROBI = "Africa/Nairobi"
    """Africa/Nairobi."""
    AFRICA_NDJAMENA = "Africa/Ndjamena"
    """Africa/Ndjamena."""
    AFRICA_NIAMEY = "Africa/Niamey"
    """Africa/Niamey."""
    AFRICA_NOUAKCHOTT = "Africa/Nouakchott"
    """Africa/Nouakchott."""
    AFRICA_OUAGADOUGOU = "Africa/Ouagadougou"
    """Africa/Ouagadougou."""
    AFRICA_PORTO_NOVO = "Africa/Porto-Novo"
    """Africa/Porto-Novo."""
    AFRICA_SAO_TOME = "Africa/Sao_Tome"
    """Africa/Sao Tome."""
    AFRICA_TIMBUKTU = "Africa/Timbuktu"
    """Africa/Timbuktu."""
    AFRICA_TRIPOLI = "Africa/Tripoli"
    """Africa/Tripoli."""
    AFRICA_TUNIS = "Africa/Tunis"
    """Africa/Tunis."""
    AFRICA_WINDHOEK = "Africa/Windhoek"
    """Africa/Windhoek."""
    AMERICA_ADAK = "America/Adak"
    """America/Adak."""
    AMERICA_ANCHORAGE = "America/Anchorage"
    """America/Anchorage."""
    AMERICA_ANGUILLA = "America/Anguilla"
    """America/Anguilla."""
    AMERICA_ANTIGUA = "America/Antigua"
    """America/Antigua."""
    AMERICA_ARAGUAINA = "America/Araguaina"
    """America/Araguaina."""
    AMERICA_ARGENTINA_BUENOS_AIRES = "America/Argentina/Buenos_Aires"
    """America/Argentina/Buenos Aires."""
    AMERICA_ARGENTINA_CATAMARCA = "America/Argentina/Catamarca"
    """America/Argentina/Catamarca."""
    AMERICA_ARGENTINA_COMOD_RIVADAVIA = "America/Argentina/ComodRivadavia"
    """America/Argentina/ComodRivadavia."""
    AMERICA_ARGENTINA_CORDOBA = "America/Argentina/Cordoba"
    """America/Argentina/Cordoba."""
    AMERICA_ARGENTINA_JUJUY = "America/Argentina/Jujuy"
    """America/Argentina/Jujuy."""
    AMERICA_ARGENTINA_LA_RIOJA = "America/Argentina/La_Rioja"
    """America/Argentina/La Rioja."""
    AMERICA_ARGENTINA_MENDOZA = "America/Argentina/Mendoza"
    """America/Argentina/Mendoza."""
    AMERICA_ARGENTINA_RIO_GALLEGOS = "America/Argentina/Rio_Gallegos"
    """America/Argentina/Rio Gallegos."""
    AMERICA_ARGENTINA_SALTA = "America/Argentina/Salta"
    """America/Argentina/Salta."""
    AMERICA_ARGENTINA_SAN_JUAN = "America/Argentina/San_Juan"
    """America/Argentina/San Juan."""
    AMERICA_ARGENTINA_SAN_LUIS = "America/Argentina/San_Luis"
    """America/Argentina/San Luis."""
    AMERICA_ARGENTINA_TUCUMAN = "America/Argentina/Tucuman"
    """America/Argentina/Tucuman."""
    AMERICA_ARGENTINA_USHUAIA = "America/Argentina/Ushuaia"
    """America/Argentina/Ushuaia."""
    AMERICA_ARUBA = "America/Aruba"
    """America/Aruba."""
    AMERICA_ASUNCION = "America/Asuncion"
    """America/Asuncion."""
    AMERICA_ATIKOKAN = "America/Atikokan"
    """America/Atikokan."""
    AMERICA_ATKA = "America/Atka"
    """America/Atka."""
    AMERICA_BAHIA = "America/Bahia"
    """America/Bahia."""
    AMERICA_BAHIA_BANDERAS = "America/Bahia_Banderas"
    """America/Bahia Banderas."""
    AMERICA_BARBADOS = "America/Barbados"
    """America/Barbados."""
    AMERICA_BELEM = "America/Belem"
    """America/Belem."""
    AMERICA_BELIZE = "America/Belize"
    """America/Belize."""
    AMERICA_BLANC_SABLON = "America/Blanc-Sablon"
    """America/Blanc-Sablon."""
    AMERICA_BOA_VISTA = "America/Boa_Vista"
    """America/Boa Vista."""
    AMERICA_BOGOTA = "America/Bogota"
    """America/Bogota."""
    AMERICA_BOISE = "America/Boise"
    """America/Boise."""
    AMERICA_BUENOS_AIRES = "America/Buenos_Aires"
    """America/Buenos Aires."""
    AMERICA_CAMBRIDGE_BAY = "America/Cambridge_Bay"
    """America/Cambridge Bay."""
    AMERICA_CAMPO_GRANDE = "America/Campo_Grande"
    """America/Campo Grande."""
    AMERICA_CANCUN = "America/Cancun"
    """America/Cancun."""
    AMERICA_CARACAS = "America/Caracas"
    """America/Caracas."""
    AMERICA_CATAMARCA = "America/Catamarca"
    """America/Catamarca."""
    AMERICA_CAYENNE = "America/Cayenne"
    """America/Cayenne."""
    AMERICA_CAYMAN = "America/Cayman"
    """America/Cayman."""
    AMERICA_CHICAGO = "America/Chicago"
    """America/Chicago."""
    AMERICA_CHIHUAHUA = "America/Chihuahua"
    """America/Chihuahua."""
    AMERICA_CIUDAD_JUAREZ = "America/Ciudad_Juarez"
    """America/Ciudad Juarez."""
    AMERICA_CORAL_HARBOUR = "America/Coral_Harbour"
    """America/Coral Harbour."""
    AMERICA_CORDOBA = "America/Cordoba"
    """America/Cordoba."""
    AMERICA_COSTA_RICA = "America/Costa_Rica"
    """America/Costa Rica."""
    AMERICA_COYHAIQUE = "America/Coyhaique"
    """America/Coyhaique."""
    AMERICA_CRESTON = "America/Creston"
    """America/Creston."""
    AMERICA_CUIABA = "America/Cuiaba"
    """America/Cuiaba."""
    AMERICA_CURACAO = "America/Curacao"
    """America/Curacao."""
    AMERICA_DANMARKSHAVN = "America/Danmarkshavn"
    """America/Danmarkshavn."""
    AMERICA_DAWSON = "America/Dawson"
    """America/Dawson."""
    AMERICA_DAWSON_CREEK = "America/Dawson_Creek"
    """America/Dawson Creek."""
    AMERICA_DENVER = "America/Denver"
    """America/Denver."""
    AMERICA_DETROIT = "America/Detroit"
    """America/Detroit."""
    AMERICA_DOMINICA = "America/Dominica"
    """America/Dominica."""
    AMERICA_EDMONTON = "America/Edmonton"
    """America/Edmonton."""
    AMERICA_EIRUNEPE = "America/Eirunepe"
    """America/Eirunepe."""
    AMERICA_EL_SALVADOR = "America/El_Salvador"
    """America/El Salvador."""
    AMERICA_ENSENADA = "America/Ensenada"
    """America/Ensenada."""
    AMERICA_FORT_NELSON = "America/Fort_Nelson"
    """America/Fort Nelson."""
    AMERICA_FORT_WAYNE = "America/Fort_Wayne"
    """America/Fort Wayne."""
    AMERICA_FORTALEZA = "America/Fortaleza"
    """America/Fortaleza."""
    AMERICA_GLACE_BAY = "America/Glace_Bay"
    """America/Glace Bay."""
    AMERICA_GODTHAB = "America/Godthab"
    """America/Godthab."""
    AMERICA_GOOSE_BAY = "America/Goose_Bay"
    """America/Goose Bay."""
    AMERICA_GRAND_TURK = "America/Grand_Turk"
    """America/Grand Turk."""
    AMERICA_GRENADA = "America/Grenada"
    """America/Grenada."""
    AMERICA_GUADELOUPE = "America/Guadeloupe"
    """America/Guadeloupe."""
    AMERICA_GUATEMALA = "America/Guatemala"
    """America/Guatemala."""
    AMERICA_GUAYAQUIL = "America/Guayaquil"
    """America/Guayaquil."""
    AMERICA_GUYANA = "America/Guyana"
    """America/Guyana."""
    AMERICA_HALIFAX = "America/Halifax"
    """America/Halifax."""
    AMERICA_HAVANA = "America/Havana"
    """America/Havana."""
    AMERICA_HERMOSILLO = "America/Hermosillo"
    """America/Hermosillo."""
    AMERICA_INDIANA_INDIANAPOLIS = "America/Indiana/Indianapolis"
    """America/Indiana/Indianapolis."""
    AMERICA_INDIANA_KNOX = "America/Indiana/Knox"
    """America/Indiana/Knox."""
    AMERICA_INDIANA_MARENGO = "America/Indiana/Marengo"
    """America/Indiana/Marengo."""
    AMERICA_INDIANA_PETERSBURG = "America/Indiana/Petersburg"
    """America/Indiana/Petersburg."""
    AMERICA_INDIANA_TELL_CITY = "America/Indiana/Tell_City"
    """America/Indiana/Tell City."""
    AMERICA_INDIANA_VEVAY = "America/Indiana/Vevay"
    """America/Indiana/Vevay."""
    AMERICA_INDIANA_VINCENNES = "America/Indiana/Vincennes"
    """America/Indiana/Vincennes."""
    AMERICA_INDIANA_WINAMAC = "America/Indiana/Winamac"
    """America/Indiana/Winamac."""
    AMERICA_INDIANAPOLIS = "America/Indianapolis"
    """America/Indianapolis."""
    AMERICA_INUVIK = "America/Inuvik"
    """America/Inuvik."""
    AMERICA_IQALUIT = "America/Iqaluit"
    """America/Iqaluit."""
    AMERICA_JAMAICA = "America/Jamaica"
    """America/Jamaica."""
    AMERICA_JUJUY = "America/Jujuy"
    """America/Jujuy."""
    AMERICA_JUNEAU = "America/Juneau"
    """America/Juneau."""
    AMERICA_KENTUCKY_LOUISVILLE = "America/Kentucky/Louisville"
    """America/Kentucky/Louisville."""
    AMERICA_KENTUCKY_MONTICELLO = "America/Kentucky/Monticello"
    """America/Kentucky/Monticello."""
    AMERICA_KNOX_IN = "America/Knox_IN"
    """America/Knox IN."""
    AMERICA_KRALENDIJK = "America/Kralendijk"
    """America/Kralendijk."""
    AMERICA_LA_PAZ = "America/La_Paz"
    """America/La Paz."""
    AMERICA_LIMA = "America/Lima"
    """America/Lima."""
    AMERICA_LOS_ANGELES = "America/Los_Angeles"
    """America/Los Angeles."""
    AMERICA_LOUISVILLE = "America/Louisville"
    """America/Louisville."""
    AMERICA_LOWER_PRINCES = "America/Lower_Princes"
    """America/Lower Princes."""
    AMERICA_MACEIO = "America/Maceio"
    """America/Maceio."""
    AMERICA_MANAGUA = "America/Managua"
    """America/Managua."""
    AMERICA_MANAUS = "America/Manaus"
    """America/Manaus."""
    AMERICA_MARIGOT = "America/Marigot"
    """America/Marigot."""
    AMERICA_MARTINIQUE = "America/Martinique"
    """America/Martinique."""
    AMERICA_MATAMOROS = "America/Matamoros"
    """America/Matamoros."""
    AMERICA_MAZATLAN = "America/Mazatlan"
    """America/Mazatlan."""
    AMERICA_MENDOZA = "America/Mendoza"
    """America/Mendoza."""
    AMERICA_MENOMINEE = "America/Menominee"
    """America/Menominee."""
    AMERICA_MERIDA = "America/Merida"
    """America/Merida."""
    AMERICA_METLAKATLA = "America/Metlakatla"
    """America/Metlakatla."""
    AMERICA_MEXICO_CITY = "America/Mexico_City"
    """America/Mexico City."""
    AMERICA_MIQUELON = "America/Miquelon"
    """America/Miquelon."""
    AMERICA_MONCTON = "America/Moncton"
    """America/Moncton."""
    AMERICA_MONTERREY = "America/Monterrey"
    """America/Monterrey."""
    AMERICA_MONTEVIDEO = "America/Montevideo"
    """America/Montevideo."""
    AMERICA_MONTREAL = "America/Montreal"
    """America/Montreal."""
    AMERICA_MONTSERRAT = "America/Montserrat"
    """America/Montserrat."""
    AMERICA_NASSAU = "America/Nassau"
    """America/Nassau."""
    AMERICA_NEW_YORK = "America/New_York"
    """America/New York."""
    AMERICA_NIPIGON = "America/Nipigon"
    """America/Nipigon."""
    AMERICA_NOME = "America/Nome"
    """America/Nome."""
    AMERICA_NORONHA = "America/Noronha"
    """America/Noronha."""
    AMERICA_NORTH_DAKOTA_BEULAH = "America/North_Dakota/Beulah"
    """America/North Dakota/Beulah."""
    AMERICA_NORTH_DAKOTA_CENTER = "America/North_Dakota/Center"
    """America/North Dakota/Center."""
    AMERICA_NORTH_DAKOTA_NEW_SALEM = "America/North_Dakota/New_Salem"
    """America/North Dakota/New Salem."""
    AMERICA_NUUK = "America/Nuuk"
    """America/Nuuk."""
    AMERICA_OJINAGA = "America/Ojinaga"
    """America/Ojinaga."""
    AMERICA_PANAMA = "America/Panama"
    """America/Panama."""
    AMERICA_PANGNIRTUNG = "America/Pangnirtung"
    """America/Pangnirtung."""
    AMERICA_PARAMARIBO = "America/Paramaribo"
    """America/Paramaribo."""
    AMERICA_PHOENIX = "America/Phoenix"
    """America/Phoenix."""
    AMERICA_PORT_AU_PRINCE = "America/Port-au-Prince"
    """America/Port-au-Prince."""
    AMERICA_PORT_OF_SPAIN = "America/Port_of_Spain"
    """America/Port of Spain."""
    AMERICA_PORTO_ACRE = "America/Porto_Acre"
    """America/Porto Acre."""
    AMERICA_PORTO_VELHO = "America/Porto_Velho"
    """America/Porto Velho."""
    AMERICA_PUERTO_RICO = "America/Puerto_Rico"
    """America/Puerto Rico."""
    AMERICA_PUNTA_ARENAS = "America/Punta_Arenas"
    """America/Punta Arenas."""
    AMERICA_RAINY_RIVER = "America/Rainy_River"
    """America/Rainy River."""
    AMERICA_RANKIN_INLET = "America/Rankin_Inlet"
    """America/Rankin Inlet."""
    AMERICA_RECIFE = "America/Recife"
    """America/Recife."""
    AMERICA_REGINA = "America/Regina"
    """America/Regina."""
    AMERICA_RESOLUTE = "America/Resolute"
    """America/Resolute."""
    AMERICA_RIO_BRANCO = "America/Rio_Branco"
    """America/Rio Branco."""
    AMERICA_ROSARIO = "America/Rosario"
    """America/Rosario."""
    AMERICA_SANTA_ISABEL = "America/Santa_Isabel"
    """America/Santa Isabel."""
    AMERICA_SANTAREM = "America/Santarem"
    """America/Santarem."""
    AMERICA_SANTIAGO = "America/Santiago"
    """America/Santiago."""
    AMERICA_SANTO_DOMINGO = "America/Santo_Domingo"
    """America/Santo Domingo."""
    AMERICA_SAO_PAULO = "America/Sao_Paulo"
    """America/Sao Paulo."""
    AMERICA_SCORESBYSUND = "America/Scoresbysund"
    """America/Scoresbysund."""
    AMERICA_SHIPROCK = "America/Shiprock"
    """America/Shiprock."""
    AMERICA_SITKA = "America/Sitka"
    """America/Sitka."""
    AMERICA_ST_BARTHELEMY = "America/St_Barthelemy"
    """America/St Barthelemy."""
    AMERICA_ST_JOHNS = "America/St_Johns"
    """America/St Johns."""
    AMERICA_ST_KITTS = "America/St_Kitts"
    """America/St Kitts."""
    AMERICA_ST_LUCIA = "America/St_Lucia"
    """America/St Lucia."""
    AMERICA_ST_THOMAS = "America/St_Thomas"
    """America/St Thomas."""
    AMERICA_ST_VINCENT = "America/St_Vincent"
    """America/St Vincent."""
    AMERICA_SWIFT_CURRENT = "America/Swift_Current"
    """America/Swift Current."""
    AMERICA_TEGUCIGALPA = "America/Tegucigalpa"
    """America/Tegucigalpa."""
    AMERICA_THULE = "America/Thule"
    """America/Thule."""
    AMERICA_THUNDER_BAY = "America/Thunder_Bay"
    """America/Thunder Bay."""
    AMERICA_TIJUANA = "America/Tijuana"
    """America/Tijuana."""
    AMERICA_TORONTO = "America/Toronto"
    """America/Toronto."""
    AMERICA_TORTOLA = "America/Tortola"
    """America/Tortola."""
    AMERICA_VANCOUVER = "America/Vancouver"
    """America/Vancouver."""
    AMERICA_VIRGIN = "America/Virgin"
    """America/Virgin."""
    AMERICA_WHITEHORSE = "America/Whitehorse"
    """America/Whitehorse."""
    AMERICA_WINNIPEG = "America/Winnipeg"
    """America/Winnipeg."""
    AMERICA_YAKUTAT = "America/Yakutat"
    """America/Yakutat."""
    AMERICA_YELLOWKNIFE = "America/Yellowknife"
    """America/Yellowknife."""
    ANTARCTICA_CASEY = "Antarctica/Casey"
    """Antarctica/Casey."""
    ANTARCTICA_DAVIS = "Antarctica/Davis"
    """Antarctica/Davis."""
    ANTARCTICA_DUMONT_DURVILLE = "Antarctica/DumontDUrville"
    """Antarctica/DumontDUrville."""
    ANTARCTICA_MACQUARIE = "Antarctica/Macquarie"
    """Antarctica/Macquarie."""
    ANTARCTICA_MAWSON = "Antarctica/Mawson"
    """Antarctica/Mawson."""
    ANTARCTICA_MC_MURDO = "Antarctica/McMurdo"
    """Antarctica/McMurdo."""
    ANTARCTICA_PALMER = "Antarctica/Palmer"
    """Antarctica/Palmer."""
    ANTARCTICA_ROTHERA = "Antarctica/Rothera"
    """Antarctica/Rothera."""
    ANTARCTICA_SOUTH_POLE = "Antarctica/South_Pole"
    """Antarctica/South Pole."""
    ANTARCTICA_SYOWA = "Antarctica/Syowa"
    """Antarctica/Syowa."""
    ANTARCTICA_TROLL = "Antarctica/Troll"
    """Antarctica/Troll."""
    ANTARCTICA_VOSTOK = "Antarctica/Vostok"
    """Antarctica/Vostok."""
    ARCTIC_LONGYEARBYEN = "Arctic/Longyearbyen"
    """Arctic/Longyearbyen."""
    ASIA_ADEN = "Asia/Aden"
    """Asia/Aden."""
    ASIA_ALMATY = "Asia/Almaty"
    """Asia/Almaty."""
    ASIA_AMMAN = "Asia/Amman"
    """Asia/Amman."""
    ASIA_ANADYR = "Asia/Anadyr"
    """Asia/Anadyr."""
    ASIA_AQTAU = "Asia/Aqtau"
    """Asia/Aqtau."""
    ASIA_AQTOBE = "Asia/Aqtobe"
    """Asia/Aqtobe."""
    ASIA_ASHGABAT = "Asia/Ashgabat"
    """Asia/Ashgabat."""
    ASIA_ASHKHABAD = "Asia/Ashkhabad"
    """Asia/Ashkhabad."""
    ASIA_ATYRAU = "Asia/Atyrau"
    """Asia/Atyrau."""
    ASIA_BAGHDAD = "Asia/Baghdad"
    """Asia/Baghdad."""
    ASIA_BAHRAIN = "Asia/Bahrain"
    """Asia/Bahrain."""
    ASIA_BAKU = "Asia/Baku"
    """Asia/Baku."""
    ASIA_BANGKOK = "Asia/Bangkok"
    """Asia/Bangkok."""
    ASIA_BARNAUL = "Asia/Barnaul"
    """Asia/Barnaul."""
    ASIA_BEIRUT = "Asia/Beirut"
    """Asia/Beirut."""
    ASIA_BISHKEK = "Asia/Bishkek"
    """Asia/Bishkek."""
    ASIA_BRUNEI = "Asia/Brunei"
    """Asia/Brunei."""
    ASIA_CALCUTTA = "Asia/Calcutta"
    """Asia/Calcutta."""
    ASIA_CHITA = "Asia/Chita"
    """Asia/Chita."""
    ASIA_CHOIBALSAN = "Asia/Choibalsan"
    """Asia/Choibalsan."""
    ASIA_CHONGQING = "Asia/Chongqing"
    """Asia/Chongqing."""
    ASIA_CHUNGKING = "Asia/Chungking"
    """Asia/Chungking."""
    ASIA_COLOMBO = "Asia/Colombo"
    """Asia/Colombo."""
    ASIA_DACCA = "Asia/Dacca"
    """Asia/Dacca."""
    ASIA_DAMASCUS = "Asia/Damascus"
    """Asia/Damascus."""
    ASIA_DHAKA = "Asia/Dhaka"
    """Asia/Dhaka."""
    ASIA_DILI = "Asia/Dili"
    """Asia/Dili."""
    ASIA_DUBAI = "Asia/Dubai"
    """Asia/Dubai."""
    ASIA_DUSHANBE = "Asia/Dushanbe"
    """Asia/Dushanbe."""
    ASIA_FAMAGUSTA = "Asia/Famagusta"
    """Asia/Famagusta."""
    ASIA_GAZA = "Asia/Gaza"
    """Asia/Gaza."""
    ASIA_HARBIN = "Asia/Harbin"
    """Asia/Harbin."""
    ASIA_HEBRON = "Asia/Hebron"
    """Asia/Hebron."""
    ASIA_HO_CHI_MINH = "Asia/Ho_Chi_Minh"
    """Asia/Ho Chi Minh."""
    ASIA_HONG_KONG = "Asia/Hong_Kong"
    """Asia/Hong Kong."""
    ASIA_HOVD = "Asia/Hovd"
    """Asia/Hovd."""
    ASIA_IRKUTSK = "Asia/Irkutsk"
    """Asia/Irkutsk."""
    ASIA_ISTANBUL = "Asia/Istanbul"
    """Asia/Istanbul."""
    ASIA_JAKARTA = "Asia/Jakarta"
    """Asia/Jakarta."""
    ASIA_JAYAPURA = "Asia/Jayapura"
    """Asia/Jayapura."""
    ASIA_JERUSALEM = "Asia/Jerusalem"
    """Asia/Jerusalem."""
    ASIA_KABUL = "Asia/Kabul"
    """Asia/Kabul."""
    ASIA_KAMCHATKA = "Asia/Kamchatka"
    """Asia/Kamchatka."""
    ASIA_KARACHI = "Asia/Karachi"
    """Asia/Karachi."""
    ASIA_KASHGAR = "Asia/Kashgar"
    """Asia/Kashgar."""
    ASIA_KATHMANDU = "Asia/Kathmandu"
    """Asia/Kathmandu."""
    ASIA_KATMANDU = "Asia/Katmandu"
    """Asia/Katmandu."""
    ASIA_KHANDYGA = "Asia/Khandyga"
    """Asia/Khandyga."""
    ASIA_KOLKATA = "Asia/Kolkata"
    """Asia/Kolkata."""
    ASIA_KRASNOYARSK = "Asia/Krasnoyarsk"
    """Asia/Krasnoyarsk."""
    ASIA_KUALA_LUMPUR = "Asia/Kuala_Lumpur"
    """Asia/Kuala Lumpur."""
    ASIA_KUCHING = "Asia/Kuching"
    """Asia/Kuching."""
    ASIA_KUWAIT = "Asia/Kuwait"
    """Asia/Kuwait."""
    ASIA_MACAO = "Asia/Macao"
    """Asia/Macao."""
    ASIA_MACAU = "Asia/Macau"
    """Asia/Macau."""
    ASIA_MAGADAN = "Asia/Magadan"
    """Asia/Magadan."""
    ASIA_MAKASSAR = "Asia/Makassar"
    """Asia/Makassar."""
    ASIA_MANILA = "Asia/Manila"
    """Asia/Manila."""
    ASIA_MUSCAT = "Asia/Muscat"
    """Asia/Muscat."""
    ASIA_NICOSIA = "Asia/Nicosia"
    """Asia/Nicosia."""
    ASIA_NOVOKUZNETSK = "Asia/Novokuznetsk"
    """Asia/Novokuznetsk."""
    ASIA_NOVOSIBIRSK = "Asia/Novosibirsk"
    """Asia/Novosibirsk."""
    ASIA_OMSK = "Asia/Omsk"
    """Asia/Omsk."""
    ASIA_ORAL = "Asia/Oral"
    """Asia/Oral."""
    ASIA_PHNOM_PENH = "Asia/Phnom_Penh"
    """Asia/Phnom Penh."""
    ASIA_PONTIANAK = "Asia/Pontianak"
    """Asia/Pontianak."""
    ASIA_PYONGYANG = "Asia/Pyongyang"
    """Asia/Pyongyang."""
    ASIA_QATAR = "Asia/Qatar"
    """Asia/Qatar."""
    ASIA_QOSTANAY = "Asia/Qostanay"
    """Asia/Qostanay."""
    ASIA_QYZYLORDA = "Asia/Qyzylorda"
    """Asia/Qyzylorda."""
    ASIA_RANGOON = "Asia/Rangoon"
    """Asia/Rangoon."""
    ASIA_RIYADH = "Asia/Riyadh"
    """Asia/Riyadh."""
    ASIA_SAIGON = "Asia/Saigon"
    """Asia/Saigon."""
    ASIA_SAKHALIN = "Asia/Sakhalin"
    """Asia/Sakhalin."""
    ASIA_SAMARKAND = "Asia/Samarkand"
    """Asia/Samarkand."""
    ASIA_SEOUL = "Asia/Seoul"
    """Asia/Seoul."""
    ASIA_SHANGHAI = "Asia/Shanghai"
    """Asia/Shanghai."""
    ASIA_SINGAPORE = "Asia/Singapore"
    """Asia/Singapore."""
    ASIA_SREDNEKOLYMSK = "Asia/Srednekolymsk"
    """Asia/Srednekolymsk."""
    ASIA_TAIPEI = "Asia/Taipei"
    """Asia/Taipei."""
    ASIA_TASHKENT = "Asia/Tashkent"
    """Asia/Tashkent."""
    ASIA_TBILISI = "Asia/Tbilisi"
    """Asia/Tbilisi."""
    ASIA_TEHRAN = "Asia/Tehran"
    """Asia/Tehran."""
    ASIA_TEL_AVIV = "Asia/Tel_Aviv"
    """Asia/Tel Aviv."""
    ASIA_THIMBU = "Asia/Thimbu"
    """Asia/Thimbu."""
    ASIA_THIMPHU = "Asia/Thimphu"
    """Asia/Thimphu."""
    ASIA_TOKYO = "Asia/Tokyo"
    """Asia/Tokyo."""
    ASIA_TOMSK = "Asia/Tomsk"
    """Asia/Tomsk."""
    ASIA_UJUNG_PANDANG = "Asia/Ujung_Pandang"
    """Asia/Ujung Pandang."""
    ASIA_ULAANBAATAR = "Asia/Ulaanbaatar"
    """Asia/Ulaanbaatar."""
    ASIA_ULAN_BATOR = "Asia/Ulan_Bator"
    """Asia/Ulan Bator."""
    ASIA_URUMQI = "Asia/Urumqi"
    """Asia/Urumqi."""
    ASIA_UST_NERA = "Asia/Ust-Nera"
    """Asia/Ust-Nera."""
    ASIA_VIENTIANE = "Asia/Vientiane"
    """Asia/Vientiane."""
    ASIA_VLADIVOSTOK = "Asia/Vladivostok"
    """Asia/Vladivostok."""
    ASIA_YAKUTSK = "Asia/Yakutsk"
    """Asia/Yakutsk."""
    ASIA_YANGON = "Asia/Yangon"
    """Asia/Yangon."""
    ASIA_YEKATERINBURG = "Asia/Yekaterinburg"
    """Asia/Yekaterinburg."""
    ASIA_YEREVAN = "Asia/Yerevan"
    """Asia/Yerevan."""
    ATLANTIC_AZORES = "Atlantic/Azores"
    """Atlantic/Azores."""
    ATLANTIC_BERMUDA = "Atlantic/Bermuda"
    """Atlantic/Bermuda."""
    ATLANTIC_CANARY = "Atlantic/Canary"
    """Atlantic/Canary."""
    ATLANTIC_CAPE_VERDE = "Atlantic/Cape_Verde"
    """Atlantic/Cape Verde."""
    ATLANTIC_FAEROE = "Atlantic/Faeroe"
    """Atlantic/Faeroe."""
    ATLANTIC_FAROE = "Atlantic/Faroe"
    """Atlantic/Faroe."""
    ATLANTIC_JAN_MAYEN = "Atlantic/Jan_Mayen"
    """Atlantic/Jan Mayen."""
    ATLANTIC_MADEIRA = "Atlantic/Madeira"
    """Atlantic/Madeira."""
    ATLANTIC_REYKJAVIK = "Atlantic/Reykjavik"
    """Atlantic/Reykjavik."""
    ATLANTIC_SOUTH_GEORGIA = "Atlantic/South_Georgia"
    """Atlantic/South Georgia."""
    ATLANTIC_ST_HELENA = "Atlantic/St_Helena"
    """Atlantic/St Helena."""
    ATLANTIC_STANLEY = "Atlantic/Stanley"
    """Atlantic/Stanley."""
    AUSTRALIA_ACT = "Australia/ACT"
    """Australia/ACT."""
    AUSTRALIA_ADELAIDE = "Australia/Adelaide"
    """Australia/Adelaide."""
    AUSTRALIA_BRISBANE = "Australia/Brisbane"
    """Australia/Brisbane."""
    AUSTRALIA_BROKEN_HILL = "Australia/Broken_Hill"
    """Australia/Broken Hill."""
    AUSTRALIA_CANBERRA = "Australia/Canberra"
    """Australia/Canberra."""
    AUSTRALIA_CURRIE = "Australia/Currie"
    """Australia/Currie."""
    AUSTRALIA_DARWIN = "Australia/Darwin"
    """Australia/Darwin."""
    AUSTRALIA_EUCLA = "Australia/Eucla"
    """Australia/Eucla."""
    AUSTRALIA_HOBART = "Australia/Hobart"
    """Australia/Hobart."""
    AUSTRALIA_LHI = "Australia/LHI"
    """Australia/LHI."""
    AUSTRALIA_LINDEMAN = "Australia/Lindeman"
    """Australia/Lindeman."""
    AUSTRALIA_LORD_HOWE = "Australia/Lord_Howe"
    """Australia/Lord Howe."""
    AUSTRALIA_MELBOURNE = "Australia/Melbourne"
    """Australia/Melbourne."""
    AUSTRALIA_NSW = "Australia/NSW"
    """Australia/NSW."""
    AUSTRALIA_NORTH = "Australia/North"
    """Australia/North."""
    AUSTRALIA_PERTH = "Australia/Perth"
    """Australia/Perth."""
    AUSTRALIA_QUEENSLAND = "Australia/Queensland"
    """Australia/Queensland."""
    AUSTRALIA_SOUTH = "Australia/South"
    """Australia/South."""
    AUSTRALIA_SYDNEY = "Australia/Sydney"
    """Australia/Sydney."""
    AUSTRALIA_TASMANIA = "Australia/Tasmania"
    """Australia/Tasmania."""
    AUSTRALIA_VICTORIA = "Australia/Victoria"
    """Australia/Victoria."""
    AUSTRALIA_WEST = "Australia/West"
    """Australia/West."""
    AUSTRALIA_YANCOWINNA = "Australia/Yancowinna"
    """Australia/Yancowinna."""
    BRAZIL_ACRE = "Brazil/Acre"
    """Brazil/Acre."""
    BRAZIL_DE_NORONHA = "Brazil/DeNoronha"
    """Brazil/DeNoronha."""
    BRAZIL_EAST = "Brazil/East"
    """Brazil/East."""
    BRAZIL_WEST = "Brazil/West"
    """Brazil/West."""
    CET = "CET"
    """CET."""
    CST6_CDT = "CST6CDT"
    """CST6CDT."""
    CANADA_ATLANTIC = "Canada/Atlantic"
    """Canada/Atlantic."""
    CANADA_CENTRAL = "Canada/Central"
    """Canada/Central."""
    CANADA_EASTERN = "Canada/Eastern"
    """Canada/Eastern."""
    CANADA_MOUNTAIN = "Canada/Mountain"
    """Canada/Mountain."""
    CANADA_NEWFOUNDLAND = "Canada/Newfoundland"
    """Canada/Newfoundland."""
    CANADA_PACIFIC = "Canada/Pacific"
    """Canada/Pacific."""
    CANADA_SASKATCHEWAN = "Canada/Saskatchewan"
    """Canada/Saskatchewan."""
    CANADA_YUKON = "Canada/Yukon"
    """Canada/Yukon."""
    CHILE_CONTINENTAL = "Chile/Continental"
    """Chile/Continental."""
    CHILE_EASTER_ISLAND = "Chile/EasterIsland"
    """Chile/EasterIsland."""
    CUBA = "Cuba"
    """Cuba."""
    EET = "EET"
    """EET."""
    EST = "EST"
    """EST."""
    EST5_EDT = "EST5EDT"
    """EST5EDT."""
    EGYPT = "Egypt"
    """Egypt."""
    EIRE = "Eire"
    """Eire."""
    ETC_GMT = "Etc/GMT"
    """Etc/GMT."""
    ETC_GMT_PLUS0 = "Etc/GMT+0"
    """Etc/GMT+0."""
    ETC_GMT_PLUS1 = "Etc/GMT+1"
    """Etc/GMT+1."""
    ETC_GMT_PLUS10 = "Etc/GMT+10"
    """Etc/GMT+10."""
    ETC_GMT_PLUS11 = "Etc/GMT+11"
    """Etc/GMT+11."""
    ETC_GMT_PLUS12 = "Etc/GMT+12"
    """Etc/GMT+12."""
    ETC_GMT_PLUS2 = "Etc/GMT+2"
    """Etc/GMT+2."""
    ETC_GMT_PLUS3 = "Etc/GMT+3"
    """Etc/GMT+3."""
    ETC_GMT_PLUS4 = "Etc/GMT+4"
    """Etc/GMT+4."""
    ETC_GMT_PLUS5 = "Etc/GMT+5"
    """Etc/GMT+5."""
    ETC_GMT_PLUS6 = "Etc/GMT+6"
    """Etc/GMT+6."""
    ETC_GMT_PLUS7 = "Etc/GMT+7"
    """Etc/GMT+7."""
    ETC_GMT_PLUS8 = "Etc/GMT+8"
    """Etc/GMT+8."""
    ETC_GMT_PLUS9 = "Etc/GMT+9"
    """Etc/GMT+9."""
    ETC_GMT_0 = "Etc/GMT-0"
    """Etc/GMT-0."""
    ETC_GMT_1 = "Etc/GMT-1"
    """Etc/GMT-1."""
    ETC_GMT_10 = "Etc/GMT-10"
    """Etc/GMT-10."""
    ETC_GMT_11 = "Etc/GMT-11"
    """Etc/GMT-11."""
    ETC_GMT_12 = "Etc/GMT-12"
    """Etc/GMT-12."""
    ETC_GMT_13 = "Etc/GMT-13"
    """Etc/GMT-13."""
    ETC_GMT_14 = "Etc/GMT-14"
    """Etc/GMT-14."""
    ETC_GMT_2 = "Etc/GMT-2"
    """Etc/GMT-2."""
    ETC_GMT_3 = "Etc/GMT-3"
    """Etc/GMT-3."""
    ETC_GMT_4 = "Etc/GMT-4"
    """Etc/GMT-4."""
    ETC_GMT_5 = "Etc/GMT-5"
    """Etc/GMT-5."""
    ETC_GMT_6 = "Etc/GMT-6"
    """Etc/GMT-6."""
    ETC_GMT_7 = "Etc/GMT-7"
    """Etc/GMT-7."""
    ETC_GMT_8 = "Etc/GMT-8"
    """Etc/GMT-8."""
    ETC_GMT_9 = "Etc/GMT-9"
    """Etc/GMT-9."""
    ETC_GMT0 = "Etc/GMT0"
    """Etc/GMT0."""
    ETC_GREENWICH = "Etc/Greenwich"
    """Etc/Greenwich."""
    ETC_UCT = "Etc/UCT"
    """Etc/UCT."""
    ETC_UTC = "Etc/UTC"
    """Etc/UTC."""
    ETC_UNIVERSAL = "Etc/Universal"
    """Etc/Universal."""
    ETC_ZULU = "Etc/Zulu"
    """Etc/Zulu."""
    EUROPE_AMSTERDAM = "Europe/Amsterdam"
    """Europe/Amsterdam."""
    EUROPE_ANDORRA = "Europe/Andorra"
    """Europe/Andorra."""
    EUROPE_ASTRAKHAN = "Europe/Astrakhan"
    """Europe/Astrakhan."""
    EUROPE_ATHENS = "Europe/Athens"
    """Europe/Athens."""
    EUROPE_BELFAST = "Europe/Belfast"
    """Europe/Belfast."""
    EUROPE_BELGRADE = "Europe/Belgrade"
    """Europe/Belgrade."""
    EUROPE_BERLIN = "Europe/Berlin"
    """Europe/Berlin."""
    EUROPE_BRATISLAVA = "Europe/Bratislava"
    """Europe/Bratislava."""
    EUROPE_BRUSSELS = "Europe/Brussels"
    """Europe/Brussels."""
    EUROPE_BUCHAREST = "Europe/Bucharest"
    """Europe/Bucharest."""
    EUROPE_BUDAPEST = "Europe/Budapest"
    """Europe/Budapest."""
    EUROPE_BUSINGEN = "Europe/Busingen"
    """Europe/Busingen."""
    EUROPE_CHISINAU = "Europe/Chisinau"
    """Europe/Chisinau."""
    EUROPE_COPENHAGEN = "Europe/Copenhagen"
    """Europe/Copenhagen."""
    EUROPE_DUBLIN = "Europe/Dublin"
    """Europe/Dublin."""
    EUROPE_GIBRALTAR = "Europe/Gibraltar"
    """Europe/Gibraltar."""
    EUROPE_GUERNSEY = "Europe/Guernsey"
    """Europe/Guernsey."""
    EUROPE_HELSINKI = "Europe/Helsinki"
    """Europe/Helsinki."""
    EUROPE_ISLE_OF_MAN = "Europe/Isle_of_Man"
    """Europe/Isle of Man."""
    EUROPE_ISTANBUL = "Europe/Istanbul"
    """Europe/Istanbul."""
    EUROPE_JERSEY = "Europe/Jersey"
    """Europe/Jersey."""
    EUROPE_KALININGRAD = "Europe/Kaliningrad"
    """Europe/Kaliningrad."""
    EUROPE_KIEV = "Europe/Kiev"
    """Europe/Kiev."""
    EUROPE_KIROV = "Europe/Kirov"
    """Europe/Kirov."""
    EUROPE_KYIV = "Europe/Kyiv"
    """Europe/Kyiv."""
    EUROPE_LISBON = "Europe/Lisbon"
    """Europe/Lisbon."""
    EUROPE_LJUBLJANA = "Europe/Ljubljana"
    """Europe/Ljubljana."""
    EUROPE_LONDON = "Europe/London"
    """Europe/London."""
    EUROPE_LUXEMBOURG = "Europe/Luxembourg"
    """Europe/Luxembourg."""
    EUROPE_MADRID = "Europe/Madrid"
    """Europe/Madrid."""
    EUROPE_MALTA = "Europe/Malta"
    """Europe/Malta."""
    EUROPE_MARIEHAMN = "Europe/Mariehamn"
    """Europe/Mariehamn."""
    EUROPE_MINSK = "Europe/Minsk"
    """Europe/Minsk."""
    EUROPE_MONACO = "Europe/Monaco"
    """Europe/Monaco."""
    EUROPE_MOSCOW = "Europe/Moscow"
    """Europe/Moscow."""
    EUROPE_NICOSIA = "Europe/Nicosia"
    """Europe/Nicosia."""
    EUROPE_OSLO = "Europe/Oslo"
    """Europe/Oslo."""
    EUROPE_PARIS = "Europe/Paris"
    """Europe/Paris."""
    EUROPE_PODGORICA = "Europe/Podgorica"
    """Europe/Podgorica."""
    EUROPE_PRAGUE = "Europe/Prague"
    """Europe/Prague."""
    EUROPE_RIGA = "Europe/Riga"
    """Europe/Riga."""
    EUROPE_ROME = "Europe/Rome"
    """Europe/Rome."""
    EUROPE_SAMARA = "Europe/Samara"
    """Europe/Samara."""
    EUROPE_SAN_MARINO = "Europe/San_Marino"
    """Europe/San Marino."""
    EUROPE_SARAJEVO = "Europe/Sarajevo"
    """Europe/Sarajevo."""
    EUROPE_SARATOV = "Europe/Saratov"
    """Europe/Saratov."""
    EUROPE_SIMFEROPOL = "Europe/Simferopol"
    """Europe/Simferopol."""
    EUROPE_SKOPJE = "Europe/Skopje"
    """Europe/Skopje."""
    EUROPE_SOFIA = "Europe/Sofia"
    """Europe/Sofia."""
    EUROPE_STOCKHOLM = "Europe/Stockholm"
    """Europe/Stockholm."""
    EUROPE_TALLINN = "Europe/Tallinn"
    """Europe/Tallinn."""
    EUROPE_TIRANE = "Europe/Tirane"
    """Europe/Tirane."""
    EUROPE_TIRASPOL = "Europe/Tiraspol"
    """Europe/Tiraspol."""
    EUROPE_ULYANOVSK = "Europe/Ulyanovsk"
    """Europe/Ulyanovsk."""
    EUROPE_UZHGOROD = "Europe/Uzhgorod"
    """Europe/Uzhgorod."""
    EUROPE_VADUZ = "Europe/Vaduz"
    """Europe/Vaduz."""
    EUROPE_VATICAN = "Europe/Vatican"
    """Europe/Vatican."""
    EUROPE_VIENNA = "Europe/Vienna"
    """Europe/Vienna."""
    EUROPE_VILNIUS = "Europe/Vilnius"
    """Europe/Vilnius."""
    EUROPE_VOLGOGRAD = "Europe/Volgograd"
    """Europe/Volgograd."""
    EUROPE_WARSAW = "Europe/Warsaw"
    """Europe/Warsaw."""
    EUROPE_ZAGREB = "Europe/Zagreb"
    """Europe/Zagreb."""
    EUROPE_ZAPOROZHYE = "Europe/Zaporozhye"
    """Europe/Zaporozhye."""
    EUROPE_ZURICH = "Europe/Zurich"
    """Europe/Zurich."""
    FACTORY = "Factory"
    """Factory."""
    GB = "GB"
    """GB."""
    GB_EIRE = "GB-Eire"
    """GB-Eire."""
    GMT = "GMT"
    """GMT."""
    GMT_PLUS0 = "GMT+0"
    """GMT+0."""
    GMT_0 = "GMT-0"
    """GMT-0."""
    GMT0 = "GMT0"
    """GMT0."""
    GREENWICH = "Greenwich"
    """Greenwich."""
    HST = "HST"
    """HST."""
    HONGKONG = "Hongkong"
    """Hongkong."""
    ICELAND = "Iceland"
    """Iceland."""
    INDIAN_ANTANANARIVO = "Indian/Antananarivo"
    """Indian/Antananarivo."""
    INDIAN_CHAGOS = "Indian/Chagos"
    """Indian/Chagos."""
    INDIAN_CHRISTMAS = "Indian/Christmas"
    """Indian/Christmas."""
    INDIAN_COCOS = "Indian/Cocos"
    """Indian/Cocos."""
    INDIAN_COMORO = "Indian/Comoro"
    """Indian/Comoro."""
    INDIAN_KERGUELEN = "Indian/Kerguelen"
    """Indian/Kerguelen."""
    INDIAN_MAHE = "Indian/Mahe"
    """Indian/Mahe."""
    INDIAN_MALDIVES = "Indian/Maldives"
    """Indian/Maldives."""
    INDIAN_MAURITIUS = "Indian/Mauritius"
    """Indian/Mauritius."""
    INDIAN_MAYOTTE = "Indian/Mayotte"
    """Indian/Mayotte."""
    INDIAN_REUNION = "Indian/Reunion"
    """Indian/Reunion."""
    IRAN = "Iran"
    """Iran."""
    ISRAEL = "Israel"
    """Israel."""
    JAMAICA = "Jamaica"
    """Jamaica."""
    JAPAN = "Japan"
    """Japan."""
    KWAJALEIN = "Kwajalein"
    """Kwajalein."""
    LIBYA = "Libya"
    """Libya."""
    MET = "MET"
    """MET."""
    MST = "MST"
    """MST."""
    MST7_MDT = "MST7MDT"
    """MST7MDT."""
    MEXICO_BAJA_NORTE = "Mexico/BajaNorte"
    """Mexico/BajaNorte."""
    MEXICO_BAJA_SUR = "Mexico/BajaSur"
    """Mexico/BajaSur."""
    MEXICO_GENERAL = "Mexico/General"
    """Mexico/General."""
    NZ = "NZ"
    """NZ."""
    NZ_CHAT = "NZ-CHAT"
    """NZ-CHAT."""
    NAVAJO = "Navajo"
    """Navajo."""
    PRC = "PRC"
    """PRC."""
    PST8_PDT = "PST8PDT"
    """PST8PDT."""
    PACIFIC_APIA = "Pacific/Apia"
    """Pacific/Apia."""
    PACIFIC_AUCKLAND = "Pacific/Auckland"
    """Pacific/Auckland."""
    PACIFIC_BOUGAINVILLE = "Pacific/Bougainville"
    """Pacific/Bougainville."""
    PACIFIC_CHATHAM = "Pacific/Chatham"
    """Pacific/Chatham."""
    PACIFIC_CHUUK = "Pacific/Chuuk"
    """Pacific/Chuuk."""
    PACIFIC_EASTER = "Pacific/Easter"
    """Pacific/Easter."""
    PACIFIC_EFATE = "Pacific/Efate"
    """Pacific/Efate."""
    PACIFIC_ENDERBURY = "Pacific/Enderbury"
    """Pacific/Enderbury."""
    PACIFIC_FAKAOFO = "Pacific/Fakaofo"
    """Pacific/Fakaofo."""
    PACIFIC_FIJI = "Pacific/Fiji"
    """Pacific/Fiji."""
    PACIFIC_FUNAFUTI = "Pacific/Funafuti"
    """Pacific/Funafuti."""
    PACIFIC_GALAPAGOS = "Pacific/Galapagos"
    """Pacific/Galapagos."""
    PACIFIC_GAMBIER = "Pacific/Gambier"
    """Pacific/Gambier."""
    PACIFIC_GUADALCANAL = "Pacific/Guadalcanal"
    """Pacific/Guadalcanal."""
    PACIFIC_GUAM = "Pacific/Guam"
    """Pacific/Guam."""
    PACIFIC_HONOLULU = "Pacific/Honolulu"
    """Pacific/Honolulu."""
    PACIFIC_JOHNSTON = "Pacific/Johnston"
    """Pacific/Johnston."""
    PACIFIC_KANTON = "Pacific/Kanton"
    """Pacific/Kanton."""
    PACIFIC_KIRITIMATI = "Pacific/Kiritimati"
    """Pacific/Kiritimati."""
    PACIFIC_KOSRAE = "Pacific/Kosrae"
    """Pacific/Kosrae."""
    PACIFIC_KWAJALEIN = "Pacific/Kwajalein"
    """Pacific/Kwajalein."""
    PACIFIC_MAJURO = "Pacific/Majuro"
    """Pacific/Majuro."""
    PACIFIC_MARQUESAS = "Pacific/Marquesas"
    """Pacific/Marquesas."""
    PACIFIC_MIDWAY = "Pacific/Midway"
    """Pacific/Midway."""
    PACIFIC_NAURU = "Pacific/Nauru"
    """Pacific/Nauru."""
    PACIFIC_NIUE = "Pacific/Niue"
    """Pacific/Niue."""
    PACIFIC_NORFOLK = "Pacific/Norfolk"
    """Pacific/Norfolk."""
    PACIFIC_NOUMEA = "Pacific/Noumea"
    """Pacific/Noumea."""
    PACIFIC_PAGO_PAGO = "Pacific/Pago_Pago"
    """Pacific/Pago Pago."""
    PACIFIC_PALAU = "Pacific/Palau"
    """Pacific/Palau."""
    PACIFIC_PITCAIRN = "Pacific/Pitcairn"
    """Pacific/Pitcairn."""
    PACIFIC_POHNPEI = "Pacific/Pohnpei"
    """Pacific/Pohnpei."""
    PACIFIC_PONAPE = "Pacific/Ponape"
    """Pacific/Ponape."""
    PACIFIC_PORT_MORESBY = "Pacific/Port_Moresby"
    """Pacific/Port Moresby."""
    PACIFIC_RAROTONGA = "Pacific/Rarotonga"
    """Pacific/Rarotonga."""
    PACIFIC_SAIPAN = "Pacific/Saipan"
    """Pacific/Saipan."""
    PACIFIC_SAMOA = "Pacific/Samoa"
    """Pacific/Samoa."""
    PACIFIC_TAHITI = "Pacific/Tahiti"
    """Pacific/Tahiti."""
    PACIFIC_TARAWA = "Pacific/Tarawa"
    """Pacific/Tarawa."""
    PACIFIC_TONGATAPU = "Pacific/Tongatapu"
    """Pacific/Tongatapu."""
    PACIFIC_TRUK = "Pacific/Truk"
    """Pacific/Truk."""
    PACIFIC_WAKE = "Pacific/Wake"
    """Pacific/Wake."""
    PACIFIC_WALLIS = "Pacific/Wallis"
    """Pacific/Wallis."""
    PACIFIC_YAP = "Pacific/Yap"
    """Pacific/Yap."""
    POLAND = "Poland"
    """Poland."""
    PORTUGAL = "Portugal"
    """Portugal."""
    ROC = "ROC"
    """ROC."""
    ROK = "ROK"
    """ROK."""
    SINGAPORE = "Singapore"
    """Singapore."""
    TURKEY = "Turkey"
    """Turkey."""
    UCT = "UCT"
    """UCT."""
    US_ALASKA = "US/Alaska"
    """US/Alaska."""
    US_ALEUTIAN = "US/Aleutian"
    """US/Aleutian."""
    US_ARIZONA = "US/Arizona"
    """US/Arizona."""
    US_CENTRAL = "US/Central"
    """US/Central."""
    US_EAST_INDIANA = "US/East-Indiana"
    """US/East-Indiana."""
    US_EASTERN = "US/Eastern"
    """US/Eastern."""
    US_HAWAII = "US/Hawaii"
    """US/Hawaii."""
    US_INDIANA_STARKE = "US/Indiana-Starke"
    """US/Indiana-Starke."""
    US_MICHIGAN = "US/Michigan"
    """US/Michigan."""
    US_MOUNTAIN = "US/Mountain"
    """US/Mountain."""
    US_PACIFIC = "US/Pacific"
    """US/Pacific."""
    US_SAMOA = "US/Samoa"
    """US/Samoa."""
    UTC = "UTC"
    """UTC."""
    UNIVERSAL = "Universal"
    """Universal."""
    W_SU = "W-SU"
    """W-SU."""
    WET = "WET"
    """WET."""
    ZULU = "Zulu"
    """Zulu."""


class TlsPolicyType(StrEnum):
    TLSA = "tlsa"
    """DANE TLSA policy."""
    STS = "sts"
    """MTA-STS policy."""
    NO_POLICY_FOUND = "noPolicyFound"
    """No TLS policy was found for the domain."""
    OTHER = "other"
    """Other or unrecognized policy type."""


class TlsResultType(StrEnum):
    START_TLS_NOT_SUPPORTED = "startTlsNotSupported"
    """Remote server does not support STARTTLS."""
    CERTIFICATE_HOST_MISMATCH = "certificateHostMismatch"
    """Certificate hostname does not match server."""
    CERTIFICATE_EXPIRED = "certificateExpired"
    """Certificate has expired."""
    CERTIFICATE_NOT_TRUSTED = "certificateNotTrusted"
    """Certificate is not trusted."""
    VALIDATION_FAILURE = "validationFailure"
    """General certificate validation failure."""
    TLSA_INVALID = "tlsaInvalid"
    """DANE TLSA record is invalid."""
    DNSSEC_INVALID = "dnssecInvalid"
    """DNSSEC validation failed."""
    DANE_REQUIRED = "daneRequired"
    """DANE is required but not available."""
    STS_POLICY_FETCH_ERROR = "stsPolicyFetchError"
    """Failed to fetch MTA-STS policy."""
    STS_POLICY_INVALID = "stsPolicyInvalid"
    """MTA-STS policy is invalid."""
    STS_WEBPKI_INVALID = "stsWebpkiInvalid"
    """MTA-STS WebPKI validation failed."""
    OTHER = "other"
    """Other or unrecognized failure type."""


class TracingLevel(StrEnum):
    ERROR = "error"
    """Error."""
    WARN = "warn"
    """Warning."""
    INFO = "info"
    """Info."""
    DEBUG = "debug"
    """Debug."""
    TRACE = "trace"
    """Trace."""


class TsigAlgorithm(StrEnum):
    HMAC_MD5 = "hmac-md5"
    """HMAC-MD5."""
    GSS = "gss"
    """GSS."""
    HMAC_SHA1 = "hmac-sha1"
    """HMAC-SHA1."""
    HMAC_SHA224 = "hmac-sha224"
    """HMAC-SHA224."""
    HMAC_SHA256 = "hmac-sha256"
    """HMAC-SHA256."""
    HMAC_SHA256_128 = "hmac-sha256-128"
    """HMAC-SHA256-128."""
    HMAC_SHA384 = "hmac-sha384"
    """HMAC-SHA384."""
    HMAC_SHA384_192 = "hmac-sha384-192"
    """HMAC-SHA384-192."""
    HMAC_SHA512 = "hmac-sha512"
    """HMAC-SHA512."""
    HMAC_SHA512_256 = "hmac-sha512-256"
    """HMAC-SHA512-256."""


class Weekday(StrEnum):
    MONDAY = "monday"
    """Monday."""
    TUESDAY = "tuesday"
    """Tuesday."""
    WEDNESDAY = "wednesday"
    """Wednesday."""
    THURSDAY = "thursday"
    """Thursday."""
    FRIDAY = "friday"
    """Friday."""
    SATURDAY = "saturday"
    """Saturday."""
    SUNDAY = "sunday"
    """Sunday."""
