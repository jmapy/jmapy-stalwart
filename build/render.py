# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""Write the modules of a Plan as Python source."""

import io
import json
import re
import shutil
import textwrap
import tokenize
from collections import defaultdict
from pathlib import Path
from typing import NamedTuple, cast

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from build.plan import (
    HELPERS,
    AliasDef,
    ClassDef,
    Definition,
    EnumDef,
    FieldDef,
    Module,
    Plan,
)

PACKAGE = "jmapy.capability.stalwart"
LINE_LENGTH = 88
STRING_PIECE = 60
INDENT = "    "
STATIC = Path(__file__).parent / "static"

env = Environment(
    loader=FileSystemLoader(Path(__file__).parent / "templates"),
    # The templates write Python source, not HTML: nothing to escape.
    autoescape=False,  # noqa: S701
    keep_trailing_newline=True,
    undefined=StrictUndefined,
)

# Where each name the generated code uses, other than its own, comes from.
EXTERNAL = {
    "typing": {"Annotated", "Any", "ClassVar", "Literal", "Self", "cast", "override"},
    "collections.abc": {"Iterable", "Mapping"},
    "enum": {"StrEnum"},
    "pydantic": {"Tag"},
    "jmapy.models": {"ID", "UTCDate"},
    "jmapy.orm": {
        "DataType",
        "DictReference",
        "GetResponse",
        "GettableData",
        "ListReference",
        "NullDictReference",
        "NullReference",
        "QueryableData",
        "Reference",
        "SetResponse",
        "SettableData",
    },
    "jmapy.orm.base": {"DEFAULT", "DEFAULT_ACCOUNT", "MethodChain", "ReferenceBase"},
    "jmapy.orm.filtering": {"FilterCondition"},
    "jmapy.orm.set": {"Patch"},
    f"{PACKAGE}.{HELPERS}": {"BY_TYPE", "returning", "with_type"},
}
_SOURCE = {name: module for module, names in EXTERNAL.items() for name in names}
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z`\"'(])")


def _escape(text: str) -> str:
    """Make `text` safe inside a triple-quoted string."""
    return text.replace("\\", "\\\\").replace('"""', "'''")


def _wrap(text: str, indent: str) -> list[str]:
    """Wrap each paragraph of `text` to the line length, with a blank between."""
    lines: list[str] = []
    for paragraph in text.split("\n\n"):
        if lines:
            lines.append("")
        lines += textwrap.wrap(
            paragraph,
            width=LINE_LENGTH - len(indent),
            break_long_words=False,
            break_on_hyphens=False,
        )
    return [indent + line if line else "" for line in lines]


def attribute_doc(text: str, indent: str = INDENT) -> str:
    """Write the docstring of a property or an enumeration member."""
    if not text:
        return ""
    text = _escape(text)
    one_line = f'{indent}"""{text}"""'
    if len(one_line) <= LINE_LENGTH and "\n" not in text:
        return one_line
    body = "\n".join(_wrap(text, indent))
    return f'{indent}"""\n{body}\n{indent}"""'


def class_doc(text: str, fallback: str, indent: str = INDENT) -> str:
    """
    Write the docstring of a class, its first line a sentence of its own.

    When the first sentence of `text` doesn't fit on a line, or starts with
    "This", `fallback` is the summary and the whole of `text` follows it.
    """
    if not text:
        return ""
    text = _escape(text)
    one_line = f'{indent}"""{text}"""'
    if len(one_line) <= LINE_LENGTH and "\n" not in text:
        return one_line
    first, _, rest = text.partition("\n\n")
    summary, *more = _SENTENCE_END.split(first, maxsplit=1)
    body = "\n\n".join(p for p in (" ".join(more), rest) if p)
    # A summary alone would be a one-line docstring, which this one can't be.
    too_long = len(indent + summary) > LINE_LENGTH or not body
    if too_long or summary.startswith("This "):
        summary, body = fallback, text
    lines = [indent + summary]
    if body:
        lines += ["", *_wrap(body, indent)]
    return f'{indent}"""\n' + "\n".join(lines) + f'\n{indent}"""'


def declaration(field: FieldDef) -> str:
    """Write the line that declares `field`, its descriptor and type."""
    descriptor = "Reference" if field.container == "value" else "DictReference"
    if field.nullable:
        descriptor = "Null" + descriptor
    if field.container == "value":
        type_args = field.value_type
        ctor_args = [field.value_type]
    else:
        type_args = f"{field.key_type}, {field.value_type}"
        ctor_args = [field.key_type or "str", field.value_type]
    if field.attr_name:
        ctor_args.append(f"attr_name={json.dumps(field.attr_name)}")
    if not field.init:
        ctor_args.append("init=False")
    elif field.default is not None:
        ctor_args.append(f"default={_split_string(field.default)}")
    annotation = f"{descriptor}[Self, {type_args}]"
    return f"{field.name}: {annotation} = {descriptor}({', '.join(ctor_args)})"


def _split_string(literal: str) -> str:
    """
    Write a long string literal as several, in parentheses, broken between words.

    The formatter doesn't split strings; a line of one with spaces is too long.
    """
    if len(literal) <= STRING_PIECE or not literal.startswith('"'):
        return literal
    value = cast("str", json.loads(literal))
    pieces = textwrap.wrap(
        value,
        width=STRING_PIECE,
        drop_whitespace=False,
        replace_whitespace=False,
        expand_tabs=False,
        break_long_words=False,
        break_on_hyphens=False,
    )
    if len(pieces) < 2 or "".join(pieces) != value:
        return literal
    joined = "\n".join(json.dumps(p, ensure_ascii=False) for p in pieces)
    return f"(\n{joined}\n)"


class _Field(NamedTuple):
    declaration: str
    doc: str


class _Member(NamedTuple):
    name: str
    value: str
    doc: str


def _field_order(field: FieldDef) -> int:
    """Sort the properties as a constructor takes them: required, then optional."""
    if field.name == "id":
        return 0
    if field.name == "data_type" and not field.init:
        return 1
    if field.required:
        return 2
    if field.init:
        return 3
    return 4


def render_class(definition: ClassDef) -> str:
    fields = [
        _Field(declaration(f), attribute_doc(f.doc))
        for f in sorted(definition.fields, key=_field_order)
    ]
    methods: list[str] = []
    if definition.variants_alias:
        methods.append(
            env.get_template("holder_methods.py.j2")
            .render(
                name=definition.name,
                alias=definition.variants_alias,
                gettable="GettableData" in definition.mixins,
                settable="SettableData" in definition.mixins,
            )
            .rstrip("\n")
        )
    methods += [
        env.get_template("filter_method.py.j2")
        .render(
            method=f.method,
            value_type=f.value_type,
            label=f.label.lower(),
            wire=f.wire,
        )
        .rstrip("\n")
        for f in definition.filters
    ]
    names = {f.name for f in definition.fields}
    clashes = names & {f.method for f in definition.filters}
    if clashes:
        msg = f"{definition.name} has filters named as its properties: {clashes}"
        raise ValueError(msg)
    fallback = (
        f"The `{definition.data_type_name}` object."
        if definition.data_type_name
        else f"A `{definition.name}`."
    )
    return env.get_template("class.py.j2").render(
        name=definition.name,
        bases=[*definition.mixins, "DataType"],
        mixins=bool(definition.mixins),
        doc=class_doc(definition.doc, fallback),
        data_type_name=definition.data_type_name,
        fields=fields,
        methods=methods,
    )


def render_enum(definition: EnumDef) -> str:
    members = [
        _Member(m.name, json.dumps(m.value, ensure_ascii=False), attribute_doc(m.doc))
        for m in definition.members
    ]
    return env.get_template("enum.py.j2").render(name=definition.name, members=members)


def render_alias(definition: AliasDef) -> str:
    return env.get_template("alias.py.j2").render(
        name=definition.name,
        choices=definition.choices,
        doc=attribute_doc(definition.doc, indent=""),
    )


def render_definition(definition: Definition) -> str:
    match definition:
        case ClassDef():
            return render_class(definition)
        case EnumDef():
            return render_enum(definition)
        case AliasDef():
            return render_alias(definition)


def _names_used(source: str) -> set[str]:
    """Return the names `source` uses as code, leaving out strings and comments."""
    tokens = tokenize.generate_tokens(io.StringIO(source).readline)
    return {t.string for t in tokens if t.type == tokenize.NAME}


def _import_lines(imports: dict[str, set[str]]) -> list[str]:
    return [
        f"from {module} import {', '.join(sorted(names))}"
        for module, names in sorted(imports.items())
        if names
    ]


def render_module(module: Module, version: str) -> str:
    blocks = [render_definition(d) for d in module.definitions]
    used = _names_used("\n\n".join(blocks))
    imports: dict[str, set[str]] = defaultdict(set)
    for name in used:
        if name in _SOURCE:
            imports[_SOURCE[name]].add(name)
    for path, names in module.imports.items():
        imports[f"{PACKAGE}.{'.'.join(path)}"] |= names
    return env.get_template("module.py.j2").render(
        version=version,
        imports=_import_lines(imports),
        blocks=blocks,
    )


def _public_names(module: Module) -> list[str]:
    return [d.name for d in module.definitions]


def render_group_init(modules: list[Module], version: str) -> str:
    imports = {f"{PACKAGE}.{m.dotted}": set(_public_names(m)) for m in modules}
    names = sorted(n for m in modules for n in _public_names(m))
    return env.get_template("group_init.py.j2").render(
        version=version,
        imports=_import_lines(imports),
        names=names,
    )


def render_package_init(plan: Plan) -> str:
    imports = {f"{PACKAGE}.{m.dotted}": set(_public_names(m)) for m in plan.modules}
    own = [
        "STALWART_VERSION",
        "StalwartAccountSettings",
        "StalwartCapability",
        "StalwartSessionSettings",
    ]
    names = sorted([*own, *(n for m in plan.modules for n in _public_names(m))])
    return env.get_template("package_init.py.j2").render(
        version=plan.stalwart_version,
        imports=_import_lines(imports),
        names=names,
        data_types=plan.data_types,
    )


def write_package(plan: Plan, target: Path) -> list[Path]:
    """Write the package for `plan` into `target`, replacing what is there."""
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    written: list[Path] = []

    def write(path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        _ = path.write_text(text)
        written.append(path)

    for module in plan.modules:
        path = target.joinpath(*module.path[:-1], f"{module.path[-1]}.py")
        write(path, render_module(module, plan.stalwart_version))
    for group, modules in sorted(plan.groups.items()):
        init = render_group_init(modules, plan.stalwart_version)
        write(target / group / "__init__.py", init)
    write(target / "__init__.py", render_package_init(plan))
    write(target / f"{HELPERS}.py", (STATIC / f"{HELPERS}.py").read_text())
    write(target / "py.typed", "")
    return written
