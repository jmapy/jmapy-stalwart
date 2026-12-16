Account self-service
====================

What a signed-in account manages for itself: its credentials, its filters, its keys. These act on the account the session is logged in as.

.. toctree::
   :hidden:

   account/credentials
   objects/account_settings
   objects/masked_email
   objects/archived_item
   objects/spam_training_sample
   objects/public_key

Credentials
-----------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`AccountPassword <objects/account_password>`
     - Password-based authentication credential.
     - ``get``, ``set``
   * - :doc:`AppPassword <objects/app_password>`
     - App password credential for programmatic access.
     - ``get``, ``set``, ``query``
   * - :doc:`ApiKey <objects/api_key>`
     - API key credential for programmatic access.
     - ``get``, ``set``, ``query``
   * - :doc:`OAuthGrant <objects/oauth_grant>`
     - Authorization granted by an account to an OAuth application. Deleting it signs the application out.
     - ``get``, ``set``, ``query``

More
----

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`AccountSettings <objects/account_settings>`
     - Configures default account settings for locale and encryption.
     - ``get``, ``set``
   * - :doc:`MaskedEmail <objects/masked_email>`
     - Defines a masked email address for privacy protection. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`ArchivedItem <objects/archived_item>`
     - Represents an archived item that can be restored. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`SpamTrainingSample <objects/spam_training_sample>`
     - Stores an email sample used for spam classifier training.
     - ``get``, ``set``, ``query``
   * - :doc:`PublicKey <objects/public_key>`
     - Defines a public key for email encryption (OpenPGP or S/MIME).
     - ``get``, ``set``, ``query``
