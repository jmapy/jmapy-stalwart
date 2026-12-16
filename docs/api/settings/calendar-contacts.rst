Calendar & Contacts
===================

The objects under Settings › Calendar & Contacts in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Calendar <../objects/calendar>`
     - Configures calendar settings including iCalendar limits and default names.
     - ``get``, ``set``
   * - :doc:`CalendarScheduling <../objects/calendar_scheduling>`
     - Configures calendar scheduling, iTIP messaging, and HTTP RSVP settings.
     - ``get``, ``set``
   * - :doc:`CalendarAlarm <../objects/calendar_alarm>`
     - Configures calendar alarm email notifications.
     - ``get``, ``set``
   * - :doc:`VideoProvider <../objects/video_provider>`
     - Defines a video conferencing service that creates meeting rooms for bookings and finalized polls. Invitations carry a stable server link that sends hosts and guests to the room with their own role.
     - ``get``, ``set``, ``query``
   * - :doc:`AddressBook <../objects/address_book>`
     - Configures address book and contact storage settings.
     - ``get``, ``set``

.. toctree::
   :hidden:

   ../objects/calendar
   ../objects/calendar_scheduling
   ../objects/calendar_alarm
   ../objects/video_provider
   ../objects/address_book
