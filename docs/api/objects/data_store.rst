DataStore
=========

.. list-table::
   :stub-columns: 1

   * - In the API
     - ``x:DataStore``
   * - Methods
     - ``DataStore.get``, ``DataStore.set``
   * - Kind
     - A singleton: one object, whose id is ``singleton``
   * - In the WebUI
     - Settings › Storage › Data Store
   * - Stalwart's reference
     - `DataStore <https://stalw.art/docs/ref/object/data-store/>`__
   * - Import
     - ``from jmapy.capability.stalwart import DataStore``

.. automodule:: jmapy.capability.stalwart.data.data_store
   :members:
   :exclude-members: DataStore, RocksDbStore

   .. autoclass:: DataStore
      :members:

   .. autoclass:: RocksDbStore
      :members:
