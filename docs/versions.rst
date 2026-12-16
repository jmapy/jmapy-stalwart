Versions
========

Stalwart's management API is not a standard with a fixed set of objects: it is
Stalwart's own, and nearly every release adds objects and properties, renames
some and removes others. jmapy-stalwart is therefore generated, from the schema
that Stalwart publishes with each release, and there is a jmapy-stalwart for
each release of Stalwart it supports.

Which version to install
------------------------

**The version of jmapy-stalwart is the version of Stalwart it was generated
for.** jmapy-stalwart 1.3.0 is for Stalwart 1.3.0. Install the one for the line
of releases your server runs, which is its first two numbers. These are the
docs for Stalwart |line|:

.. parsed-literal::

   $ pip install "jmapy-stalwart~=\ |line|\ .0"

``~=1.0.0`` means the newest 1.0 there is, and never a 1.1. The version selector
in the sidebar lists every line that has a jmapy-stalwart, with the release of
Stalwart each was generated from: |stalwart| here. A program can check which it
has:

.. code-block:: python

   from jmapy.capability.stalwart import STALWART_VERSION

   print(STALWART_VERSION)  # such as "1.3.0"

Within a line, jmapy-stalwart follows Stalwart's newest release. A fix to
jmapy-stalwart itself, for the same Stalwart release, is a post-release, such
as ``1.3.0.post1``, which ``~=1.3.0`` installs too.

Stalwart 0.15 and earlier have no jmapy-stalwart. They were managed through a
REST API; the JMAP management API that jmapy-stalwart is for came with Stalwart
0.16.

When the versions don't match
-----------------------------

Use the jmapy-stalwart of the line your server runs. With another:

- A call for an object the server doesn't have is refused, with
  ``unknownMethod``, and a create or an update that names a property it doesn't
  have, with ``invalidPatch``.
- An object of a variant the bindings don't know, one a newer Stalwart added,
  fails validation when it is read.
- A value of an enumeration the bindings don't know is read all the same:
  enumerations are read as strings.
- A property the bindings don't know doesn't stop its object from being read.

A newer release in the same line is the least likely to break something, as
Stalwart adds more than it removes within one; but only the release in
``STALWART_VERSION`` is the one the bindings were generated from.

In the repository
-----------------

Each line of Stalwart releases has a branch in the `repository
<https://github.com/jmapy/jmapy-stalwart>`_, named for it, such as ``1.0``, and
``main`` has the newest. A branch's package is generated for the newest release
of its line, and the releases of jmapy-stalwart are tags on those branches.
