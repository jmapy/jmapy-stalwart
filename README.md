# jmapy-stalwart

The management API of the [Stalwart](https://stalw.art) mail and collaboration
server, `urn:stalwart:jmap`, for [jmapy](https://github.com/jmapy/jmapy), the
asyncio JMAP client. Pass `StalwartCapability` to `start_session`, and a
session's requests can manage the server, with a data type for everything
Stalwart is managed through:

 - Accounts, groups, domains, roles, tenants, API keys and the rest of the
   directory, such as `Account`, `Domain` and `MailingList`.
 - The message queue, the reports, the logs and the server's tasks, such as
   `QueuedMessage`, `DmarcExternalReport` and `Log`.
 - Every setting: listeners, storage, TLS, the MTA, the spam filter and more,
   such as `SystemSettings`, `MtaRoute` and `SpamRule`.

Each has the methods the server has for it, `get`, `set` and `query`, and every
class and property carries Stalwart's description of it. The bindings are
generated from the schema Stalwart publishes with each release, so there is a
jmapy-stalwart for each line of Stalwart releases: see [Versions](#versions).

It installs under the `jmapy.capability` namespace, as
`jmapy.capability.stalwart`.

## Quick Example

```py
import asyncio

from jmapy.auth import BasicLogin
from jmapy.session import start_session

from jmapy.capability.stalwart import (
    Account,
    Domain,
    PasswordCredential,
    StalwartCapability,
    UserAccount
)


async def main() -> None:
    login = BasicLogin("admin@example.org", "secret")
    async with start_session(
        login,
        StalwartCapability,
        jmap_session_endpoint="https://mail.example.org/.well-known/jmap"
    ) as session:
        response = await session.execute(
            Domain.query(
                filter=Domain.name == "example.org"
            )
        )
        (domain_id,) = response.expect_first().ids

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
        result = response.expect_first()
        if result.not_created:
            print("Refused:", result.not_created["alice"].type)
        else:
            print("alice@example.org can log in")


asyncio.run(main())
```

The first request finds the domain `example.org`, and the second creates a
user in it, `alice`, with a password. An account is a user, a group or another
variant, each a class of its own, and `Account` has the methods for them all.
jmapy's [documentation](https://jmapy.github.io/jmapy/) explains sessions,
logins and requests.

## Versions

Stalwart's management API is its own, not a standard, and it changes from one
release to the next. The version of jmapy-stalwart is therefore the version of
Stalwart it was generated for, and there is one for each line of Stalwart
releases, in a branch of its own:

| Your server   | Install                                | Branch                                                      | Docs                                                 |
| ------------- | -------------------------------------- | ----------------------------------------------------------- | ---------------------------------------------------- |
| Stalwart 1.3  | `pip install "jmapy-stalwart~=1.3.0"`  | [`main`](https://github.com/jmapy/jmapy-stalwart)           | [1.3](https://jmapy.github.io/jmapy-stalwart/1.3/)   |
| Stalwart 1.0  | `pip install "jmapy-stalwart~=1.0.0"`  | [`1.0`](https://github.com/jmapy/jmapy-stalwart/tree/1.0)   | [1.0](https://jmapy.github.io/jmapy-stalwart/1.0/)   |
| Stalwart 0.16 | `pip install "jmapy-stalwart~=0.16.0"` | [`0.16`](https://github.com/jmapy/jmapy-stalwart/tree/0.16) | [0.16](https://jmapy.github.io/jmapy-stalwart/0.16/) |

`~=1.0.0` installs the newest jmapy-stalwart for Stalwart 1.0, and never one
for 1.1. Each is generated from the newest release of its line, which
`jmapy.capability.stalwart.STALWART_VERSION` names. A fix to jmapy-stalwart
itself, for the same Stalwart, is a post-release such as `1.3.0.post1`.

Stalwart 0.15 and earlier have no jmapy-stalwart: they were managed through a
REST API, and the JMAP management API came with Stalwart 0.16.

## Installation

```sh
pip install "jmapy-stalwart~=1.3.0"
```

with the line of your server in place of `1.3`. This installs jmapy too.
jmapy-stalwart needs Python 3.12 or later. It is pure Python, so the same wheel
installs on every platform.

## Documentation

The documentation is at <https://jmapy.github.io/jmapy-stalwart/>, for each
line of Stalwart releases, chosen in the sidebar: how to use it with jmapy,
examples of what an administrator does often, and the API reference, arranged
as Stalwart's WebUI arranges the same objects.

What an object or a property means to the server is in
[Stalwart's documentation](https://stalw.art/docs/), whose
[reference](https://stalw.art/docs/ref/) has a page for each object. The API
reference here links each object to its page there.

## License

jmapy-stalwart is released under the
[MIT License](https://github.com/jmapy/jmapy-stalwart/blob/main/LICENSE).
Copyright (c) 2026 Nathan Zilora.

jmapy-stalwart is not affiliated with Stalwart Labs. The descriptions of the
objects and their properties, in the docstrings and the API reference, are
Stalwart's, from the schema it publishes.

## Contributing

Bug reports and pull requests are welcome: open an
[issue](https://github.com/jmapy/jmapy-stalwart/issues) or a
[pull request](https://github.com/jmapy/jmapy-stalwart/pulls) on GitHub. A
pull request needs CI to pass, which includes every test at 100% line and
branch coverage, so a change comes with tests for what it adds.

The package, `src/jmapy/capability/stalwart/`, and the API reference,
`docs/api/`, are generated: a fix to them is a fix to the generator in
`build/`, which then writes them again. A pull request is for the branch of the
line it changes, and a change to the generator, the docs or CI is for `main`
first.

### Setting up

The easiest way is the Nix flake, which takes Python from nixpkgs at the
version in `.python-version` and builds every dependency from `uv.lock`. With
direnv, run `direnv allow` once; without it, use `nix develop`. The dev shell
provides Python, uv and nixfmt, runs `uv sync` if there is no `.venv` yet, and
points git at `.githooks`. Its pre-commit hook runs `nix fmt`, the ruff and
basedpyright checks and the tests, and stages the fixes.

```sh
nix flake check   # sandboxed: every test with 100% coverage, ruff, basedpyright, the docs
nix fmt           # ruff's safe fixes and formatting, nixfmt
nix build         # Python with the library installed, in ./result
nix build .#dist  # the wheel and sdist, in ./result
nix flake update  # upgrade the flake inputs; `uv sync --upgrade` for Python packages
```

Nix only sees files tracked by git, so `git add` new files before running these.

Without Nix, uv is enough: `uv sync` installs the dependencies from `uv.lock`.

```sh
uv run pytest --cov     # the tests, in parallel, with the coverage report
uv run ruff check .     # lint, and `uv run ruff format .` to format
uv run basedpyright     # type-check
uv run --group docs sphinx-build -W docs docs/_build   # the docs, which takes minutes
```

The tests never reach a real server. `tests/fakes.py` has an in-memory Stalwart
that keeps domains, accounts, tracers, blocked addresses, the message queue and
the system settings, and answers the management methods as the Stalwart of this
branch was recorded answering them: the defaults it gives what a create leaves
out, the secrets it masks, what it refuses and with which error. The scenario
tests run it on 127.0.0.1 and drive it through a real jmapy session, so the
requests go over HTTP and their answers come back through the generated
classes. `tests/test_examples.py` runs the examples of the docs as they are
written, and `tests/test_generated.py` checks the generated classes themselves:
that each builds, reads its variants by `@type`, and that every method and
filter builds the call it should. `uv run pytest -n0` runs them in one process,
for a debugger.

### Generating the bindings

```sh
uv run python -m build.main --stalwart-version 1.3      # the newest 1.3 release
uv run python -m build.main --stalwart-version v1.3.0   # a given release
uv run python -m build.main                             # Stalwart's latest release
uv run python -m build.main --stalwart-version 1.3 --post 1   # a fix to the generator: 1.3.0.post1
```

The generator, in `build/`:

1. downloads the release's `schema.json.gz` from Stalwart's repository and
   checks it against the `schema.json.sha256` published with it, keeping both
   in `build/schema/`;
2. makes the classes, unions and enumerations of the `x:` objects
   (`build/plan.py`), and writes the package from the templates in
   `build/templates/` (`build/render.py`);
3. writes the API reference, `docs/api/`, a page for each object, arranged as
   the schema says the WebUI's menus are (`build/docs.py`);
4. lints and formats the package with the project's ruff, which must then
   pass, and imports it;
5. sets the project's version to Stalwart's (`--keep-version` leaves it).

It stops on anything in the schema it doesn't know how to bind, rather than
writing code that may be wrong. Errors found in the schema itself are corrected
in `build/plan.py` (`NULLABLE_ERRATA`), before the bindings are made.

After generating for a new release, run the tests. `tests/fakes.py` and the
docs' examples are written by hand for the branch's Stalwart: where the new
release answers differently, or renamed what they use, they need the same
change.

### CI and releases

GitHub Actions runs `.github/workflows/ci.yml` for every pull request and every
push, on every branch. It runs Build (`build.yml`), which makes the sdist and
the wheel, then Test (`test.yml`), which runs ruff, basedpyright and every test
at 100% coverage, builds the docs, and installs the wheel on its own under each
supported Python to run the suite against it. jmapy-stalwart is pure Python, so
the one wheel is for every platform.

Once CI has passed on `main` or on a line's branch, `docs.yml` builds the docs
of every line, each from its branch, and deploys them as one site to GitHub
Pages, with a folder for each line.

To release the bindings of a new Stalwart release, generate them on the branch
of its line, which sets `version` in `pyproject.toml`, and push a tag of the
same version, such as `1.3.1`, on that commit. CI then builds and tests it
again, checks that the tag is the version and is on its line's branch, and
publishes the sdist and the wheel to PyPI through trusted publishing.

When Stalwart starts a new line, `main` moves to it: push the branch `1.3` from
`main` as it is, for the line it leaves, then generate the new line's bindings
on `main`. An older line that has no branch yet gets one the same way: a branch
named for it, such as `1.1`, with its bindings generated there. The docs site
picks a new branch up by its name.
