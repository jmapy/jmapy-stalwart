# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""Sphinx configuration for jmapy-stalwart's documentation."""

import builtins
import re
import types
import typing
from enum import Enum
from importlib.metadata import version as _version

import sphinx.util.inspect
import sphinx.util.typing
from docutils import nodes
from jmapy.models import ID, Date, UTCDate
from jmapy.orm.base import (
    DictReference,
    ListReference,
    NullDictReference,
    NullListReference,
    NullReference,
    ReferenceBase,
)
from sphinx import addnodes
from sphinx.application import Sphinx
from sphinx.ext.autodoc import _generate
from sphinx.ext.autodoc._dynamic import _loader, _type_annotations

from jmapy.capability.stalwart import STALWART_VERSION

project = "jmapy-stalwart"
author = "Nathan Zilora"
release = _version("jmapy-stalwart")
# The line of Stalwart releases these bindings are for, such as 1.3: the site
# has a folder for each, which the version selector moves between.
version = ".".join(STALWART_VERSION.split(".")[:2])

# No sphinx.ext.viewcode, which the other jmapy projects have: the source is
# generated, and a highlighted copy of its 160 modules triples the build.
extensions = [
    "sphinx.ext.autodoc",
]

# `name` in a docstring links to the object when Sphinx knows it, else is code.
default_role = "py:obj"

# Every directive names :members:, as Sphinx 9 lets a default of "members"
# override a directive's own list.
autodoc_default_options = {
    "undoc-members": True,
    "member-order": "bysource",
    "show-inheritance": True,
}
autodoc_typehints = "signature"
autodoc_class_signature = "separated"
autodoc_preserve_defaults = True

# The pages say which Stalwart they are for with these, so that they read the
# same on every branch: |stalwart| is the release, |line| its line.
rst_prolog = f"""
.. |stalwart| replace:: {STALWART_VERSION}
.. |line| replace:: {version}
"""

html_theme = "furo"
html_title = f"jmapy-stalwart {release}"
# Where CI deploys the site: GitHub Pages, each line of Stalwart releases in a
# folder of its own
html_baseurl = f"https://jmapy.github.io/jmapy-stalwart/{version}/"
exclude_patterns = ["_build"]
templates_path = ["_templates"]
html_static_path = ["_static"]
html_css_files = ["versions.css"]
html_js_files = ["versions.js"]
# furo's sidebar, with the version selector under the name
html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/versions.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
        "sidebar/variant-selector.html",
    ]
}
html_context = {"stalwart_version": STALWART_VERSION}


# Annotations as a reader wants them, as in jmapy's own docs. The aliases print
# by name, not as the Annotated[...] they expand to; and a property of a data
# type, which is a descriptor such as Reference[Self, str], prints as the value
# an object has.
_ALIASES = (
    (ID, "jmapy.models.ID"),
    (Date, "jmapy.models.Date"),
    (UTCDate, "jmapy.models.UTCDate"),
)
_stringify = sphinx.util.typing.stringify_annotation


def _stringify_annotation(
    annotation: object,
    /,
    mode: str = "fully-qualified-except-typing",
    *,
    short_literals: bool = False,
) -> str:
    prefix = "~" if mode == "smart" else ""
    for alias, name in _ALIASES:
        if annotation is alias:
            return prefix + name
    origin = typing.get_origin(annotation)
    if isinstance(origin, type) and issubclass(origin, ReferenceBase):
        args = [
            _stringify_annotation(arg, mode, short_literals=short_literals)
            for arg in typing.get_args(annotation)[1:]
        ]
        if issubclass(origin, DictReference):
            text = f"dict[{', '.join(args)}]"
        elif issubclass(origin, ListReference):
            text = f"list[{args[0]}]"
        else:
            text = args[0]
        nullable = issubclass(
            origin, (NullReference, NullListReference, NullDictReference)
        )
        return f"{text} | None" if nullable else text
    if origin in {typing.Union, types.UnionType}:
        # An argument that takes a result reference, str | Reference[Any, str],
        # would print as str | str: each member once.
        members = dict.fromkeys(
            _stringify_annotation(arg, mode, short_literals=short_literals)
            for arg in typing.get_args(annotation)
        )
        return " | ".join(members)
    return _stringify(annotation, mode, short_literals=short_literals)  # pyright: ignore[reportArgumentType]


# Each module that took the function by name, and Sphinx's own recursion.
for _module in (
    sphinx.util.typing,
    sphinx.util.inspect,
    _generate,
    _loader,
    _type_annotations,
):
    _module.stringify_annotation = _stringify_annotation  # pyright: ignore[reportAttributeAccessIssue]


# Sphinx 9 adds the annotations it reads from source to every class in the module
# of each base of a class it documents, for type comments, which jmapy-stalwart
# has none of. That puts pydantic.BaseModel's own, as strings, on BaseModel, and
# pydantic then fails to build the next model, as jmapy builds one per data type.
_loader._ensure_annotations_from_type_comments = lambda _obj: None  # noqa: SLF001  # pyright: ignore[reportPrivateUsage]


def _skip_member(*args: object) -> bool | None:
    """
    Skip pydantic's model_config, and an enum's __new__.

    Neither is something to call or read: model_config configures the model, and
    the enums are their members, such as Locale.EN_US.
    """
    name, obj = args[2], args[3]
    if name == "model_config" or obj is Enum.__new__:
        return True
    return None


# With no class of that name to link to, Sphinx links `list` in an annotation
# to any attribute named list, and Stalwart's objects have properties named for
# most builtins: type, id, format, filter. Builtins stay text.
_BUILTINS = frozenset(
    name for name, value in vars(builtins).items() if isinstance(value, type)
)


def _unlink_builtins(_app: object, doctree: nodes.document) -> None:
    for node in list(doctree.findall(addnodes.pending_xref)):
        if node.get("refdomain") == "py" and node.get("reftarget") in _BUILTINS:
            node.replace_self(node.children)


# The docstrings are Stalwart's descriptions of its objects and properties, which
# are plain text. Read as reStructuredText, "an AI_ tag" is a link to nowhere, and
# a lone * opens emphasis that never closes: such characters are escaped. Backticks
# are left, as the docstrings mark code with them, as jmapy's do.
_MARKUP = re.compile(r"(?<=\w)_(?=\W|$)|[*|]")


def _plain_docstring(*args: object) -> None:
    lines = typing.cast("list[str]", args[5])
    lines[:] = [_MARKUP.sub(lambda found: "\\" + found.group(), line) for line in lines]


def setup(app: Sphinx) -> None:
    _ = app.connect("autodoc-skip-member", _skip_member)
    _ = app.connect("autodoc-process-docstring", _plain_docstring)
    _ = app.connect("doctree-read", _unlink_builtins)
