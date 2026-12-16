Telemetry
=========

The objects under Settings › Telemetry in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Tracer <../objects/tracer>`
     - Defines a logging and tracing output method.
     - ``get``, ``set``, ``query``
   * - :doc:`Metrics <../objects/metrics>`
     - Configures metrics collection and export via OpenTelemetry and Prometheus.
     - ``get``, ``set``
   * - :doc:`WebHook <../objects/web_hook>`
     - Defines a webhook endpoint for event notifications.
     - ``get``, ``set``, ``query``
   * - :doc:`Alert <../objects/alert>`
     - Defines an alert rule triggered by metric conditions. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`MessagingGateway <../objects/messaging_gateway>`
     - Defines an account that sends text and chat messages, used by alert channels. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`EventTracingLevel <../objects/event_tracing_level>`
     - Defines a custom logging level override for a specific event type.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/tracer
   ../objects/metrics
   ../objects/web_hook
   ../objects/alert
   ../objects/messaging_gateway
   ../objects/event_tracing_level
