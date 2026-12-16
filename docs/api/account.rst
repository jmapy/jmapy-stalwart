Account self-service
====================

What a signed-in account manages for itself: its credentials, its filters, its keys. These act on the account the session is logged in as.

.. toctree::
   :hidden:

   account/credentials
   account/calendars
   account/filters-auto-replies
   account/scheduling
   objects/account_settings
   objects/masked_email
   objects/archived_item
   objects/spam_training_sample
   objects/public_key

Credentials
-----------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`AccountPassword <objects/account_password>`
     - Password-based authentication credential.
     - ``get``, ``set``
   * - :doc:`Passkey <objects/passkey>`
     - Passkey for passwordless sign-in to the account.
     - ``get``, ``set``, ``query``
   * - :doc:`AppPassword <objects/app_password>`
     - App password credential for programmatic access.
     - ``get``, ``set``, ``query``
   * - :doc:`ApiKey <objects/api_key>`
     - API key credential for programmatic access.
     - ``get``, ``set``, ``query``
   * - :doc:`OAuthGrant <objects/oauth_grant>`
     - Authorization granted by an account to an OAuth application. Deleting it signs the application out.
     - ``get``, ``set``, ``query``

Calendars
---------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`CalendarSettings <objects/calendar_settings>`
     - Calendar preferences of an account, such as the working hours published in free/busy answers and as the CalDAV calendar availability.
     - ``get``, ``set``
   * - :doc:`BookingProfile <objects/booking_profile>`
     - Public booking profile of a user or group account: the landing page that lists its booking pages, plus the availability schedules its pages use. Every user and group account has exactly one profile; resource accounts have none. Until it is first saved, it reads as unpublished with no link name; creating the account's first booking page publishes it with a link name taken from the account address.
     - ``get``, ``set``

Filters & Auto-Replies
----------------------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`MailRule <objects/mail_rule>`
     - A rule applied to mail delivered to the account: when a message matches its conditions, the rule's actions run.
     - ``get``, ``set``, ``query``
   * - :doc:`BlockedSender <objects/blocked_sender>`
     - A sender whose mail goes to the Junk folder.
     - ``get``, ``set``, ``query``
   * - :doc:`SafeSender <objects/safe_sender>`
     - A trusted sender whose mail is not moved to the Junk folder.
     - ``get``, ``set``, ``query``

Scheduling
----------

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`BookingPage <objects/booking_page>`
     - A bookable meeting type: what visitors can book, when, where, with whom and under which rules.
     - ``get``, ``set``, ``query``
   * - :doc:`Booking <objects/booking>`
     - A booking made on a booking page: an appointment or a group seat.
     - ``get``, ``set``, ``query``
   * - :doc:`Poll <objects/poll>`
     - A group poll: proposed times or an availability grid, voted on through a public link or by invited participants.
     - ``get``, ``set``, ``query``
   * - :doc:`PollResponse <objects/poll_response>`
     - One participant of a poll: an invitee, a voter, or both.
     - ``get``, ``set``, ``query``

More
----

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`AccountSettings <objects/account_settings>`
     - Configures default account settings for locale and encryption.
     - ``get``, ``set``
   * - :doc:`MaskedEmail <objects/masked_email>`
     - Defines a masked email address for privacy protection.
     - ``get``, ``set``, ``query``
   * - :doc:`ArchivedItem <objects/archived_item>`
     - Represents an archived item that can be restored. *Enterprise.*
     - ``get``, ``set``, ``query``
   * - :doc:`SpamTrainingSample <objects/spam_training_sample>`
     - Stores an email sample used for spam classifier training.
     - ``get``, ``set``, ``query``
   * - :doc:`PublicKey <objects/public_key>`
     - Defines a public key for email encryption (OpenPGP or S/MIME).
     - ``get``, ``set``, ``query``
