Scheduling
==========

The objects under Account › Scheduling in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`BookingPage <../objects/booking_page>`
     - A bookable meeting type: what visitors can book, when, where, with whom and under which rules.
     - ``get``, ``set``, ``query``
   * - :doc:`Booking <../objects/booking>`
     - A booking made on a booking page: an appointment or a group seat.
     - ``get``, ``set``, ``query``
   * - :doc:`Poll <../objects/poll>`
     - A group poll: proposed times or an availability grid, voted on through a public link or by invited participants.
     - ``get``, ``set``, ``query``
   * - :doc:`PollResponse <../objects/poll_response>`
     - One participant of a poll: an invitee, a voter, or both.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/booking_page
   ../objects/booking
   ../objects/poll
   ../objects/poll_response
