Credentials
===========

The objects under Account › Credentials in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`AccountPassword <../objects/account_password>`
     - Password-based authentication credential.
     - ``get``, ``set``
   * - :doc:`Passkey <../objects/passkey>`
     - Passkey for passwordless sign-in to the account.
     - ``get``, ``set``, ``query``
   * - :doc:`AppPassword <../objects/app_password>`
     - App password credential for programmatic access.
     - ``get``, ``set``, ``query``
   * - :doc:`ApiKey <../objects/api_key>`
     - API key credential for programmatic access.
     - ``get``, ``set``, ``query``
   * - :doc:`OAuthGrant <../objects/oauth_grant>`
     - Authorization granted by an account to an OAuth application. Deleting it signs the application out.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/account_password
   ../objects/passkey
   ../objects/app_password
   ../objects/api_key
   ../objects/oauth_grant
