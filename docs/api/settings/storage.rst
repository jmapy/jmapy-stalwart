Storage
=======

The objects under Settings › Storage in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`DataStore <../objects/data_store>`
     - Configures the primary data store backend.
     - ``get``, ``set``
   * - :doc:`BlobStore <../objects/blob_store>`
     - Configures the blob storage backend for messages and files.
     - ``get``, ``set``
   * - :doc:`SearchStore <../objects/search_store>`
     - Configures the full-text search backend.
     - ``get``, ``set``
   * - :doc:`InMemoryStore <../objects/in_memory_store>`
     - Configures the in-memory cache and lookup store.
     - ``get``, ``set``
   * - :doc:`TracingStore <../objects/tracing_store>`
     - Configures the storage backend for tracing data. *Enterprise.*
     - ``get``, ``set``
   * - :doc:`MetricsStore <../objects/metrics_store>`
     - Configures the storage backend for metrics data. *Enterprise.*
     - ``get``, ``set``
   * - :doc:`DataRetention <../objects/data_retention>`
     - Configures data retention policies, expunge schedules, and archival settings.
     - ``get``, ``set``
   * - :doc:`Cache <../objects/cache>`
     - Configures in-memory cache sizes for data, DNS records, and authorization tokens.
     - ``get``, ``set``

.. toctree::
   :hidden:

   ../objects/data_store
   ../objects/blob_store
   ../objects/search_store
   ../objects/in_memory_store
   ../objects/tracing_store
   ../objects/metrics_store
   ../objects/data_retention
   ../objects/cache
