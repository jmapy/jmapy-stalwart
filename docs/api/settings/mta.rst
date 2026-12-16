MTA
===

The objects under Settings › MTA in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`MtaStageConnect <../objects/mta_stage_connect>`
     - Configures SMTP connection greeting and hostname settings.
     - ``get``, ``set``
   * - :doc:`MtaStageEhlo <../objects/mta_stage_ehlo>`
     - Configures EHLO command requirements and validation.
     - ``get``, ``set``
   * - :doc:`MtaStageAuth <../objects/mta_stage_auth>`
     - Configures SMTP authentication requirements and error handling.
     - ``get``, ``set``
   * - :doc:`MtaStageMail <../objects/mta_stage_mail>`
     - Configures MAIL FROM stage processing and sender validation.
     - ``get``, ``set``
   * - :doc:`MtaStageRcpt <../objects/mta_stage_rcpt>`
     - Configures RCPT TO stage processing and recipient validation.
     - ``get``, ``set``
   * - :doc:`MtaStageData <../objects/mta_stage_data>`
     - Configures message processing rules for the SMTP DATA stage.
     - ``get``, ``set``
   * - :doc:`MtaExtensions <../objects/mta_extensions>`
     - Configures SMTP protocol extensions offered to clients.
     - ``get``, ``set``
   * - :doc:`MtaInboundSession <../objects/mta_inbound_session>`
     - Configures inbound SMTP session timeouts and transfer limits.
     - ``get``, ``set``
   * - :doc:`SenderAuth <../objects/sender_auth>`
     - Configures sender authentication verification including DKIM, SPF, DMARC, and ARC.
     - ``get``, ``set``
   * - :doc:`MtaSts <../objects/mta_sts>`
     - Configures the MTA-STS policy for the server.
     - ``get``, ``set``
   * - :doc:`MtaOutboundStrategy <../objects/mta_outbound_strategy>`
     - Configures outbound message delivery routing, scheduling, and TLS strategies.
     - ``get``, ``set``
   * - :doc:`MtaRoute <../objects/mta_route>`
     - Defines a routing rule for outbound message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaConnectionStrategy <../objects/mta_connection_strategy>`
     - Defines a connection strategy for outbound message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaTlsStrategy <../objects/mta_tls_strategy>`
     - Defines a TLS security strategy for outbound connections.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaDeliverySchedule <../objects/mta_delivery_schedule>`
     - Defines retry and notification intervals for message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaVirtualQueue <../objects/mta_virtual_queue>`
     - Defines a virtual queue for organizing outbound message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaInboundThrottle <../objects/mta_inbound_throttle>`
     - Defines an inbound rate limit rule for SMTP connections.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaOutboundThrottle <../objects/mta_outbound_throttle>`
     - Defines an outbound rate limit rule for message delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaQueueQuota <../objects/mta_queue_quota>`
     - Defines a quota rule for message queues.
     - ``get``, ``set``, ``query``
   * - :doc:`ReportSettings <../objects/report_settings>`
     - Configures inbound report analysis and outbound report settings.
     - ``get``, ``set``
   * - :doc:`DkimReportSettings <../objects/dkim_report_settings>`
     - Configures DKIM authentication failure report generation.
     - ``get``, ``set``
   * - :doc:`DmarcReportSettings <../objects/dmarc_report_settings>`
     - Configures DMARC aggregate and failure report generation.
     - ``get``, ``set``
   * - :doc:`SpfReportSettings <../objects/spf_report_settings>`
     - Configures SPF authentication failure report generation.
     - ``get``, ``set``
   * - :doc:`TlsReportSettings <../objects/tls_report_settings>`
     - Configures TLS aggregate report generation.
     - ``get``, ``set``
   * - :doc:`DsnReportSettings <../objects/dsn_report_settings>`
     - Configures Delivery Status Notification (DSN) report generation.
     - ``get``, ``set``
   * - :doc:`MtaMilter <../objects/mta_milter>`
     - Defines a Milter filter endpoint for message processing.
     - ``get``, ``set``, ``query``
   * - :doc:`MtaHook <../objects/mta_hook>`
     - Defines an MTA hook endpoint for message processing.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/mta_stage_connect
   ../objects/mta_stage_ehlo
   ../objects/mta_stage_auth
   ../objects/mta_stage_mail
   ../objects/mta_stage_rcpt
   ../objects/mta_stage_data
   ../objects/mta_extensions
   ../objects/mta_inbound_session
   ../objects/sender_auth
   ../objects/mta_sts
   ../objects/mta_outbound_strategy
   ../objects/mta_route
   ../objects/mta_connection_strategy
   ../objects/mta_tls_strategy
   ../objects/mta_delivery_schedule
   ../objects/mta_virtual_queue
   ../objects/mta_inbound_throttle
   ../objects/mta_outbound_throttle
   ../objects/mta_queue_quota
   ../objects/report_settings
   ../objects/dkim_report_settings
   ../objects/dmarc_report_settings
   ../objects/spf_report_settings
   ../objects/tls_report_settings
   ../objects/dsn_report_settings
   ../objects/mta_milter
   ../objects/mta_hook
