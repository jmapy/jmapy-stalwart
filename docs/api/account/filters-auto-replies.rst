Filters & Auto-Replies
======================

The objects under Account › Filters & Auto-Replies in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`MailRule <../objects/mail_rule>`
     - A rule applied to mail delivered to the account: when a message matches its conditions, the rule's actions run.
     - ``get``, ``set``, ``query``
   * - :doc:`BlockedSender <../objects/blocked_sender>`
     - A sender whose mail goes to the Junk folder.
     - ``get``, ``set``, ``query``
   * - :doc:`SafeSender <../objects/safe_sender>`
     - A trusted sender whose mail is not moved to the Junk folder.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/mail_rule
   ../objects/blocked_sender
   ../objects/safe_sender
