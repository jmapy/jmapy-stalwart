# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
Write the API reference of a Plan: the pages of docs/api/.

Stalwart has too many objects for one page, so each has its own, and they are
arranged as Stalwart's WebUI arranges them, which is how an administrator knows
them: the menus Management, Settings and Account, and the groups in each. An
index page maps the whole of it, and another lists the objects by name. Each
object's page says what it is called in the API, which methods it has, where the
WebUI has it, and links to Stalwart's own reference for it.

The pages are reStructuredText for Sphinx, whose autodoc reads the classes
themselves; nothing of a class is repeated here but its name.
"""

import re
import shutil
from collections.abc import Iterable, Sequence
from pathlib import Path

from build.plan import (
    COMMON,
    ENUMS,
    MENU_SEPARATOR,
    Area,
    ClassDef,
    Module,
    ObjectDoc,
    Plan,
    SchemaError,
)

PACKAGE = "jmapy.capability.stalwart"
STALWART_DOCS = "https://stalw.art/docs"
REFERENCE_URL = f"{STALWART_DOCS}/ref/"
OBJECT_URL = f"{STALWART_DOCS}/ref/object/{{slug}}/"
OBJECTS = "objects"
"""The folder of the objects' pages: one place, whatever menu an object is in."""

# What the reference says of each menu of the WebUI, by its name. One the schema
# adds later is introduced by its name alone.
AREA_INTROS = {
    "Management": (
        "What an administrator works with day to day: the accounts and domains, "
        "the message queue, the reports and logs, and the server's tasks."
    ),
    "Settings": (
        "The server's configuration: its listeners and protocols, storage, "
        "authentication, TLS, the MTA, the spam filter and the rest."
    ),
    "Account": (
        "What a signed-in account manages for itself: its credentials, its "
        "filters, its keys. These act on the account the session is logged in as."
    ),
}
# The titles of the menus' pages, where the menu's name alone would be taken for
# an object's.
AREA_TITLES = {"Account": "Account self-service"}


def slug(title: str) -> str:
    """Return a menu's or a group's file name: calendar-contacts, for one."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def reference_slug(name: str) -> str:
    """Return the name of an object's page on stalw.art: o-auth-client, for one."""
    return re.sub(r"(?<!^)(?=[A-Z])", "-", name).lower()


def escape(text: str) -> str:
    """Make `text` plain in reStructuredText: its markup characters escaped."""
    return re.sub(r"([\\*`|_])", r"\\\1", text)


def heading(text: str, underline: str = "=") -> str:
    return f"{text}\n{underline * len(text)}\n"


def table(header: Sequence[str] | None, rows: Iterable[Sequence[str]]) -> str:
    """Write a list-table; with no `header`, its first column heads the rows."""
    lines = [".. list-table::"]
    lines += ["   :header-rows: 1", ""] if header else ["   :stub-columns: 1", ""]
    for row in [header, *rows] if header else rows:
        lines += [
            ("   * - " if index == 0 else "     - ") + cell
            for index, cell in enumerate(row)
        ]
    return "\n".join(lines) + "\n"


def toctree(entries: Iterable[str]) -> str:
    """Write a toctree that the sidebar shows, and the page itself doesn't."""
    return "\n".join([".. toctree::", "   :hidden:", "", *(f"   {e}" for e in entries)])


def page(*blocks: str) -> str:
    return "\n".join(block.rstrip("\n") + "\n" for block in blocks if block)


def _code(names: Iterable[str]) -> str:
    return ", ".join(f"``{name}``" for name in names)


class Reference:
    """The pages of the API reference of a plan, as paths under docs/api/."""

    def __init__(self, plan: Plan, documented: set[str] | None = None) -> None:
        self.plan: Plan = plan
        self.documented: set[str] | None = documented
        """
        The objects Stalwart's reference has a page for, by `reference_slug`.

        None when that isn't known: every object is then linked.
        """
        self.modules: dict[tuple[str, ...], Module] = {m.path: m for m in plan.modules}

    # Links

    def object_page(self, name: str) -> str:
        """Return the page of the object `name`, from docs/api/."""
        return f"{OBJECTS}/{self.plan.objects[name].module[-1]}"

    def object_link(self, name: str, depth: int = 0) -> str:
        """Link the object `name` from a page `depth` folders below docs/api/."""
        return f":doc:`{name} <{'../' * depth}{self.object_page(name)}>`"

    def stalwart_link(self, doc: ObjectDoc) -> str | None:
        """Link Stalwart's reference for an object, if it has a page for it."""
        page_slug = reference_slug(doc.name)
        if self.documented is not None and page_slug not in self.documented:
            return None
        return f"`{doc.name} <{OBJECT_URL.format(slug=page_slug)}>`__"

    def object_rows(self, names: Iterable[str], depth: int) -> list[list[str]]:
        rows: list[list[str]] = []
        for name in names:
            doc = self.plan.objects[name]
            what = escape(doc.summary)
            if doc.enterprise:
                what += " *Enterprise.*"
            rows.append([self.object_link(name, depth), what, _code(doc.methods)])
        return rows

    def object_table(self, names: Iterable[str], depth: int) -> str:
        rows = self.object_rows(names, depth)
        return table(["Object", "What it is", "Methods"], rows)

    # Pages

    def index(self) -> str:
        version = self.plan.stalwart_version
        blocks = [
            heading("API reference"),
            (
                f"Every object of the management API of Stalwart {version} is a "
                "class here, with the methods Stalwart has for it. The reference "
                f"is generated from the schema Stalwart {version} publishes, and "
                "is arranged as Stalwart's WebUI arranges the same objects: under "
                "**Management**, **Settings** and **Account**, in the groups of "
                "each menu. To find an object by its name, see :doc:`all`."
            ),
            (
                "The methods themselves, such as ``Domain.get`` and "
                "``Account.set``, are jmapy's, and are in `jmapy's API reference "
                "<https://jmapy.github.io/jmapy/api/requests.html>`_. What each "
                "object and property means to the server is in `Stalwart's "
                f"reference <{REFERENCE_URL}>`_, which every object's page here "
                "links to."
            ),
            toctree(
                [
                    "capability",
                    *(slug(area.title) for area in self.plan.areas),
                    *(["other"] if self.plan.other else []),
                    "all",
                    *(
                        shared
                        for shared in (COMMON, ENUMS)
                        if (shared,) in self.modules
                    ),
                ]
            ),
        ]
        for area in self.plan.areas:
            blocks += [heading(self.area_title(area), "-"), self.area_intro(area)]
            folder = slug(area.title)
            rows = [
                [
                    f":doc:`{section.title} <{folder}/{slug(section.title)}>`",
                    ", ".join(self.object_link(name) for name in section.objects),
                ]
                for section in area.sections
            ]
            if area.objects:
                links = ", ".join(self.object_link(name) for name in area.objects)
                rows.append([f":doc:`More <{slug(area.title)}>`", links])
            blocks.append(table(["Group", "Objects"], rows))
        if self.plan.other:
            links = ", ".join(self.object_link(name) for name in self.plan.other)
            blocks += [
                heading("Other objects", "-"),
                f"No menu of the WebUI has these: {links}. See :doc:`other`.",
            ]
        return page(*blocks)

    @staticmethod
    def area_title(area: Area) -> str:
        return AREA_TITLES.get(area.title, area.title)

    @staticmethod
    def area_intro(area: Area) -> str:
        fallback = f"The objects under {area.title} in Stalwart's WebUI."
        return AREA_INTROS.get(area.title, fallback)

    def area(self, area: Area) -> str:
        folder = slug(area.title)
        blocks = [
            heading(self.area_title(area)),
            self.area_intro(area),
            toctree(
                [
                    *(f"{folder}/{slug(section.title)}" for section in area.sections),
                    *(self.object_page(name) for name in area.objects),
                ]
            ),
        ]
        for section in area.sections:
            blocks += [
                heading(section.title, "-"),
                self.object_table(section.objects, 0),
            ]
        if area.objects:
            title = "More" if area.sections else "Objects"
            blocks += [heading(title, "-"), self.object_table(area.objects, 0)]
        return page(*blocks)

    def section(self, area: Area, title: str, objects: list[str]) -> str:
        return page(
            heading(title),
            f"The objects under {area.title}{MENU_SEPARATOR}{title} in Stalwart's "
            "WebUI.",
            self.object_table(objects, 1),
            toctree(f"../{self.object_page(name)}" for name in objects),
        )

    def other(self) -> str:
        return page(
            heading("Other objects"),
            "The objects no menu of Stalwart's WebUI has.",
            self.object_table(self.plan.other, 0),
            toctree(self.object_page(name) for name in self.plan.other),
        )

    def all_objects(self) -> str:
        rows = [
            [
                self.object_link(doc.name),
                f"``{doc.data_type_name}``",
                "; ".join(dict.fromkeys(menu for menu, _ in doc.menus)) or "—",
            ]
            for doc in self.plan.objects.values()
        ]
        count = len(self.plan.objects)
        return page(
            heading("Objects A–Z"),
            f"The {count} objects of Stalwart {self.plan.stalwart_version}, by "
            "name, with what each is called in the API and where the WebUI has it.",
            table(["Object", "In the API", "In the WebUI"], rows),
        )

    def object(self, doc: ObjectDoc) -> str:
        module = self.modules[doc.module]
        methods = _code(f"{doc.name}.{method}" for method in doc.methods)
        rows = [["In the API", f"``{doc.data_type_name}``"], ["Methods", methods]]
        if doc.singleton:
            rows.append(["Kind", "A singleton: one object, whose id is ``singleton``"])
        if doc.enterprise:
            rows.append(["Edition", "Enterprise"])
        if doc.menus:
            rows.append(["In the WebUI", self.menus(doc)])
        if link := self.stalwart_link(doc):
            rows.append(["Stalwart's reference", link])
        rows.append(["Import", f"``from {PACKAGE} import {doc.name}``"])

        # The object first, then its variants, then what its properties are made
        # of, in the module's order. A variant several objects use is in the
        # shared types, where the union of the variants links to.
        classes = {d.name for d in module.definitions if isinstance(d, ClassDef)}
        first = [doc.name, *(v for v in doc.variants if v in classes)]
        directive = [
            f".. automodule:: {PACKAGE}.{module.dotted}",
            "   :members:",
            f"   :exclude-members: {', '.join(first)}",
            "",
        ]
        for name in first:
            directive += [f"   .. autoclass:: {name}", "      :members:", ""]
        return page(heading(doc.name), table(None, rows), "\n".join(directive))

    @staticmethod
    def menus(doc: ObjectDoc) -> str:
        """Write where the WebUI has an object: each menu, and its links there."""
        labels: dict[str, list[str]] = {}
        for menu, label in doc.menus:
            labels.setdefault(menu, []).append(label)
        return "; ".join(
            escape(f"{menu}{MENU_SEPARATOR}{', '.join(found)}")
            for menu, found in labels.items()
        )

    def shared(self, name: str) -> str:
        title, intro = {
            COMMON: (
                "Shared types",
                (
                    "The shapes and unions that more than one object uses. Those "
                    "of a single object are on its page."
                ),
            ),
            ENUMS: (
                "Shared enumerations",
                (
                    "The enumerations that more than one object uses. A property "
                    "of one takes a member or a string, and reads as a string."
                ),
            ),
        }[name]
        return page(
            heading(title),
            intro,
            f".. automodule:: {PACKAGE}.{name}\n   :members:",
        )

    def capability(self) -> str:
        return page(
            heading("The capability"),
            "Pass `.StalwartCapability` to ``start_session`` to use the objects in "
            "a session. Its ``DATA_TYPES`` are the objects of this reference.",
            f".. automodule:: {PACKAGE}\n"
            "   :members: STALWART_VERSION, StalwartCapability, "
            "StalwartAccountSettings, StalwartSessionSettings\n"
            "   :exclude-members: DATA_TYPES",
        )

    def pages(self) -> dict[str, str]:
        """Return every page, by its path under docs/api/ without the extension."""
        pages: dict[str, str] = {}

        def add(path: str, text: str) -> None:
            if path in pages:
                msg = f"Two pages of the API reference are named {path}"
                raise SchemaError(msg)
            pages[path] = text

        add("index", self.index())
        add("capability", self.capability())
        add("all", self.all_objects())
        for area in self.plan.areas:
            folder = slug(area.title)
            add(folder, self.area(area))
            for section in area.sections:
                path = f"{folder}/{slug(section.title)}"
                add(path, self.section(area, section.title, section.objects))
        if self.plan.other:
            add("other", self.other())
        for doc in self.plan.objects.values():
            add(self.object_page(doc.name), self.object(doc))
        for shared in (COMMON, ENUMS):
            if (shared,) in self.modules:
                add(shared, self.shared(shared))
        return pages


def write_reference(
    plan: Plan, target: Path, documented: set[str] | None = None
) -> list[Path]:
    """Write the API reference of `plan` into `target`, replacing what is there."""
    if target.exists():
        shutil.rmtree(target)
    written: list[Path] = []
    for name, text in Reference(plan, documented).pages().items():
        path = target / f"{name}.rst"
        path.parent.mkdir(parents=True, exist_ok=True)
        _ = path.write_text(text)
        written.append(path)
    return written
