BlobStore
=========

.. list-table::
   :stub-columns: 1

   * - In the API
     - ``x:BlobStore``
   * - Methods
     - ``BlobStore.get``, ``BlobStore.set``
   * - Kind
     - A singleton: one object, whose id is ``singleton``
   * - In the WebUI
     - Settings › Storage › Blob Store
   * - Stalwart's reference
     - `BlobStore <https://stalw.art/docs/ref/object/blob-store/>`__
   * - Import
     - ``from jmapy.capability.stalwart import BlobStore``

.. automodule:: jmapy.capability.stalwart.blob_store
   :members:
   :exclude-members: BlobStore, BlobStoreDefault, ShardedBlobStore, S3Store, AzureStore, FileSystemStore

   .. autoclass:: BlobStore
      :members:

   .. autoclass:: BlobStoreDefault
      :members:

   .. autoclass:: ShardedBlobStore
      :members:

   .. autoclass:: S3Store
      :members:

   .. autoclass:: AzureStore
      :members:

   .. autoclass:: FileSystemStore
      :members:
