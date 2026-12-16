Management
==========

What an administrator works with day to day: the accounts and domains, the message queue, the reports and logs, and the server's tasks.

.. toctree::
   :hidden:

   management/directory
   management/domains
   management/emails
   management/reports
   management/observability
   management/tasks
   objects/cluster_node
   objects/action

Directory
---------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Account <objects/account>`
     - Defines a user or group account for authentication and email access.
     - ``get``, ``set``, ``query``
   * - :doc:`MailingList <objects/mailing_list>`
     - Defines a mailing list that distributes messages to a group of recipients.
     - ``get``, ``set``, ``query``
   * - :doc:`Tenant <objects/tenant>`
     - Defines a tenant for multi-tenant environments with isolated resources and quotas. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`Role <objects/role>`
     - Defines a named set of permissions that can be assigned to accounts and groups.
     - ``get``, ``set``, ``query``
   * - :doc:`OAuthClient <objects/oauth_client>`
     - Defines a registered OAuth client application.
     - ``get``, ``set``, ``query``

Domains
-------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Domain <objects/domain>`
     - Defines an email domain and its DNS, DKIM, and TLS certificate settings.
     - ``get``, ``set``, ``query``
   * - :doc:`DkimSignature <objects/dkim_signature>`
     - Defines a DKIM signature used to sign outgoing email messages.
     - ``get``, ``set``, ``query``

Emails
------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`QueuedMessage <objects/queued_message>`
     - Represents a queued email message pending delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`Trace <objects/trace>`
     - Stores a message delivery trace with associated events. *Enterprise.*
     - ``get``, ``query``
   * - :doc:`PublicOptOut <objects/public_opt_out>`
     - An email address that stopped poll or booking email from this server, outside invitations and changes to meetings it is part of.
     - ``get``, ``set``, ``query``

Reports
-------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`DmarcExternalReport <objects/dmarc_external_report>`
     - Stores a DMARC aggregate report received from an external source.
     - ``get``, ``set``, ``query``
   * - :doc:`TlsExternalReport <objects/tls_external_report>`
     - Stores a TLS aggregate report received from an external source.
     - ``get``, ``set``, ``query``
   * - :doc:`ArfExternalReport <objects/arf_external_report>`
     - Stores an ARF feedback report received from an external source.
     - ``get``, ``set``, ``query``
   * - :doc:`DmarcInternalReport <objects/dmarc_internal_report>`
     - Stores an outbound DMARC aggregate report pending delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`TlsInternalReport <objects/tls_internal_report>`
     - Stores an outbound TLS aggregate report pending delivery.
     - ``get``, ``set``, ``query``

Observability
-------------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Log <objects/log>`
     - Represents a server log entry.
     - ``get``, ``query``

Tasks
-----

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Task <objects/task>`
     - Represents a background task scheduled for execution.
     - ``get``, ``set``, ``query``
   * - :doc:`IndexQueueStatus <objects/index_queue_status>`
     - Represents the processing state of a search index queue.
     - ``get``, ``set``, ``query``

More
----

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`ClusterNode <objects/cluster_node>`
     - Represents a node in the cluster.
     - ``get``, ``query``
   * - :doc:`Action <objects/action>`
     - Defines server management actions such as reloads, troubleshooting and cache operations.
     - ``set``
