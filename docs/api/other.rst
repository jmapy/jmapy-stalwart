Other objects
=============

The objects no menu of Stalwart's WebUI has.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`BookingSlot <objects/booking_slot>`
     - A time a booking page offers for one meeting length, computed on every query and never stored. Query with pageId, duration and a start range no wider than the booking slot range setting, optionally leaving one booking of the page out of the calculation. The id carries the start, the length and the seats left when queried; get returns them without checking again.
     - ``get``, ``query``
   * - :doc:`Bootstrap <objects/bootstrap>`
     - Initial setup shown the first time Stalwart starts. Configures the server's identity, storage, user accounts, logging, and DNS management.
     - ``get``, ``set``
   * - :doc:`Metric <objects/metric>`
     - Stores a collected server metric data point. *Enterprise.*
     - ``get``, ``query``

.. toctree::
   :hidden:

   objects/booking_slot
   objects/bootstrap
   objects/metric
