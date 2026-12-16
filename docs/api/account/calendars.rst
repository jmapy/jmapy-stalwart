Calendars
=========

The objects under Account › Calendars in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`CalendarSettings <../objects/calendar_settings>`
     - Calendar preferences of an account, such as the working hours published in free/busy answers and as the CalDAV calendar availability.
     - ``get``, ``set``
   * - :doc:`BookingProfile <../objects/booking_profile>`
     - Public booking profile of a user or group account: the landing page that lists its booking pages, plus the availability schedules its pages use. Every user and group account has exactly one profile; resource accounts have none. Until it is first saved, it reads as unpublished with no link name; creating the account's first booking page publishes it with a link name taken from the account address.
     - ``get``, ``set``

.. toctree::
   :hidden:

   ../objects/calendar_settings
   ../objects/booking_profile
