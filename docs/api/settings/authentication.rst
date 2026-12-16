Authentication
==============

The objects under Settings › Authentication in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Authentication <../objects/authentication>`
     - Configures authentication settings including password policies and default roles.
     - ``get``, ``set``
   * - :doc:`Directory <../objects/directory>`
     - Defines an external directory for account authentication and lookups.
     - ``get``, ``set``, ``query``
   * - :doc:`OidcProvider <../objects/oidc_provider>`
     - Configures the OAuth and OpenID Connect provider settings.
     - ``get``, ``set``

.. toctree::
   :hidden:

   ../objects/authentication
   ../objects/directory
   ../objects/oidc_provider
