Security
========

The objects under Settings › Security in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Security <../objects/security>`
     - Configures automatic IP banning rules for abuse, authentication failures, and port scanning.
     - ``get``, ``set``
   * - :doc:`BlockedIp <../objects/blocked_ip>`
     - Defines a blocked IP address or network range.
     - ``get``, ``set``, ``query``
   * - :doc:`AllowedIp <../objects/allowed_ip>`
     - Defines an allowed IP address or network range.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/security
   ../objects/blocked_ip
   ../objects/allowed_ip
