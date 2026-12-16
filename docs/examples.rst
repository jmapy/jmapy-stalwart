Examples
========

A few things an administrator does often. Each example runs in a session
started as in :doc:`usage`, with these imports:

.. code-block:: python

   from datetime import UTC, datetime, timedelta

   from jmapy.capability.stalwart import (
       Account,
       BlockedIp,
       Domain,
       EmailAlias,
       GroupAccount,
       PasswordCredential,
       QueuedMessage,
       StorageQuota,
       UserAccount
   )

Add a domain
------------

.. code-block:: python

   response = await session.execute(
       Domain.set(
           create={"new": Domain(name="example.net")}
       )
   )
   result = response.expect_first()
   if result.not_created:
       print("Refused:", result.not_created["new"].type)
   else:
       assert result.created is not None
       domain_id = result.created["new"].id

       response = await session.execute(
           Domain.get(
               ids=[domain_id],
               properties=[Domain.name, Domain.dns_zone_file]
           )
       )
       (domain,) = response.expect_first().list
       print(domain.dns_zone_file)

A domain needs only its name: the server gives it its own DKIM, certificate and
DNS settings. ``dns_zone_file`` is the DNS records to publish for it, as a zone
file: the MX, SPF and DMARC records among them, and the DKIM ones once the
server has made the domain's keys, a moment later. The other examples create
accounts in ``domain_id``.

Create a user
-------------

.. code-block:: python

   user = UserAccount(
       name="alice",
       domain_id=domain_id,
       description="Alice Example",
       credentials={
           "0": PasswordCredential(secret="correct horse battery staple")
       },
       aliases={
           "0": EmailAlias(name="a.example", domain_id=domain_id)
       },
       quotas={StorageQuota.MAX_DISK_QUOTA: 5_000_000_000}
   )
   response = await session.execute(
       Account.set(
           create={"alice": user}
       )
   )
   result = response.expect_first()
   if result.not_created:
       print("Refused:", result.not_created["alice"].type)
   else:
       assert result.created is not None
       alice_id = result.created["alice"].id

Alice logs in as ``alice@example.net``, also gets the mail for
``a.example@example.net``, and can store 5 GB. An account's name is the part of
its address before the ``@``, and its domain the rest. The server refuses a
password it finds too weak.

Find an account and reset its password
--------------------------------------

.. code-block:: python

   response = await session.execute(
       Account.query(
           filter=Account.name == "alice"
       ).then(
           lambda found: Account.get(found.ids)
       )
   )
   _, accounts = response.expect_all()
   (alice,) = accounts.list
   print(alice.email_address, alice.used_disk_quota)

   response = await session.execute(
       Account.set(
           update={
               alice.id: {
                   UserAccount.credentials["0"]: PasswordCredential(
                       secret="a new and longer passphrase"
                   )
               }
           }
       )
   )
   result = response.expect_first()
   if result.not_updated:
       print("Refused:", result.not_updated[alice.id].type)

The query and the ``get`` are one request: ``found.ids`` stands for the ids the
query finds. The patch replaces the one credential, the password, and leaves
any app passwords and API keys the account has, which are credentials too. The
server never sends a password back: a secret reads as ``****``.

Put users in a group
--------------------

.. code-block:: python

   response = await session.execute(
       Account.set(
           create={
               "staff": GroupAccount(
                   name="staff",
                   domain_id=domain_id,
                   description="Everyone"
               )
           }
       )
   )
   created = response.expect_first().created
   assert created is not None
   staff_id = created["staff"].id

   response = await session.execute(
       Account.set(
           update={
               alice_id: {UserAccount.member_group_ids[staff_id]: True}
           }
       )
   )

Mail for ``staff@example.net`` now reaches Alice, with every other member. To
take her out again, patch the same path to ``None``. A new user can be put in
its groups as it is made, with ``member_group_ids={staff_id: True}``.

Delete an account
-----------------

.. code-block:: python

   response = await session.execute(
       Account.set(
           destroy=[alice_id]
       )
   )
   result = response.expect_first()
   if result.not_destroyed:
       print("Refused:", result.not_destroyed[alice_id].type)

The account goes, with its mail. A domain can't be destroyed while it has
accounts: the server refuses, with ``objectIsLinked``.

Block an address
----------------

.. code-block:: python

   response = await session.execute(
       BlockedIp.set(
           create={
               "one": BlockedIp(address="203.0.113.7"),
               "network": BlockedIp(
                   address="198.51.100.0/24",
                   expires_at=datetime.now(UTC) + timedelta(days=1)
               )
           }
       )
   )
   response.expect_first()

   response = await session.execute(
       BlockedIp.query(
           filter=BlockedIp.address == "203.0.113.7"
       )
   )
   response = await session.execute(
       BlockedIp.set(
           destroy=response.expect_first().ids
       )
   )

The server refuses every connection from a blocked address, or from a network
in CIDR notation. A block with no ``expires_at`` lasts until it is destroyed,
as the last two calls do for the first address. The server's own blocks, of
addresses that fail to log in too often, are in the same list, each with its
``reason``.

See what is in the queue
------------------------

.. code-block:: python

   response = await session.execute(
       QueuedMessage.query().then(
           lambda found: QueuedMessage.get(found.ids)
       )
   )
   _, queued = response.expect_all()
   for message in queued.list:
       print(message.return_path, message.created_at, message.next_retry)
       for address, recipient in message.recipients.items():
           print("  ", address, recipient.status.data_type, recipient.retry_count)

Each message waiting to be delivered is listed with its sender and, for each
recipient, how its delivery stands: ``Scheduled``, or ``TemporaryFailure``
after a try that failed, whose ``recipient.status.error_message`` says why. To
find the messages for one address, query with
``filter=QueuedMessage.filter_to("bob@example.com")``. Patching a message's
``next_retry`` reschedules its next try, and destroying it cancels its delivery.
