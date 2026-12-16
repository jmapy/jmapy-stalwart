Spam Filter
===========

The objects under Settings › Spam Filter in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`SpamSettings <../objects/spam_settings>`
     - Configures global spam filter thresholds, greylisting, and trust settings.
     - ``get``, ``set``
   * - :doc:`SpamClassifier <../objects/spam_classifier>`
     - Configures the spam classifier model, training parameters, and auto-learning settings.
     - ``get``, ``set``
   * - :doc:`SpamAi <../objects/spam_ai>`
     - Configures the AI spam classifier. Spam rules whose condition references an AI\_ tag, directly or through a tag emitted by another such rule, run after the classifier; all other rules run before it. Rules that build tag names dynamically are not detected. *Enterprise.*
     - ``get``, ``set``
   * - :doc:`SpamPyzor <../objects/spam_pyzor>`
     - Configures the Pyzor collaborative spam detection service.
     - ``get``, ``set``
   * - :doc:`SpamRule <../objects/spam_rule>`
     - Defines a spam filter rule for message classification.
     - ``get``, ``set``, ``query``
   * - :doc:`SpamTag <../objects/spam_tag>`
     - Defines a score or action assigned to a spam classification tag.
     - ``get``, ``set``, ``query``
   * - :doc:`SpamDnsblSettings <../objects/spam_dnsbl_settings>`
     - Configures DNSBL query limits for spam filtering.
     - ``get``, ``set``
   * - :doc:`SpamDnsblServer <../objects/spam_dnsbl_server>`
     - Defines a DNSBL server used for spam filtering lookups.
     - ``get``, ``set``, ``query``
   * - :doc:`MemoryLookupKey <../objects/memory_lookup_key>`
     - Defines an in-memory lookup key for fast data access.
     - ``get``, ``set``, ``query``
   * - :doc:`SpamFileExtension <../objects/spam_file_extension>`
     - Defines a file extension classification rule for spam filtering.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/spam_settings
   ../objects/spam_classifier
   ../objects/spam_ai
   ../objects/spam_pyzor
   ../objects/spam_rule
   ../objects/spam_tag
   ../objects/spam_dnsbl_settings
   ../objects/spam_dnsbl_server
   ../objects/memory_lookup_key
   ../objects/spam_file_extension
