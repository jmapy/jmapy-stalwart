SearchStore
===========

.. list-table::
   :stub-columns: 1

   * - In the API
     - ``x:SearchStore``
   * - Methods
     - ``SearchStore.get``, ``SearchStore.set``
   * - Kind
     - A singleton: one object, whose id is ``singleton``
   * - In the WebUI
     - Settings › Storage › Search Store
   * - Stalwart's reference
     - `SearchStore <https://stalw.art/docs/ref/object/search-store/>`__
   * - Import
     - ``from jmapy.capability.stalwart import SearchStore``

.. automodule:: jmapy.capability.stalwart.search.search_store
   :members:
   :exclude-members: SearchStore, SearchStoreDefault, ElasticSearchStore, MeilisearchStore

   .. autoclass:: SearchStore
      :members:

   .. autoclass:: SearchStoreDefault
      :members:

   .. autoclass:: ElasticSearchStore
      :members:

   .. autoclass:: MeilisearchStore
      :members:
