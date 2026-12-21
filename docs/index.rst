jmapy-stalwart
==============

The management API of the `Stalwart <https://stalw.art>`_ mail and collaboration
server, ``urn:stalwart:jmap``, for `jmapy <https://jmapy.github.io/jmapy/>`_, the
asyncio JMAP client. Everything Stalwart is managed through is a data type here:
accounts and domains, the message queue, the spam filter, and every setting,
with the methods the server has for each, typed like the rest of jmapy.

.. code-block:: python

   async with start_session(
       login,
       StalwartCapability,
       jmap_session_endpoint="https://mail.example.org/.well-known/jmap"
   ) as session:
       response = await session.execute(
           Account.set(
               create={
                   "alice": UserAccount(
                       name="alice",
                       domain_id=domain_id,
                       credentials={
                           "0": PasswordCredential(secret="a long passphrase")
                       }
                   )
               }
           )
       )

That creates a user, ``alice``, with a password, in one of the server's domains.

These are the docs of jmapy-stalwart for **Stalwart** |stalwart|. Stalwart's API
changes from one release to the next, so there is a jmapy-stalwart for each line
of releases, generated from the schema Stalwart publishes. Choose your server's
in the sidebar; :doc:`versions` explains how they are numbered.

Install
-------

.. parsed-literal::

   $ pip install "jmapy-stalwart~=\ |line|\ .0"

That is the jmapy-stalwart for Stalwart |line|, and it installs jmapy too.
``uv add`` takes the same name. It needs Python 3.12 or later, and installs as
``jmapy.capability.stalwart``.

Stalwart's documentation
------------------------

These docs cover the Python side. What an object or a property means to the
server is in Stalwart's own documentation:

- `Stalwart's documentation <https://stalw.art/docs/>`_, and its overview of
  `how Stalwart is managed <https://stalw.art/docs/management/>`_;
- the `reference <https://stalw.art/docs/ref/>`_ of every management object,
  which each object's page in the :doc:`API reference <api/index>` links to;
- the `permissions <https://stalw.art/docs/ref/permissions/>`_ an account needs
  for each method, and `API keys
  <https://stalw.art/docs/auth/authentication/api-key/>`_, for scripts.

.. toctree::
   :maxdepth: 2

   usage
   examples
   versions

.. toctree::
   :maxdepth: 1
   :caption: Reference

   api/index

.. toctree::
   :caption: Other jmapy packages

   jmapy <https://jmapy.github.io/jmapy/>
   jmapy-mail <https://jmapy.github.io/jmapy-mail/>
   jmapy-submission <https://jmapy.github.io/jmapy-submission/>
   jmapy-vacationresponse <https://jmapy.github.io/jmapy-vacationresponse/>
   jmapy-mdn <https://jmapy.github.io/jmapy-mdn/>
   jmapy-quota <https://jmapy.github.io/jmapy-quota/>
   jmapy-contacts <https://jmapy.github.io/jmapy-contacts/>
   jmapy-sieve <https://jmapy.github.io/jmapy-sieve/>
