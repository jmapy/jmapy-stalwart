TLS
===

The objects under Settings › TLS in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Certificate <../objects/certificate>`
     - Defines a TLS certificate and its associated private key.
     - ``get``, ``set``, ``query``
   * - :doc:`AcmeProvider <../objects/acme_provider>`
     - Defines an ACME provider for automatic TLS certificate management.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/certificate
   ../objects/acme_provider
