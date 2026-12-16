Sieve
=====

The objects under Settings › Sieve in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`SieveSystemInterpreter <../objects/sieve_system_interpreter>`
     - Configures the system-level Sieve script interpreter settings and limits.
     - ``get``, ``set``
   * - :doc:`SieveUserInterpreter <../objects/sieve_user_interpreter>`
     - Configures the user-level Sieve script interpreter settings and limits.
     - ``get``, ``set``
   * - :doc:`SieveSystemScript <../objects/sieve_system_script>`
     - Defines a system Sieve script executed by the server.
     - ``get``, ``set``, ``query``
   * - :doc:`SieveUserScript <../objects/sieve_user_script>`
     - Defines a global Sieve script available for user imports.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/sieve_system_interpreter
   ../objects/sieve_user_interpreter
   ../objects/sieve_system_script
   ../objects/sieve_user_script
