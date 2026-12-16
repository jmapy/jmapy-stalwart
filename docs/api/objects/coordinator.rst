Coordinator
===========

.. list-table::
   :stub-columns: 1

   * - In the API
     - ``x:Coordinator``
   * - Methods
     - ``Coordinator.get``, ``Coordinator.set``
   * - Kind
     - A singleton: one object, whose id is ``singleton``
   * - In the WebUI
     - Settings › Cluster › Coordinator
   * - Stalwart's reference
     - `Coordinator <https://stalw.art/docs/ref/object/coordinator/>`__
   * - Import
     - ``from jmapy.capability.stalwart import Coordinator``

.. automodule:: jmapy.capability.stalwart.coordinator
   :members:
   :exclude-members: Coordinator, CoordinatorDisabled, CoordinatorDefault, KafkaCoordinator, NatsCoordinator, ZenohCoordinator

   .. autoclass:: Coordinator
      :members:

   .. autoclass:: CoordinatorDisabled
      :members:

   .. autoclass:: CoordinatorDefault
      :members:

   .. autoclass:: KafkaCoordinator
      :members:

   .. autoclass:: NatsCoordinator
      :members:

   .. autoclass:: ZenohCoordinator
      :members:
