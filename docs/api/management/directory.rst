Directory
=========

The objects under Management › Directory in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Account <../objects/account>`
     - Defines a user or group account for authentication and email access.
     - ``get``, ``set``, ``query``
   * - :doc:`MailingList <../objects/mailing_list>`
     - Defines a mailing list that distributes messages to a group of recipients.
     - ``get``, ``set``, ``query``
   * - :doc:`Tenant <../objects/tenant>`
     - Defines a tenant for multi-tenant environments with isolated resources and quotas. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`Role <../objects/role>`
     - Defines a named set of permissions that can be assigned to accounts, groups, or tenants.
     - ``get``, ``set``, ``query``
   * - :doc:`OAuthClient <../objects/oauth_client>`
     - Defines a registered OAuth client application.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/account
   ../objects/mailing_list
   ../objects/tenant
   ../objects/role
   ../objects/oauth_client
