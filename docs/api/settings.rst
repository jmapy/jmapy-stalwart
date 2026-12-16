Settings
========

The server's configuration: its listeners and protocols, storage, authentication, TLS, the MTA, the spam filter and the rest.

.. toctree::
   :hidden:

   settings/network
   settings/storage
   settings/authentication
   settings/tls
   settings/mta
   settings/cluster
   settings/spam-filter
   settings/email
   settings/calendar-contacts
   settings/files-sharing
   settings/sieve
   settings/security
   settings/encryption
   settings/lookups
   settings/telemetry
   objects/search
   objects/task_manager
   objects/ai_model
   objects/application
   objects/branding
   objects/enterprise

Network
-------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`SystemSettings <objects/system_settings>`
     - Configures core server settings including hostname and network services.
     - ``get``, ``set``
   * - :doc:`NetworkListener <objects/network_listener>`
     - Defines a network listener for accepting incoming connections.
     - ``get``, ``set``, ``query``
   * - :doc:`Http <objects/http>`
     - Configures HTTP server settings including rate limiting, CORS, and security headers.
     - ``get``, ``set``
   * - :doc:`HttpForm <objects/http_form>`
     - Configures the contact form submission endpoint.
     - ``get``, ``set``
   * - :doc:`Jmap <objects/jmap>`
     - Configures JMAP protocol limits for requests, uploads, and push notifications.
     - ``get``, ``set``
   * - :doc:`Imap <objects/imap>`
     - Configures IMAP protocol settings including authentication, timeouts, and rate limits.
     - ``get``, ``set``
   * - :doc:`WebDav <objects/web_dav>`
     - Configures WebDAV protocol settings including property limits and locking.
     - ``get``, ``set``
   * - :doc:`Exchange <objects/exchange>`
     - Configures the Exchange protocols: Exchange Web Services (EWS), Exchange ActiveSync (EAS), MAPI over HTTP and Exchange Autodiscover.
     - ``get``, ``set``
   * - :doc:`Metadata <objects/metadata>`
     - Configures object metadata: JMAP metadata, WebDAV dead properties and IMAP annotations.
     - ``get``, ``set``
   * - :doc:`Asn <objects/asn>`
     - Configures ASN and geolocation data sources for IP address lookups.
     - ``get``, ``set``
   * - :doc:`DnsServer <objects/dns_server>`
     - Defines a DNS server for automatic record management.
     - ``get``, ``set``, ``query``
   * - :doc:`DnsResolver <objects/dns_resolver>`
     - Configures the DNS resolver used for domain lookups.
     - ``get``, ``set``

Storage
-------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`DataStore <objects/data_store>`
     - Configures the primary data store backend.
     - ``get``, ``set``
   * - :doc:`BlobStore <objects/blob_store>`
     - Configures the blob storage backend for messages and files.
     - ``get``, ``set``
   * - :doc:`SearchStore <objects/search_store>`
     - Configures the full-text search backend.
     - ``get``, ``set``
   * - :doc:`InMemoryStore <objects/in_memory_store>`
     - Configures the in-memory cache and lookup store.
     - ``get``, ``set``
   * - :doc:`TracingStore <objects/tracing_store>`
     - Configures the storage backend for tracing data. *Enterprise.*
     - ``get``, ``set``
   * - :doc:`MetricsStore <objects/metrics_store>`
     - Configures the storage backend for metrics data. *Enterprise.*
     - ``get``, ``set``
   * - :doc:`DataRetention <objects/data_retention>`
     - Configures data retention policies, expunge schedules, and archival settings.
     - ``get``, ``set``
   * - :doc:`Cache <objects/cache>`
     - Configures in-memory cache sizes for data, DNS records, and authorization tokens.
     - ``get``, ``set``

Authentication
--------------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Authentication <objects/authentication>`
     - Configures authentication settings including password policies and default roles.
     - ``get``, ``set``
   * - :doc:`Directory <objects/directory>`
     - Defines an external directory for account authentication and lookups.
     - ``get``, ``set``, ``query``
   * - :doc:`OidcProvider <objects/oidc_provider>`
     - Configures the OAuth and OpenID Connect provider settings.
     - ``get``, ``set``

TLS
---

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Certificate <objects/certificate>`
     - Defines a TLS certificate and its associated private key.
     - ``get``, ``set``, ``query``
   * - :doc:`AcmeProvider <objects/acme_provider>`
     - Defines an ACME provider for automatic TLS certificate management.
     - ``get``, ``set``, ``query``

MTA
---

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`MtaStageConnect <objects/mta_stage_connect>`
     - Configures SMTP connection greeting and hostname settings.
     - ``get``, ``set``
   * - :doc:`MtaStageEhlo <objects/mta_stage_ehlo>`
     - Configures EHLO command requirements and validation.
     - ``get``, ``set``
   * - :doc:`MtaStageAuth <objects/mta_stage_auth>`
     - Configures SMTP authentication requirements and error handling.
     - ``get``, ``set``
   * - :doc:`MtaStageMail <objects/mta_stage_mail>`
     - Configures MAIL FROM stage processing and sender validation.
     - ``get``, ``set``
   * - :doc:`MtaStageRcpt <objects/mta_stage_rcpt>`
     - Configures RCPT TO stage processing and recipient validation.
     - ``get``, ``set``
   * - :doc:`MtaStageData <objects/mta_stage_data>`
     - Configures message processing rules for the SMTP DATA stage.
     - ``get``, ``set``
   * - :doc:`MtaExtensions <objects/mta_extensions>`
     - Configures SMTP protocol extensions offered to clients.
     - ``get``, ``set``
   * - :doc:`MtaInboundSession <objects/mta_inbound_session>`
     - Configures inbound SMTP session timeouts and transfer limits.
     - ``get``, ``set``
   * - :doc:`SenderAuth <objects/sender_auth>`
     - Configures sender authentication verification including DKIM, SPF, DMARC, and ARC.
     - ``get``, ``set``
   * - :doc:`MtaSts <objects/mta_sts>`
     - Configures the MTA-STS policy for the server.
     - ``get``, ``set``
   * - :doc:`MtaOutboundStrategy <objects/mta_outbound_strategy>`
     - Configures outbound message delivery routing, scheduling, and TLS strategies.
     - ``get``, ``set``
   * - :doc:`MtaRoute <objects/mta_route>`
     - Defines a routing rule for outbound message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaConnectionStrategy <objects/mta_connection_strategy>`
     - Defines a connection strategy for outbound message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaTlsStrategy <objects/mta_tls_strategy>`
     - Defines a TLS security strategy for outbound connections.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaDeliverySchedule <objects/mta_delivery_schedule>`
     - Defines retry and notification intervals for message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaVirtualQueue <objects/mta_virtual_queue>`
     - Defines a virtual queue for organizing outbound message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaInboundThrottle <objects/mta_inbound_throttle>`
     - Defines an inbound rate limit rule for SMTP connections.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaOutboundThrottle <objects/mta_outbound_throttle>`
     - Defines an outbound rate limit rule for message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaQueueQuota <objects/mta_queue_quota>`
     - Defines a quota rule for message queues.
     - ``get``, ``set``, ``query``
   * - :doc:`ReportSettings <objects/report_settings>`
     - Configures inbound report analysis and outbound report settings.
     - ``get``, ``set``
   * - :doc:`DkimReportSettings <objects/dkim_report_settings>`
     - Configures DKIM authentication failure report generation.
     - ``get``, ``set``
   * - :doc:`DmarcReportSettings <objects/dmarc_report_settings>`
     - Configures DMARC aggregate and failure report generation.
     - ``get``, ``set``
   * - :doc:`SpfReportSettings <objects/spf_report_settings>`
     - Configures SPF authentication failure report generation.
     - ``get``, ``set``
   * - :doc:`TlsReportSettings <objects/tls_report_settings>`
     - Configures TLS aggregate report generation.
     - ``get``, ``set``
   * - :doc:`DsnReportSettings <objects/dsn_report_settings>`
     - Configures Delivery Status Notification (DSN) report generation.
     - ``get``, ``set``
   * - :doc:`MtaMilter <objects/mta_milter>`
     - Defines a Milter filter endpoint for message processing.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaHook <objects/mta_hook>`
     - Defines an MTA hook endpoint for message processing.
     - ``get``, ``set``, ``query``

Cluster
-------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Coordinator <objects/coordinator>`
     - Configures the cluster coordinator for inter-node communication.
     - ``get``, ``set``
   * - :doc:`ClusterRole <objects/cluster_role>`
     - Defines a cluster node role with enabled tasks and listeners.
     - ``get``, ``set``, ``query``

Spam Filter
-----------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`SpamSettings <objects/spam_settings>`
     - Configures global spam filter thresholds, greylisting, and trust settings.
     - ``get``, ``set``
   * - :doc:`SpamClassifier <objects/spam_classifier>`
     - Configures the spam classifier model, training parameters, and auto-learning settings.
     - ``get``, ``set``
   * - :doc:`SpamAi <objects/spam_ai>`
     - Configures the AI spam classifier. Spam rules whose condition references an AI\_ tag, directly or through a tag emitted by another such rule, run after the classifier; all other rules run before it. Rules that build tag names dynamically are not detected. *Enterprise.*
     - ``get``, ``set``
   * - :doc:`SpamPyzor <objects/spam_pyzor>`
     - Configures the Pyzor collaborative spam detection service.
     - ``get``, ``set``
   * - :doc:`SpamRule <objects/spam_rule>`
     - Defines a spam filter rule for message classification.
     - ``get``, ``set``, ``query``
   * - :doc:`SpamTag <objects/spam_tag>`
     - Defines a score or action assigned to a spam classification tag.
     - ``get``, ``set``, ``query``
   * - :doc:`SpamDnsblSettings <objects/spam_dnsbl_settings>`
     - Configures DNSBL query limits for spam filtering.
     - ``get``, ``set``
   * - :doc:`SpamDnsblServer <objects/spam_dnsbl_server>`
     - Defines a DNSBL server used for spam filtering lookups.
     - ``get``, ``set``, ``query``
   * - :doc:`MemoryLookupKey <objects/memory_lookup_key>`
     - Defines an in-memory lookup key for fast data access.
     - ``get``, ``set``, ``query``
   * - :doc:`SpamFileExtension <objects/spam_file_extension>`
     - Defines a file extension classification rule for spam filtering.
     - ``get``, ``set``, ``query``

Email
-----

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Email <objects/email>`
     - Configures email message limits, compression, and default folder settings.
     - ``get``, ``set``

Calendar & Contacts
-------------------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Calendar <objects/calendar>`
     - Configures calendar settings including iCalendar limits and default names.
     - ``get``, ``set``
   * - :doc:`CalendarScheduling <objects/calendar_scheduling>`
     - Configures calendar scheduling, iTIP messaging, and HTTP RSVP settings.
     - ``get``, ``set``
   * - :doc:`CalendarAlarm <objects/calendar_alarm>`
     - Configures calendar alarm email notifications.
     - ``get``, ``set``
   * - :doc:`VideoProvider <objects/video_provider>`
     - Defines a video conferencing service that creates meeting rooms for bookings and finalized polls. Invitations carry a stable server link that sends hosts and guests to the room with their own role.
     - ``get``, ``set``, ``query``
   * - :doc:`AddressBook <objects/address_book>`
     - Configures address book and contact storage settings.
     - ``get``, ``set``

Files & Sharing
---------------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`FileStorage <objects/file_storage>`
     - Configures file storage limits, compression and encryption.
     - ``get``, ``set``
   * - :doc:`Sharing <objects/sharing>`
     - Configures sharing settings for calendars, address books, and files.
     - ``get``, ``set``

Sieve
-----

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`SieveSystemInterpreter <objects/sieve_system_interpreter>`
     - Configures the system-level Sieve script interpreter settings and limits.
     - ``get``, ``set``
   * - :doc:`SieveUserInterpreter <objects/sieve_user_interpreter>`
     - Configures the user-level Sieve script interpreter settings and limits.
     - ``get``, ``set``
   * - :doc:`SieveSystemScript <objects/sieve_system_script>`
     - Defines a system Sieve script executed by the server.
     - ``get``, ``set``, ``query``
   * - :doc:`SieveUserScript <objects/sieve_user_script>`
     - Defines a global Sieve script available for user imports.
     - ``get``, ``set``, ``query``

Security
--------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Security <objects/security>`
     - Configures automatic IP banning rules for abuse, authentication failures, and port scanning.
     - ``get``, ``set``
   * - :doc:`BlockedIp <objects/blocked_ip>`
     - Defines a blocked IP address or network range.
     - ``get``, ``set``, ``query``
   * - :doc:`AllowedIp <objects/allowed_ip>`
     - Defines an allowed IP address or network range.
     - ``get``, ``set``, ``query``

Encryption
----------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Encryption <objects/encryption>`
     - Configures encryption at rest and the encryption gateway.
     - ``get``, ``set``
   * - :doc:`ExternalPublicKey <objects/external_public_key>`
     - Public key of a remote recipient used by the encryption gateway, entered manually, kept up to date from a discovery method or learned from received mail.
     - ``get``, ``set``, ``query``
   * - :doc:`SmimeTrustAnchor <objects/smime_trust_anchor>`
     - Additional certificate authority trusted when validating recipient S/MIME certificates.
     - ``get``, ``set``, ``query``
   * - :doc:`SymmetricKey <objects/symmetric_key>`
     - Defines a symmetric key used to encrypt blobs at rest. Blobs encrypted with a key cannot be read without it, so keys can only be deleted by the recovery administrator.
     - ``get``, ``set``, ``query``

Lookups
-------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`HttpLookup <objects/http_lookup>`
     - Defines an HTTP-based lookup list.
     - ``get``, ``set``, ``query``
   * - :doc:`StoreLookup <objects/store_lookup>`
     - Defines an external store used for lookups.
     - ``get``, ``set``, ``query``
   * - :doc:`MemoryLookupKeyValue <objects/memory_lookup_key_value>`
     - Defines an in-memory lookup key-value pair.
     - ``get``, ``set``, ``query``

Telemetry
---------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Tracer <objects/tracer>`
     - Defines a logging and tracing output method.
     - ``get``, ``set``, ``query``
   * - :doc:`Metrics <objects/metrics>`
     - Configures metrics collection and export via OpenTelemetry and Prometheus.
     - ``get``, ``set``
   * - :doc:`WebHook <objects/web_hook>`
     - Defines a webhook endpoint for event notifications.
     - ``get``, ``set``, ``query``
   * - :doc:`Alert <objects/alert>`
     - Defines an alert rule triggered by metric conditions. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`MessagingGateway <objects/messaging_gateway>`
     - Defines an account that sends text and chat messages, used by alert channels. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`EventTracingLevel <objects/event_tracing_level>`
     - Defines a custom logging level override for a specific event type.
     - ``get``, ``set``, ``query``

More
----

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Search <objects/search>`
     - Configures full-text search indexing for emails, calendars, contacts, files, and tracing.
     - ``get``, ``set``
   * - :doc:`TaskManager <objects/task_manager>`
     - Configures how background tasks are retried after transient failures.
     - ``get``, ``set``
   * - :doc:`AiModel <objects/ai_model>`
     - Defines an AI model endpoint used by AI-assisted features such as the spam classifier and the Sieve llm\_prompt function. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`Application <objects/application>`
     - Defines a web application served by the server.
     - ``get``, ``set``, ``query``
   * - :doc:`Branding <objects/branding>`
     - Server-wide branding of the login, RSVP and other public pages and of the emails the server sends. Tenants and domains can override each field unless it is locked.
     - ``get``, ``set``
   * - :doc:`Enterprise <objects/enterprise>`
     - Configures enterprise licensing.
     - ``get``, ``set``
