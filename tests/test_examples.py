# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
The code of the docs, run as it is written.

docs/examples.rst is a sequence: each example uses what those before it made.
Its code blocks are run in that order, in one namespace, in a session on the
fake server, so an example the bindings no longer fit fails here. The other
blocks of the docs and of the README are fragments, and are only compiled; the
objects the docs link to must be ones this Stalwart has.
"""

import ast
import inspect
import re
from pathlib import Path
from textwrap import dedent
from types import CodeType
from typing import cast

import pytest
from jmapy.session import JMAPSession

from jmapy.capability import stalwart
from tests.fakes import FakeStalwart

ROOT = Path(__file__).parent.parent
HEADING = re.compile(r"^(.+)\n[=-]{3,}\n", re.MULTILINE)
RST_BLOCK = re.compile(
    r"^\.\. code-block:: python\n\n((?:(?: {3}.*)?\n)+)", re.MULTILINE
)
# A link to an object's page in the API reference, as `.Domain`
REFERENCE = re.compile(r"(?<!`)`\.(\w+)`(?!`)")
MARKDOWN_BLOCK = re.compile(r"^```py\n(.*?)^```", re.MULTILINE | re.DOTALL)


def _blocks(text: str, block: re.Pattern[str] = RST_BLOCK) -> list[str]:
    return [dedent(found) for found in cast("list[str]", block.findall(text))]


def _sections(page: Path) -> dict[str, list[str]]:
    """Return the code blocks of `page`, by the heading each is under."""
    parts = HEADING.split(page.read_text())
    return {
        title: _blocks(body)
        for title, body in zip(parts[1::2], parts[2::2], strict=True)
    }


def _compiled(source: str, name: str) -> CodeType:
    code = cast(
        "object", compile(source, name, "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    )
    assert isinstance(code, CodeType)
    return code


PAGES = sorted((ROOT / "docs").glob("*.rst"))
EXAMPLES = _sections(ROOT / "docs" / "examples.rst")
FRAGMENTS = {
    f"{page.name}:{number}": source
    for page, pattern in [
        *((page, RST_BLOCK) for page in PAGES),
        (ROOT / "README.md", MARKDOWN_BLOCK),
    ]
    for number, source in enumerate(_blocks(page.read_text(), pattern), 1)
}


class Examples:
    """Runs the examples, one after the other, as one script in a session."""

    def __init__(self, session: JMAPSession) -> None:
        self.names: dict[str, object] = {"session": session}
        self.ran: set[str] = set()

    async def run(self, title: str) -> None:
        for source in EXAMPLES[title]:
            code = _compiled(source, f"<{title}>")
            # The value of a block that awaits is a coroutine
            result = cast("object", eval(code, self.names))  # noqa: S307
            if inspect.isawaitable(result):
                await result
        self.ran.add(title)


async def test_examples(
    server: FakeStalwart, session: JMAPSession, capsys: pytest.CaptureFixture[str]
) -> None:
    examples = Examples(session)
    names = examples.names
    accounts = server.objects["x:Account"]

    # The imports
    await examples.run("Examples")

    await examples.run("Add a domain")
    domain_id = cast("str", names["domain_id"])
    assert server.objects["x:Domain"][domain_id]["name"] == "example.net"
    assert "example.net. IN MX" in capsys.readouterr().out

    await examples.run("Create a user")
    alice_id = cast("str", names["alice_id"])
    alice = accounts[alice_id]
    assert alice["@type"] == "User"
    assert alice["aliases"] == {"0": {"name": "a.example", "domainId": domain_id}}
    assert alice["quotas"] == {"maxDiskQuota": 5_000_000_000}

    await examples.run("Find an account and reset its password")
    assert capsys.readouterr().out == "alice@example.net 0\n"
    assert alice["credentials"]["0"]["secret"] == "a new and longer passphrase"

    await examples.run("Put users in a group")
    staff_id = cast("str", names["staff_id"])
    assert accounts[staff_id]["@type"] == "Group"
    assert alice["memberGroupIds"] == {staff_id: True}

    await examples.run("Delete an account")
    assert set(accounts) - {staff_id} == set(_seeded(server))

    await examples.run("Block an address")
    blocked = server.objects["x:BlockedIp"].values()
    assert [block["address"] for block in blocked] == ["198.51.100.0/24"]
    assert all(block["expiresAt"] for block in blocked)

    _ = server.queue("alice@example.net", "bob@example.com")
    await examples.run("See what is in the queue")
    sender, *_, recipient = capsys.readouterr().out.splitlines()
    assert sender.startswith("alice@example.net 2026-")
    assert recipient.split() == ["bob@example.com", "TemporaryFailure", "1"]

    # None is left out, and none was refused
    assert examples.ran == set(EXAMPLES)
    assert "Refused" not in capsys.readouterr().out


def _seeded(server: FakeStalwart) -> list[str]:
    """Return the ids of the accounts the plan made."""
    return [
        account_id
        for account_id, account in server.objects["x:Account"].items()
        if account["name"] in {"superadmin", "sales"}
    ]


def test_examples_found() -> None:
    assert len(EXAMPLES) > 5
    assert all(EXAMPLES.values())
    assert any(name.startswith("README.md") for name in FRAGMENTS)
    assert any(name.startswith("usage.rst") for name in FRAGMENTS)


@pytest.mark.parametrize("name", FRAGMENTS)
def test_code_compiles(name: str) -> None:
    assert _compiled(FRAGMENTS[name], name)


def test_objects_linked_exist() -> None:
    linked = {
        name
        for page in PAGES
        for name in cast("list[str]", REFERENCE.findall(page.read_text()))
    }
    assert "Domain" in linked
    assert [name for name in sorted(linked) if not hasattr(stalwart, name)] == []
