Reports
=======

The objects under Management › Reports in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`DmarcExternalReport <../objects/dmarc_external_report>`
     - Stores a DMARC aggregate report received from an external source.
     - ``get``, ``set``, ``query``
   * - :doc:`TlsExternalReport <../objects/tls_external_report>`
     - Stores a TLS aggregate report received from an external source.
     - ``get``, ``set``, ``query``
   * - :doc:`ArfExternalReport <../objects/arf_external_report>`
     - Stores an ARF feedback report received from an external source.
     - ``get``, ``set``, ``query``
   * - :doc:`DmarcInternalReport <../objects/dmarc_internal_report>`
     - Stores an outbound DMARC aggregate report pending delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`TlsInternalReport <../objects/tls_internal_report>`
     - Stores an outbound TLS aggregate report pending delivery.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/dmarc_external_report
   ../objects/tls_external_report
   ../objects/arf_external_report
   ../objects/dmarc_internal_report
   ../objects/tls_internal_report
