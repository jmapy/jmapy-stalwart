Using it with jmapy
===================

jmapy-stalwart adds only Stalwart's management objects. The rest is jmapy's:
logins, sessions, method chains and result references, and the responses. If
you are new to jmapy, its `quickstart
<https://jmapy.github.io/jmapy/guide/quickstart.html>`_ explains those. This
page covers what jmapy-stalwart adds.

Starting a session
------------------

Pass `.StalwartCapability` to ``start_session``, and log in as an account that
may manage the server. A request for a management object then names the
capability in its ``using`` by itself.

.. code-block:: python

   import asyncio

   from jmapy.auth import BasicLogin
   from jmapy.session import start_session

   from jmapy.capability.stalwart import Domain, StalwartCapability


   async def main() -> None:
       login = BasicLogin("admin@example.org", "secret")
       async with start_session(
           login,
           StalwartCapability,
           jmap_session_endpoint="https://mail.example.org/.well-known/jmap"
       ) as session:
           response = await session.execute(
               Domain.get()
           )
           for domain in response.expect_first().list:
               print(domain.id, domain.name)


   asyncio.run(main())

Without ``jmap_session_endpoint``, jmapy finds the server through the SRV
records of the login's domain. A script does better with an `API key
<https://stalw.art/docs/auth/authentication/api-key/>`_ than with an
administrator's password: ``BearerLogin(key)``, from ``jmapy.auth``, logs in
with one, and needs the endpoint, as a key names no domain.

The session resource tells jmapy the server's URLs, which are of the hostname
the server is configured with. When those can't be reached from where the
client runs, as with a server in a container or behind a proxy,
``overwrite_session`` replaces them:

.. code-block:: python

   start_session(
       login,
       StalwartCapability,
       jmap_session_endpoint="http://localhost:8080/.well-known/jmap",
       overwrite_session={"api_url": "http://localhost:8080/jmap/"}
   )

What an account may do is up to its `permissions
<https://stalw.art/docs/ref/permissions/>`_: each method of each object has
one, such as ``sysDomainGet``, and the server answers ``forbidden`` without it.

The objects
-----------

Each object of the API is a class, with a class method for each method Stalwart
has for it. The :doc:`API reference <api/index>` lists them as Stalwart's WebUI
arranges them. Stalwart |line| has ``get``, ``set`` and ``query`` for every
object but the singletons, and refuses those that mean nothing for one. What
each kind of object is used with:

.. list-table::
   :header-rows: 1

   * - Kind
     - Methods
     - Such as
   * - Most objects
     - ``get``, ``set``, ``query``
     - `.Domain`, `.Account`, `.BlockedIp`
   * - Singletons: a group of settings
     - ``get`` and ``set``, with the id ``"singleton"``
     - `.SystemSettings`, `.SpamSettings`
   * - What the server keeps itself
     - ``get``, ``query``; the server refuses their ``set``
     - `.Log`, `.ClusterNode`
   * - `.Action`: something for the server to do
     - ``set``, to create one
     - a reload, a cache flush

A method returns a method chain, which ``.then`` adds calls to and
``session.execute`` sends, as for any jmapy type. The properties are class
attributes in snake_case, such as ``Domain.catch_all_address``, and every class
and property has Stalwart's description of it as its docstring.

Everything can be imported from ``jmapy.capability.stalwart``. The objects whose
names begin with the same word also share a package, such as
``jmapy.capability.stalwart.account``.

Reading objects
---------------

.. code-block:: python

   from jmapy.capability.stalwart import Domain, SystemSettings

   # Every domain, then some domains and some of their properties
   response = await session.execute(
       Domain.get()
   )
   response = await session.execute(
       Domain.get(
           ids=["b", "c"],
           properties=[Domain.name]
       )
   )

   # A query, on a property or on one of the filters the server adds
   response = await session.execute(
       Domain.query(
           filter=Domain.name == "example.org"
       )
   )
   response = await session.execute(
       Domain.query(
           filter=Domain.filter_text("example")
       )
   )
   ids = response.expect_first().ids

   # A singleton, by its id
   response = await session.execute(
       SystemSettings.get(
           ids=["singleton"]
       )
   )
   (settings,) = response.expect_first().list
   print(settings.default_hostname)

The filters that aren't on a property are class methods named ``filter_…``,
such as ``Domain.filter_text``, which matches whole words. A query gives ids;
chain a ``get`` to it to read the objects in the same request:

.. code-block:: python

   response = await session.execute(
       Domain.query(
           filter=Domain.name == "example.org"
       ).then(
           lambda found: Domain.get(found.ids)
       )
   )
   _, domains = response.expect_all()

Objects with variants
---------------------

Some objects come in variants, which their ``@type`` tells apart: an account is
a user, a group or another kind. Each variant is a class, such as `.UserAccount`
and `.GroupAccount`, and the union of them is an alias, ``AccountVariant``. The
methods are on a holder class, `.Account`, whose ``get`` gives each object as
the class of its variant:

.. code-block:: python

   from jmapy.capability.stalwart import Account, GroupAccount, UserAccount

   response = await session.execute(
       Account.get()
   )
   for account in response.expect_first().list:
       match account:
           case UserAccount():
               print("user", account.name)
           case GroupAccount():
               print("group", account.name)
           case _:
               print("another kind", account.name)

When ``properties`` names some, ``@type`` is asked for too, so a partial object
still comes as its variant's class. The holder has the properties that all the
variants share, such as ``Account.name``, for filters, ``properties`` and
patches.

The properties of objects are often variants too, such as how a domain's DKIM
keys are managed. A union alias, ``DkimManagement``, names the classes such a
property takes, and each sends its ``@type``:

.. code-block:: python

   from jmapy.capability.stalwart import DkimManagementManual, Domain

   domain = Domain(
       name="example.org",
       dkim_management=DkimManagementManual()
   )

Creating, updating and destroying
---------------------------------

``set`` creates, updates and destroys in one call, as JMAP's ``/set`` does.

.. code-block:: python

   from jmapy.capability.stalwart import (
       Account,
       PasswordCredential,
       UserAccount
   )

   # Create: each object under an id of your own, which the answer maps to
   # the id the server gave
   user = UserAccount(
       name="alice",
       domain_id="b",
       credentials={"0": PasswordCredential(secret="a long passphrase")}
   )
   response = await session.execute(
       Account.set(
           create={"new": user}
       )
   )
   result = response.expect_first()
   assert result.created is not None
   alice = result.created["new"].id

   # Update: a patch names the properties it changes
   response = await session.execute(
       Account.set(
           update={
               alice: {UserAccount.description: "Alice"}
           }
       )
   )

   # Destroy
   response = await session.execute(
       Account.set(
           destroy=[alice]
       )
   )

The arguments a class requires are the properties Stalwart requires to create
the object. A property left out gets the server's default, objects included: a
`.Domain` made with only its name gets the server's sub-addressing, DKIM,
certificate and DNS settings.

Stalwart sends a set as a dict of its members to ``True``, and a list as a dict
keyed ``"0"``, ``"1"`` and so on, and so the bindings have them. A patch can
name one member, and leave the others as they are:

.. code-block:: python

   response = await session.execute(
       Account.set(
           update={
               alice: {
                   UserAccount.member_group_ids[group_id]: True,
                   UserAccount.credentials["0"]: PasswordCredential(
                       secret="another passphrase"
                   )
               }
           }
       )
   )

Patching a member to ``None`` takes it out.

A property with an enumeration of values takes a member, such as
``Locale.FR_FR``, or a string. What is read from the server is a string, which
compares equal to the member, so a value the bindings don't know never stops an
object from being read.

When the server refuses
-----------------------

``expect_first`` and ``expect_all`` raise when a whole call fails: without the
permission, say, with ``forbidden``. When the server refuses a ``set`` for one
object, the call succeeds, and ``not_created``, ``not_updated`` or
``not_destroyed`` gives the reason, by id, as a SetError. Its ``type`` is one of
RFC 8620's, such as ``notFound``, or one of Stalwart's:

.. list-table::
   :header-rows: 1

   * - Type
     - When
   * - ``invalidProperties``
     - The server won't take a value, such as a password it finds too weak.
       ``properties`` names which, and ``description`` says why.
   * - ``validationFailed``
     - A property the object requires is missing.
   * - ``invalidPatch``
     - The object has no such property, its ``@type`` is missing or unknown,
       or a value isn't valid, such as a domain's name. ``properties`` names
       which.
   * - ``invalidForeignKey``
     - An id the object refers to, such as its ``domain_id``, names no object.
   * - ``primaryKeyViolation``
     - There is such an object already: a domain of that name, or an account
       with that address.
   * - ``objectIsLinked``
     - The object can't be destroyed while others refer to it, as accounts do
       to their domain.

.. code-block:: python

   result = response.expect_first()
   if result.not_created:
       error = result.not_created["new"]
       print(error.type, error.description, error.properties)

Limits
------

- ``Response.paginate(Account)`` is typed as yielding ``Account``, as jmapy's
  signature makes it, though the objects are of the variants' classes.
- Some properties of the variants of `.Task` are marked as set by the server in
  Stalwart's schema, yet the server wants them when a client creates the task.
  They aren't arguments of the class; set them on the object before sending it,
  such as ``task.account_id = "c"``.
