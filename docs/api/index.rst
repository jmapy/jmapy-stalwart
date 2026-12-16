API reference
=============

Every object of the management API of Stalwart 1.3.0 is a class here, with the methods Stalwart has for it. The reference is generated from the schema Stalwart 1.3.0 publishes, and is arranged as Stalwart's WebUI arranges the same objects: under **Management**, **Settings** and **Account**, in the groups of each menu. To find an object by its name, see :doc:`all`.

The methods themselves, such as ``Domain.get`` and ``Account.set``, are jmapy's, and are in `jmapy's API reference <https://jmapy.github.io/jmapy/api/requests.html>`_. What each object and property means to the server is in `Stalwart's reference <https://stalw.art/docs/ref/>`_, which every object's page here links to.

.. toctree::
   :hidden:

   capability
   management
   settings
   account
   other
   all
   common
   enums

Management
----------

What an administrator works with day to day: the accounts and domains, the message queue, the reports and logs, and the server's tasks.

.. list-table::
   :header-rows: 1

   * - Group
     - Objects
   * - :doc:`Directory <management/directory>`
     - :doc:`Account <objects/account>`, :doc:`MailingList <objects/mailing_list>`, :doc:`Tenant <objects/tenant>`, :doc:`Role <objects/role>`, :doc:`OAuthClient <objects/oauth_client>`
   * - :doc:`Domains <management/domains>`
     - :doc:`Domain <objects/domain>`, :doc:`DkimSignature <objects/dkim_signature>`
   * - :doc:`Emails <management/emails>`
     - :doc:`QueuedMessage <objects/queued_message>`, :doc:`Trace <objects/trace>`, :doc:`PublicOptOut <objects/public_opt_out>`
   * - :doc:`Reports <management/reports>`
     - :doc:`DmarcExternalReport <objects/dmarc_external_report>`, :doc:`TlsExternalReport <objects/tls_external_report>`, :doc:`ArfExternalReport <objects/arf_external_report>`, :doc:`DmarcInternalReport <objects/dmarc_internal_report>`, :doc:`TlsInternalReport <objects/tls_internal_report>`
   * - :doc:`Observability <management/observability>`
     - :doc:`Log <objects/log>`
   * - :doc:`Tasks <management/tasks>`
     - :doc:`Task <objects/task>`, :doc:`IndexQueueStatus <objects/index_queue_status>`
   * - :doc:`More <management>`
     - :doc:`ClusterNode <objects/cluster_node>`, :doc:`Action <objects/action>`

Settings
--------

The server's configuration: its listeners and protocols, storage, authentication, TLS, the MTA, the spam filter and the rest.

.. list-table::
   :header-rows: 1

   * - Group
     - Objects
   * - :doc:`Network <settings/network>`
     - :doc:`SystemSettings <objects/system_settings>`, :doc:`NetworkListener <objects/network_listener>`, :doc:`Http <objects/http>`, :doc:`HttpForm <objects/http_form>`, :doc:`Jmap <objects/jmap>`, :doc:`Imap <objects/imap>`, :doc:`WebDav <objects/web_dav>`, :doc:`Exchange <objects/exchange>`, :doc:`Metadata <objects/metadata>`, :doc:`Asn <objects/asn>`, :doc:`DnsServer <objects/dns_server>`, :doc:`DnsResolver <objects/dns_resolver>`
   * - :doc:`Storage <settings/storage>`
     - :doc:`DataStore <objects/data_store>`, :doc:`BlobStore <objects/blob_store>`, :doc:`SearchStore <objects/search_store>`, :doc:`InMemoryStore <objects/in_memory_store>`, :doc:`TracingStore <objects/tracing_store>`, :doc:`MetricsStore <objects/metrics_store>`, :doc:`DataRetention <objects/data_retention>`, :doc:`Cache <objects/cache>`
   * - :doc:`Authentication <settings/authentication>`
     - :doc:`Authentication <objects/authentication>`, :doc:`Directory <objects/directory>`, :doc:`OidcProvider <objects/oidc_provider>`
   * - :doc:`TLS <settings/tls>`
     - :doc:`Certificate <objects/certificate>`, :doc:`AcmeProvider <objects/acme_provider>`
   * - :doc:`MTA <settings/mta>`
     - :doc:`MtaStageConnect <objects/mta_stage_connect>`, :doc:`MtaStageEhlo <objects/mta_stage_ehlo>`, :doc:`MtaStageAuth <objects/mta_stage_auth>`, :doc:`MtaStageMail <objects/mta_stage_mail>`, :doc:`MtaStageRcpt <objects/mta_stage_rcpt>`, :doc:`MtaStageData <objects/mta_stage_data>`, :doc:`MtaExtensions <objects/mta_extensions>`, :doc:`MtaInboundSession <objects/mta_inbound_session>`, :doc:`SenderAuth <objects/sender_auth>`, :doc:`MtaSts <objects/mta_sts>`, :doc:`MtaOutboundStrategy <objects/mta_outbound_strategy>`, :doc:`MtaRoute <objects/mta_route>`, :doc:`MtaConnectionStrategy <objects/mta_connection_strategy>`, :doc:`MtaTlsStrategy <objects/mta_tls_strategy>`, :doc:`MtaDeliverySchedule <objects/mta_delivery_schedule>`, :doc:`MtaVirtualQueue <objects/mta_virtual_queue>`, :doc:`MtaInboundThrottle <objects/mta_inbound_throttle>`, :doc:`MtaOutboundThrottle <objects/mta_outbound_throttle>`, :doc:`MtaQueueQuota <objects/mta_queue_quota>`, :doc:`ReportSettings <objects/report_settings>`, :doc:`DkimReportSettings <objects/dkim_report_settings>`, :doc:`DmarcReportSettings <objects/dmarc_report_settings>`, :doc:`SpfReportSettings <objects/spf_report_settings>`, :doc:`TlsReportSettings <objects/tls_report_settings>`, :doc:`DsnReportSettings <objects/dsn_report_settings>`, :doc:`MtaMilter <objects/mta_milter>`, :doc:`MtaHook <objects/mta_hook>`
   * - :doc:`Cluster <settings/cluster>`
     - :doc:`Coordinator <objects/coordinator>`, :doc:`ClusterRole <objects/cluster_role>`
   * - :doc:`Spam Filter <settings/spam-filter>`
     - :doc:`SpamSettings <objects/spam_settings>`, :doc:`SpamClassifier <objects/spam_classifier>`, :doc:`SpamAi <objects/spam_ai>`, :doc:`SpamPyzor <objects/spam_pyzor>`, :doc:`SpamRule <objects/spam_rule>`, :doc:`SpamTag <objects/spam_tag>`, :doc:`SpamDnsblSettings <objects/spam_dnsbl_settings>`, :doc:`SpamDnsblServer <objects/spam_dnsbl_server>`, :doc:`MemoryLookupKey <objects/memory_lookup_key>`, :doc:`SpamFileExtension <objects/spam_file_extension>`
   * - :doc:`Email <settings/email>`
     - :doc:`Email <objects/email>`
   * - :doc:`Calendar & Contacts <settings/calendar-contacts>`
     - :doc:`Calendar <objects/calendar>`, :doc:`CalendarScheduling <objects/calendar_scheduling>`, :doc:`CalendarAlarm <objects/calendar_alarm>`, :doc:`VideoProvider <objects/video_provider>`, :doc:`AddressBook <objects/address_book>`
   * - :doc:`Files & Sharing <settings/files-sharing>`
     - :doc:`FileStorage <objects/file_storage>`, :doc:`Sharing <objects/sharing>`
   * - :doc:`Sieve <settings/sieve>`
     - :doc:`SieveSystemInterpreter <objects/sieve_system_interpreter>`, :doc:`SieveUserInterpreter <objects/sieve_user_interpreter>`, :doc:`SieveSystemScript <objects/sieve_system_script>`, :doc:`SieveUserScript <objects/sieve_user_script>`
   * - :doc:`Security <settings/security>`
     - :doc:`Security <objects/security>`, :doc:`BlockedIp <objects/blocked_ip>`, :doc:`AllowedIp <objects/allowed_ip>`
   * - :doc:`Encryption <settings/encryption>`
     - :doc:`Encryption <objects/encryption>`, :doc:`ExternalPublicKey <objects/external_public_key>`, :doc:`SmimeTrustAnchor <objects/smime_trust_anchor>`, :doc:`SymmetricKey <objects/symmetric_key>`
   * - :doc:`Lookups <settings/lookups>`
     - :doc:`HttpLookup <objects/http_lookup>`, :doc:`StoreLookup <objects/store_lookup>`, :doc:`MemoryLookupKeyValue <objects/memory_lookup_key_value>`
   * - :doc:`Telemetry <settings/telemetry>`
     - :doc:`Tracer <objects/tracer>`, :doc:`Metrics <objects/metrics>`, :doc:`WebHook <objects/web_hook>`, :doc:`Alert <objects/alert>`, :doc:`MessagingGateway <objects/messaging_gateway>`, :doc:`EventTracingLevel <objects/event_tracing_level>`
   * - :doc:`More <settings>`
     - :doc:`Search <objects/search>`, :doc:`TaskManager <objects/task_manager>`, :doc:`AiModel <objects/ai_model>`, :doc:`Application <objects/application>`, :doc:`Branding <objects/branding>`, :doc:`Enterprise <objects/enterprise>`

Account self-service
--------------------

What a signed-in account manages for itself: its credentials, its filters, its keys. These act on the account the session is logged in as.

.. list-table::
   :header-rows: 1

   * - Group
     - Objects
   * - :doc:`Credentials <account/credentials>`
     - :doc:`AccountPassword <objects/account_password>`, :doc:`Passkey <objects/passkey>`, :doc:`AppPassword <objects/app_password>`, :doc:`ApiKey <objects/api_key>`, :doc:`OAuthGrant <objects/oauth_grant>`
   * - :doc:`Calendars <account/calendars>`
     - :doc:`CalendarSettings <objects/calendar_settings>`, :doc:`BookingProfile <objects/booking_profile>`
   * - :doc:`Filters & Auto-Replies <account/filters-auto-replies>`
     - :doc:`MailRule <objects/mail_rule>`, :doc:`BlockedSender <objects/blocked_sender>`, :doc:`SafeSender <objects/safe_sender>`
   * - :doc:`Scheduling <account/scheduling>`
     - :doc:`BookingPage <objects/booking_page>`, :doc:`Booking <objects/booking>`, :doc:`Poll <objects/poll>`, :doc:`PollResponse <objects/poll_response>`
   * - :doc:`More <account>`
     - :doc:`AccountSettings <objects/account_settings>`, :doc:`MaskedEmail <objects/masked_email>`, :doc:`ArchivedItem <objects/archived_item>`, :doc:`SpamTrainingSample <objects/spam_training_sample>`, :doc:`PublicKey <objects/public_key>`

Other objects
-------------

No menu of the WebUI has these: :doc:`BookingSlot <objects/booking_slot>`, :doc:`Bootstrap <objects/bootstrap>`, :doc:`Metric <objects/metric>`. See :doc:`other`.
