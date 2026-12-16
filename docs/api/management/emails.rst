Emails
======

The objects under Management › Emails in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`QueuedMessage <../objects/queued_message>`
     - Represents a queued email message pending delivery.
     - ``get``, ``set``, ``query``
   * - :doc:`Trace <../objects/trace>`
     - Stores a message delivery trace with associated events. *Enterprise.*
     - ``get``, ``query``
   * - :doc:`PublicOptOut <../objects/public_opt_out>`
     - An email address that stopped poll or booking email from this server, outside invitations and changes to meetings it is part of.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/queued_message
   ../objects/trace
   ../objects/public_opt_out
