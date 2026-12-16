# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
Turn Stalwart's schema into the definitions of the bindings, and place them.

Every `x:` object of the schema becomes a data type with the methods its
permissions name. An object with variants (an `@type` that picks one of several shapes)
becomes a holder class for the methods, a class per variant, and a union of them.
Everything an object's properties refer to (the shapes inside it, the unions of
variants, the enumerations) is defined once: in the module of the one object that
uses it, or in `common` (`enums` for enumerations) when several do.

The objects are also arranged for the API reference, by the menus of Stalwart's
WebUI: the schema's `layouts`.
"""

import json
import keyword
import re
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from typing import Any, Literal, cast

from jmapy.orm import DataType, GettableData, QueryableData, SettableData
from pydantic.alias_generators import to_snake

from build.schema import (
    EnumItem,
    Fields,
    Layout,
    MenuItem,
    MultipleSchema,
    ObjectInfo,
    Property,
    Schema,
    TypeSpec,
)

COMMON = "common"
ENUMS = "enums"
HELPERS = "_variants"

# The kinds of property a client must give when it creates an object, unless the
# property has a default or is nullable, as Stalwart v1.3.0 answers a create that
# leaves them out. Booleans, numbers, enumerations, dates and collections have
# implicit defaults. So do objects: the server fills one in, and reports what its
# default lacks, such as the secret of an API key.
REQUIRED_KINDS = frozenset({"string", "objectId", "blobId"})
SCALAR_KINDS = frozenset({"string", "number", "boolean", "enum"})
# The Python type of each kind of value that is always the same.
SIMPLE_TYPES = {
    "string": "str",
    "boolean": "bool",
    "utcDateTime": "UTCDate",
    "objectId": "ID",
    "blobId": "ID",
}
# A string default longer than this is left to the server, not written out.
LONG_DEFAULT = 200
# The class giving each method an object can have, by the suffix of the permission
# that allows it: `sysDomainGet` lets a client call x:Domain/get.
METHOD_MIXINS = {
    "Get": "GettableData",
    "Create": "SettableData",
    "Update": "SettableData",
    "Destroy": "SettableData",
    "Query": "QueryableData",
}
MIXIN_ORDER = ("GettableData", "SettableData", "QueryableData")
PERMISSIONS = "Permission"
# Properties the server sends as null though the schema says they are never null,
# by schema; the schema is corrected before the bindings are made from it. A
# release whose schema lacks one of these objects is left as it is.
NULLABLE_ERRATA = {
    "x:Brand": ("hidePoweredBy",),
    "x:Branding": ("hidePoweredBy",),
    "x:ManagedBrand": ("hidePoweredBy",),
}
# Names a property can't take on a data type: they are its methods.
_TAKEN = frozenset(
    name
    for cls in (DataType, GettableData, SettableData, QueryableData)
    for name in dir(cls)
    if not name.startswith("_")
)
FILTER_TYPES = {"text": "str", "objectId": "ID", "date": "UTCDate", "integer": "int"}
# The method each class gives an object, for the API reference.
METHOD_NAMES = {"GettableData": "get", "SettableData": "set", "QueryableData": "query"}
# Between the menus that lead to an object, as Management › Directory.
MENU_SEPARATOR = " › "


@dataclass
class FieldDef:
    """A property of a class, as the descriptor that declares it."""

    name: str
    attr_name: str | None
    """The name on the wire, when jmapy's camel case of `name` isn't it."""
    container: Literal["value", "dict"]
    nullable: bool
    value_type: str
    key_type: str | None
    init: bool
    default: str | None
    doc: str
    refs: frozenset[str] = frozenset()

    @property
    def required(self) -> bool:
        return self.init and self.default is None


@dataclass
class FilterDef:
    """A filter of a /query that is not on a property: a classmethod."""

    method: str
    wire: str
    value_type: str
    label: str
    refs: frozenset[str] = frozenset()


@dataclass
class ClassDef:
    name: str
    doc: str
    fields: list[FieldDef]
    data_type_name: str | None = None
    mixins: tuple[str, ...] = ()
    variants_alias: str | None = None
    filters: list[FilterDef] = field(default_factory=list[FilterDef])

    @property
    def refs(self) -> frozenset[str]:
        names = {r for f in self.fields for r in f.refs}
        names |= {r for f in self.filters for r in f.refs}
        if self.variants_alias:
            names.add(self.variants_alias)
        return frozenset(names)


@dataclass
class AliasDef:
    """A union of the variants of a type, told apart by their `@type`."""

    name: str
    doc: str
    choices: list[tuple[str, str]]

    @property
    def refs(self) -> frozenset[str]:
        return frozenset(cls for _, cls in self.choices)


@dataclass
class EnumMember:
    name: str
    value: str
    doc: str


@dataclass
class EnumDef:
    name: str
    members: list[EnumMember]

    @property
    def refs(self) -> frozenset[str]:
        return frozenset()


type Definition = ClassDef | AliasDef | EnumDef


@dataclass
class Module:
    """A generated module: its path in the package, and what it defines, in order."""

    path: tuple[str, ...]
    definitions: list[Definition]
    imports: dict[tuple[str, ...], set[str]] = field(
        default_factory=dict[tuple[str, ...], set[str]]
    )

    @property
    def dotted(self) -> str:
        return ".".join(self.path)


@dataclass
class ObjectDoc:
    """A top-level object, as the API reference presents it."""

    name: str
    data_type_name: str
    """Its name in the API, as x:Account."""
    summary: str
    singleton: bool
    enterprise: bool
    methods: tuple[str, ...]
    module: tuple[str, ...]
    variants: list[str]
    """The classes of its variants, when it has them."""
    menus: list[tuple[str, str]] = field(default_factory=list[tuple[str, str]])
    """Where the WebUI has it: the menus that lead there, and the link's label."""


@dataclass
class Section:
    """A group of a menu of the WebUI, as Directory, and the objects under it."""

    title: str
    objects: list[str]


@dataclass
class Area:
    """A menu of the WebUI, as Management: its groups, and the objects beside them."""

    title: str
    sections: list[Section]
    objects: list[str]


@dataclass
class Plan:
    stalwart_version: str
    modules: list[Module]
    data_types: list[str]
    objects: dict[str, ObjectDoc] = field(default_factory=dict[str, ObjectDoc])
    """Every top-level object, by its class name."""
    areas: list[Area] = field(default_factory=list[Area])
    """The objects as the WebUI's menus arrange them, each under the first it is in."""
    other: list[str] = field(default_factory=list[str])
    """The objects no menu has."""

    @property
    def groups(self) -> dict[str, list[Module]]:
        groups: dict[str, list[Module]] = defaultdict(list)
        for module in self.modules:
            if len(module.path) > 1:
                groups[module.path[0]].append(module)
        return dict(groups)


class SchemaError(Exception):
    """The schema has something the generator can't turn into Python."""


def strip(name: str) -> str:
    """Return the class name of a schema name: x:Account is Account."""
    return name.removeprefix("x:")


def module_name(class_name: str) -> str:
    """Return the module of a top-level object: OAuthClient's is oauth_client."""
    return to_snake(class_name.replace("OAuth", "Oauth"))


def _camel(snake: str) -> str:
    """Camel-case `snake` as jmapy names a property on the wire."""
    words = snake.split("_")
    return words[0] + "".join(w.title() for w in words[1:])


def python_name(wire: str, taken: Iterable[str] = ()) -> str:
    """Return the attribute for the property `wire`: snake case, not a keyword."""
    name = re.sub(r"\W+", "_", to_snake(wire)).strip("_")
    if not name or name[0].isdigit():
        name = "_" + name
    if keyword.iskeyword(name) or keyword.issoftkeyword(name) or name in taken:
        name += "_"
    return name


def enum_member_name(value: str) -> str:
    """Return the member name of the enumeration value `value`: en-US is EN_US."""
    words = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value.replace("+", "_plus"))
    name = re.sub(r"\W+", "_", words).strip("_").upper()
    if not name:
        msg = f"The enumeration value {value!r} has no letters or digits to name it by"
        raise SchemaError(msg)
    if name[0].isdigit():
        name = "V" + name
    return name


def sentence(text: str) -> str:
    """Return `text` as a sentence: its whitespace collapsed, ending in a period."""
    text = " ".join(text.split())
    if text and text[-1] not in ".!?":
        text += "."
    return text


def join_docs(*parts: str) -> str:
    """Join paragraphs of a docstring, leaving out empty ones."""
    return "\n\n".join(p for p in (sentence(p) for p in parts) if p)


def _literal(value: object) -> str:
    """Write a JSON scalar as a Python literal."""
    if isinstance(value, bool):
        return "True" if value else "False"
    if value is None:
        return "None"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    msg = f"{value!r} is not a scalar"
    raise TypeError(msg)


def _notes(prop: Property) -> list[str]:
    """Return what the docstring of `prop` adds to its description."""
    spec = prop.type
    said = prop.description.lower()
    notes: list[str] = []
    if spec.format == "duration" and spec.unit is None and "millisecond" not in said:
        notes.append("In milliseconds.")
    elif spec.format == "size" and "byte" not in said:
        notes.append("In bytes.")
    if prop.update == "immutable":
        notes.append("It can't be changed once the object is created.")
    if prop.enterprise:
        notes.append("Enterprise feature.")
    return notes


class Planner:
    def __init__(self, schema: Schema, stalwart_version: str) -> None:
        self.schema: Schema = schema
        self.version: str = stalwart_version
        self.top: list[str] = [
            name
            for name, obj in schema.objects.items()
            if obj.type in {"object", "singleton"}
            and not obj.user_data
            and name.startswith("x:")
        ]
        self.defs: dict[str, Definition] = {}
        # The top-level object each definition was made for.
        self.made_for: dict[str, str] = {}
        self.main: dict[str, str] = {}
        self.variant_tags: dict[str, list[tuple[str, str, str | None]]] = {}
        # The schemas of the variants of top-level objects: their objects have ids.
        self.top_variants: set[str] = {
            v.schema_name
            for name in self.top
            if isinstance(union := schema.schemas.get(name), MultipleSchema)
            for v in union.variants
            if v.schema_name
        }
        self._pending: list[str] = []

    # Names

    def object_type(self, schema_name: str) -> str:
        """Return the Python type of an object property of `schema_name`."""
        if schema_name not in self.schema.schemas:
            msg = f"A property refers to {schema_name}, which has no schema"
            raise SchemaError(msg)
        is_union = isinstance(self.schema.schemas[schema_name], MultipleSchema)
        if schema_name in self.top and is_union:
            return strip(schema_name) + "Variant"
        if schema_name not in self.top:
            self._pending.append(schema_name)
        return strip(schema_name)

    # Types

    def scalar(self, spec: TypeSpec) -> tuple[str, frozenset[str]]:
        """Return the Python type of a value of `spec`, and the definitions it names."""
        if spec.type in SIMPLE_TYPES:
            return SIMPLE_TYPES[spec.type], frozenset()
        if spec.type == "number":
            return ("float" if spec.format == "float" else "int"), frozenset()
        if spec.type == "enum":
            name = self.enum(spec.enum_name)
            return f"{name} | str", frozenset({name})
        if spec.type != "object":
            msg = f"A {spec.type} can't be held in a set, a map or a list"
            raise SchemaError(msg)
        if spec.object_name is None:
            msg = "An object type names no object"
            raise SchemaError(msg)
        name = self.object_type(spec.object_name)
        return name, frozenset({name})

    def enum(self, name: str | None) -> str:
        if name is None or name not in self.schema.enums:
            msg = f"An enum type names {name!r}, which the schema doesn't define"
            raise SchemaError(msg)
        if name not in self.defs:
            self.defs[name] = EnumDef(name, self.enum_members(self.schema.enums[name]))
        return name

    @staticmethod
    def enum_members(items: Sequence[EnumItem]) -> list[EnumMember]:
        members = [
            EnumMember(
                enum_member_name(item.name),
                item.name,
                join_docs(item.label or item.name, item.explanation or ""),
            )
            for item in items
        ]
        names = [m.name for m in members]
        if len(set(names)) != len(names):
            msg = f"Enumeration values that name the same member: {names}"
            raise SchemaError(msg)
        return members

    # Properties

    def field_def(
        self,
        wire: str,
        prop: Property,
        defaults: dict[str, Any],
        taken: frozenset[str],
    ) -> FieldDef:
        spec = prop.type
        name = python_name(wire, taken)
        container, key_type, value_type, refs = self.value_of(wire, spec)
        init = prop.update != "serverSet"
        given = defaults.get(wire)
        default: str | None = None
        notes: list[str] = []
        if not init:
            pass
        elif isinstance(given, str) and len(given) > LONG_DEFAULT:
            default = "..."
            notes.append("Its default is a long text built into Stalwart.")
        elif spec.type in SCALAR_KINDS and given is not None:
            default = self.default_literal(spec, value_type, given)
        elif spec.nullable:
            default = "None"
        elif spec.type not in REQUIRED_KINDS:
            # The server gives it a value when the client doesn't.
            default = "..."
        return FieldDef(
            name=name,
            attr_name=None if _camel(name) == wire else wire,
            container=container,
            nullable=spec.nullable,
            value_type=value_type,
            key_type=key_type,
            init=init,
            default=default,
            doc=join_docs(prop.description, " ".join([*notes, *_notes(prop)])),
            refs=refs,
        )

    def value_of(
        self, wire: str, spec: TypeSpec
    ) -> tuple[Literal["value", "dict"], str | None, str, frozenset[str]]:
        """
        Return how the property `wire` holds values of `spec`.

        That is its container, the Python types of its keys (in a dict) and values,
        and the definitions those name.
        """
        if spec.type == "set":
            if spec.item is None:
                msg = f"The set {wire} has no item type"
                raise SchemaError(msg)
            key_type, refs = self.scalar(spec.item)
            return "dict", key_type, "bool", refs
        if spec.type == "map":
            if spec.key is None or spec.value is None:
                msg = f"The map {wire} has no key or value type"
                raise SchemaError(msg)
            key_type, key_refs = self.scalar(spec.key)
            value_type, value_refs = self.scalar(spec.value)
            return "dict", key_type, value_type, key_refs | value_refs
        if spec.type == "objectList":
            if spec.object_name is None:
                msg = f"The list {wire} names no object"
                raise SchemaError(msg)
            value_type = self.object_type(spec.object_name)
            return "dict", "str", value_type, frozenset({value_type})
        value_type, refs = self.scalar(spec)
        return "value", None, value_type, refs

    def default_literal(self, spec: TypeSpec, value_type: str, value: object) -> str:
        if spec.type == "enum" and isinstance(value, str) and spec.enum_name:
            enum = self.defs[spec.enum_name]
            assert isinstance(enum, EnumDef)
            for member in enum.members:
                if member.value == value:
                    return f"{enum.name}.{member.name}"
            return _literal(value)
        if value_type == "int" and isinstance(value, float) and value.is_integer():
            return repr(int(value))
        if value_type == "float" and isinstance(value, int):
            return repr(float(value))
        return _literal(value)

    def ordered_properties(self, schema_name: str) -> list[str]:
        """Return the properties of `schema_name` in the order its WebUI form has."""
        properties = self.schema.fields[schema_name].properties
        form = self.schema.forms.get(schema_name)
        order: list[str] = []
        if form:
            for section in form.sections:
                for form_field in section.fields:
                    if form_field.name in properties and form_field.name not in order:
                        order.append(form_field.name)
        order += [p for p in properties if p not in order]
        return order

    def fields_of(self, schema_name: str, taken: frozenset[str]) -> list[FieldDef]:
        if schema_name not in self.schema.fields:
            msg = f"{schema_name} has no fields"
            raise SchemaError(msg)
        fields: Fields = self.schema.fields[schema_name]
        return [
            self.field_def(wire, fields.properties[wire], fields.defaults, taken)
            for wire in self.ordered_properties(schema_name)
        ]

    # Definitions

    @staticmethod
    def discriminator(tags: Sequence[str], *, init: bool) -> FieldDef:
        literal = "Literal[{}]".format(", ".join(json.dumps(t) for t in tags))
        return FieldDef(
            name="data_type",
            attr_name="@type",
            container="value",
            nullable=False,
            value_type=literal,
            key_type=None,
            init=init,
            default=None,
            doc="The variant this is, its `@type`.",
        )

    @staticmethod
    def id_field() -> FieldDef:
        return FieldDef(
            name="id",
            attr_name=None,
            container="value",
            nullable=False,
            value_type="ID",
            key_type=None,
            init=False,
            default=None,
            doc="The id the server gave the object.",
        )

    def add(self, definition: Definition, made_for: str) -> None:
        if definition.name in self.defs:
            msg = f"Two definitions are named {definition.name}"
            raise SchemaError(msg)
        self.defs[definition.name] = definition
        self.made_for[definition.name] = made_for

    def collect_variant_tags(self) -> None:
        """Find the `@type` of every variant: a schema may be several variants."""
        reachable: set[str] = set()
        stack = list(self.top)
        while stack:
            name = stack.pop()
            if name in reachable:
                continue
            reachable.add(name)
            schema = self.schema.schemas[name]
            if isinstance(schema, MultipleSchema):
                stack += [v.schema_name for v in schema.variants if v.schema_name]
                continue
            for prop in self.schema.fields[schema.schema_name].properties.values():
                stack += list(_object_names(prop.type))
        for name in sorted(reachable):
            schema = self.schema.schemas[name]
            if not isinstance(schema, MultipleSchema):
                continue
            for variant in schema.variants:
                if variant.schema_name is None:
                    continue
                tags = self.variant_tags.setdefault(variant.schema_name, [])
                if variant.name not in [t for t, _, _ in tags]:
                    tags.append((variant.name, variant.label, variant.explanation))

    def variant_classes(self, union_name: str, made_for: str) -> list[tuple[str, str]]:
        """Define the classes of the variants of `union_name`; return the choices."""
        schema = self.schema.schemas[union_name]
        assert isinstance(schema, MultipleSchema)
        is_top = union_name in self.top
        choices: list[tuple[str, str]] = []
        for variant in schema.variants:
            if variant.schema_name is None:
                cls = strip(union_name) + variant.name
                self.add(
                    ClassDef(
                        cls,
                        join_docs(variant.label, variant.explanation or ""),
                        ([self.id_field()] if is_top else [])
                        + [self.discriminator([variant.name], init=False)],
                    ),
                    made_for,
                )
            else:
                cls = strip(variant.schema_name)
                if cls not in self.defs:
                    self.variant_class(variant.schema_name, made_for)
            choices.append((variant.name, cls))
        return choices

    def variant_class(self, schema_name: str, made_for: str) -> None:
        tags = self.variant_tags[schema_name]
        names = [t for t, _, _ in tags]
        if len(tags) == 1:
            _, label, explanation = tags[0]
            doc = join_docs(label, explanation or "")
        else:
            labels = [label for _, label, _ in tags]
            doc = sentence(", ".join(labels[:-1]) + " or " + labels[-1])
        fields = [
            self.discriminator(names, init=len(names) > 1),
            *self.fields_of(schema_name, _TAKEN | {"data_type"}),
        ]
        if schema_name in self.top_variants and not any(f.name == "id" for f in fields):
            fields.insert(0, self.id_field())
        self.add(ClassDef(strip(schema_name), doc, fields), made_for)

    def nested(self, schema_name: str, made_for: str) -> None:
        name = strip(schema_name)
        if name in self.defs:
            return
        schema = self.schema.schemas[schema_name]
        if isinstance(schema, MultipleSchema):
            choices = self.variant_classes(schema_name, made_for)
            self.add(AliasDef(name, "", choices), made_for)
        else:
            if schema.schema_name in self.variant_tags:
                self.variant_class(schema.schema_name, made_for)
                return
            self.add(ClassDef(name, "", self.fields_of(schema_name, _TAKEN)), made_for)

    def top_level(self, object_name: str) -> None:
        info: ObjectInfo = self.schema.objects[object_name]
        name = strip(object_name)
        enterprise = "Enterprise feature." if info.enterprise else ""
        doc = join_docs(info.description, enterprise)
        mixins = self.mixins_of(object_name, info)
        schema = self.schema.schemas.get(object_name)
        if schema is None:
            msg = f"The object {object_name} has no schema"
            raise SchemaError(msg)
        if isinstance(schema, MultipleSchema):
            alias = name + "Variant"
            choices = self.variant_classes(object_name, object_name)
            self.add(
                AliasDef(alias, f"{name} of any variant, by its `@type`.", choices),
                object_name,
            )
            tags = [t for t, _ in choices]
            fields = [
                self.id_field(),
                self.discriminator(tags, init=False),
                *self.shared_fields(schema),
            ]
            holder = ClassDef(
                name,
                doc,
                fields,
                data_type_name=object_name,
                mixins=mixins,
                variants_alias=alias,
            )
            props = {
                wire
                for v in schema.variants
                if v.schema_name
                for wire in self.schema.fields[v.schema_name].properties
            } | {"@type"}
            self.main[alias] = object_name
        else:
            fields = self.fields_of(object_name, _TAKEN)
            if not any(f.name == "id" for f in fields):
                fields = [self.id_field(), *fields]
            holder = ClassDef(
                name, doc, fields, data_type_name=object_name, mixins=mixins
            )
            props = set(self.schema.fields[object_name].properties)
        if "QueryableData" in mixins:
            holder.filters = self.filters_of(object_name, props)
        self.add(holder, object_name)
        self.main[name] = object_name

    def mixins_of(self, object_name: str, info: ObjectInfo) -> tuple[str, ...]:
        """Return the classes giving `object_name` its methods, by its permissions."""
        if info.permission_prefix is None or PERMISSIONS not in self.schema.enums:
            msg = f"No permissions tell what methods {object_name} has"
            raise SchemaError(msg)
        permissions = {item.name for item in self.schema.enums[PERMISSIONS]}
        given = {
            mixin
            for suffix, mixin in METHOD_MIXINS.items()
            if info.permission_prefix + suffix in permissions
        }
        if not given:
            prefix = info.permission_prefix
            msg = f"{object_name} has no methods: no permission starts {prefix}"
            raise SchemaError(msg)
        return tuple(m for m in MIXIN_ORDER if m in given)

    def shared_fields(self, schema: MultipleSchema) -> list[FieldDef]:
        """Return the properties every variant has, alike: they can be filtered on."""
        if any(v.schema_name is None for v in schema.variants):
            return []
        per_variant = [
            self.schema.fields[v.schema_name].properties
            for v in schema.variants
            if v.schema_name
        ]
        first = per_variant[0]
        shared = [
            wire
            for wire in self.ordered_properties(schema.variants[0].schema_name or "")
            if all(
                wire in props and props[wire].type == first[wire].type
                for props in per_variant
            )
        ]
        taken = _TAKEN | {"id", "data_type"}
        fields: list[FieldDef] = []
        for wire in shared:
            fd = self.field_def(wire, first[wire], {}, taken)
            fd.init = False
            fd.default = None
            fields.append(fd)
        return fields

    def filters_of(self, object_name: str, props: set[str]) -> list[FilterDef]:
        lists = [self.schema.lists.get(object_name)] + [
            self.schema.lists.get(view)
            for view, info in self.schema.objects.items()
            if info.type == "view" and info.object_name == object_name
        ]
        filters: list[FilterDef] = []
        seen: set[str] = set()
        for listing in lists:
            if listing is None:
                continue
            for flt in listing.filters:
                if flt.field in props or flt.field in seen:
                    continue
                seen.add(flt.field)
                if flt.type == "enum":
                    value_type, refs = self.scalar(
                        TypeSpec.model_validate(
                            {"type": "enum", "enumName": flt.enum_name}
                        )
                    )
                else:
                    value_type, refs = FILTER_TYPES[flt.type], frozenset[str]()
                filters.append(
                    FilterDef(
                        method="filter_" + python_name(flt.field).rstrip("_"),
                        wire=flt.field,
                        value_type=value_type,
                        label=flt.label,
                        refs=refs,
                    )
                )
        return filters

    def build(self) -> dict[str, Definition]:
        self.collect_variant_tags()
        for object_name in self.top:
            self.top_level(object_name)
            while self._pending:
                self.nested(self._pending.pop(0), object_name)
        return self.defs


def _object_names(spec: TypeSpec) -> Iterable[str]:
    if spec.type in {"object", "objectList"} and spec.object_name:
        yield spec.object_name
    for inner in (spec.item, spec.key, spec.value):
        if inner is not None:
            yield from _object_names(inner)


# Placement


def _stable_topological(
    names: Sequence[str],
    hard: dict[str, set[str]],
    soft: dict[str, set[str]],
) -> list[str]:
    """
    Order `names` so each comes after those it depends on, else in their order.

    A hard dependency must come first: a class body names it. A soft one should,
    so its schema can be built at once, but pydantic can wait for it: those are
    dropped where they make a cycle.
    """
    remaining = list(names)
    deps = {
        n: (hard.get(n, set()) | soft.get(n, set())) & set(names) - {n} for n in names
    }
    ordered: list[str] = []
    while remaining:
        done = set(ordered)
        ready = next((n for n in remaining if deps[n] <= done), None)
        if ready is None:
            stuck = set(remaining)
            relaxed = False
            for n in remaining:
                kept = (hard.get(n, set()) & stuck) - {n} | (deps[n] & done)
                if kept != deps[n]:
                    deps[n] = kept
                    relaxed = True
            if not relaxed:
                msg = f"Definitions that need each other: {sorted(stuck)}"
                raise SchemaError(msg)
            continue
        ordered.append(ready)
        remaining.remove(ready)
    return ordered


def place(planner: Planner) -> list[Module]:
    defs = planner.defs
    location = _locations(planner)
    by_module: dict[tuple[str, ...], list[str]] = defaultdict(list)
    for name in defs:
        by_module[location[name]].append(name)
    result = [_module(path, names, defs, location) for path, names in by_module.items()]
    _check_import_cycles(result)
    order = {COMMON: 1, ENUMS: 0}
    result.sort(key=lambda m: (order.get(m.path[0], 2), m.path))
    return result


def _users(defs: dict[str, Definition], main: dict[str, str]) -> dict[str, set[str]]:
    """
    Return the top-level objects that use each definition.

    Those are the objects it is reached from without going through another
    top-level object.
    """
    used_by: dict[str, set[str]] = defaultdict(set)
    for name, object_name in main.items():
        stack = [name]
        seen: set[str] = set()
        while stack:
            current = stack.pop()
            if current in seen:
                continue
            seen.add(current)
            used_by[current].add(object_name)
            stack += [
                r for r in defs[current].refs if main.get(r, object_name) == object_name
            ]
    return used_by


def _locations(planner: Planner) -> dict[str, tuple[str, ...]]:
    """Return the module path of each definition."""
    defs, main = planner.defs, planner.main
    prefixes = defaultdict[str, int](int)
    for object_name in planner.top:
        prefixes[module_name(strip(object_name)).split("_", 1)[0]] += 1

    def object_path(object_name: str) -> tuple[str, ...]:
        module = module_name(strip(object_name))
        prefix = module.split("_", 1)[0]
        return (prefix, module) if prefixes[prefix] > 1 else (module,)

    reserved = {COMMON, ENUMS, HELPERS}
    for object_name in planner.top:
        if set(object_path(object_name)) & reserved:
            msg = f"The module of {object_name} has a name the package reserves"
            raise SchemaError(msg)

    used_by = _users(defs, main)
    location: dict[str, tuple[str, ...]] = {}
    for name in defs:
        owners = used_by[name]
        if name in main:
            location[name] = object_path(main[name])
        elif len(owners) == 1:
            location[name] = object_path(next(iter(owners)))
        elif not owners:
            msg = f"No object uses {name}"
            raise SchemaError(msg)
        else:
            location[name] = (ENUMS,) if isinstance(defs[name], EnumDef) else (COMMON,)
    return location


def _module(
    path: tuple[str, ...],
    names: list[str],
    defs: dict[str, Definition],
    location: dict[str, tuple[str, ...]],
) -> Module:
    """Return the module at `path` defining `names`, in an order Python can run."""
    enums = [n for n in names if isinstance(defs[n], EnumDef)]
    aliases = [n for n in names if isinstance(defs[n], AliasDef)]
    classes = [n for n in names if isinstance(defs[n], ClassDef)]
    hard: dict[str, set[str]] = {}
    soft: dict[str, set[str]] = {}
    for n in classes:
        definition = defs[n]
        assert isinstance(definition, ClassDef)
        direct = {r for f in definition.fields for r in f.refs}
        hard[n] = {r for r in direct if isinstance(defs[r], ClassDef)}
        through = {r for r in direct | definition.refs if isinstance(defs[r], AliasDef)}
        members = {m for a in through for m in defs[a].refs}
        if definition.variants_alias:
            # Its methods' annotations build GetResponse[...] of the variants.
            hard[n] |= members
        else:
            soft[n] = members
    ordered = [*sorted(enums), *aliases, *_stable_topological(classes, hard, soft)]
    module = Module(path, [defs[n] for n in ordered])
    for n in ordered:
        for ref in defs[n].refs:
            if location[ref] != path:
                module.imports.setdefault(location[ref], set()).add(ref)
    return module


def _check_import_cycles(modules: list[Module]) -> None:
    graph = {m.path: set(m.imports) for m in modules}
    visiting: set[tuple[str, ...]] = set()
    done: set[tuple[str, ...]] = set()

    def visit(path: tuple[str, ...], trail: list[tuple[str, ...]]) -> None:
        if path in done:
            return
        if path in visiting:
            cycle = " -> ".join(".".join(p) for p in [*trail, path])
            msg = f"Modules that import each other: {cycle}"
            raise SchemaError(msg)
        visiting.add(path)
        for dep in sorted(graph.get(path, ())):
            visit(dep, [*trail, path])
        visiting.discard(path)
        done.add(path)

    for path in sorted(graph):
        visit(path, [])


def corrected(raw: dict[str, Any]) -> dict[str, Any]:
    """Return a copy of the schema `raw` with its known errors corrected."""
    fixed = cast("dict[str, Any]", json.loads(json.dumps(raw)))
    fields = cast("dict[str, dict[str, dict[str, dict[str, Any]]]]", fixed["fields"])
    for schema_name, wires in NULLABLE_ERRATA.items():
        if schema_name not in fields:
            # A release from before the object was added.
            continue
        for wire in wires:
            try:
                spec = fields[schema_name]["properties"][wire]
            except KeyError:
                msg = f"The erratum for {schema_name}.{wire} names no property"
                raise SchemaError(msg) from None
            spec["type"]["nullable"] = True
    return fixed


# The API reference


def object_docs(planner: Planner, modules: Sequence[Module]) -> dict[str, ObjectDoc]:
    """Return what the API reference says of each top-level object, by class name."""
    docs: dict[str, ObjectDoc] = {}
    for module in modules:
        for definition in module.definitions:
            if not isinstance(definition, ClassDef) or not definition.data_type_name:
                continue
            info = planner.schema.objects[definition.data_type_name]
            alias = planner.defs.get(definition.variants_alias or "")
            docs[definition.name] = ObjectDoc(
                name=definition.name,
                data_type_name=definition.data_type_name,
                summary=sentence(info.description),
                singleton=info.type == "singleton",
                enterprise=info.enterprise,
                methods=tuple(METHOD_NAMES[m] for m in definition.mixins),
                module=module.path,
                variants=(
                    list(dict.fromkeys(cls for _, cls in alias.choices))
                    if isinstance(alias, AliasDef)
                    else []
                ),
            )
    return dict(sorted(docs.items()))


def _viewed(planner: Planner, view_name: str | None) -> str | None:
    """Return the class of the top-level object a link of a menu opens, if it is one."""
    if view_name is None:
        return None
    info = planner.schema.objects.get(view_name)
    if info is not None and info.type == "view" and info.object_name:
        view_name = info.object_name
    object_name = view_name.split("/", 1)[0]
    return strip(object_name) if object_name in planner.top else None


def arrange(
    planner: Planner, docs: dict[str, ObjectDoc]
) -> tuple[list[Area], list[str]]:
    """
    Arrange the objects as the WebUI's menus do; return them, and those left over.

    An object several menus lead to is under the first, and `docs` gets every one.
    The groups inside a group of a menu are flattened into it.
    """
    placed: set[str] = set()

    def collect(item: MenuItem, trail: tuple[str, ...]) -> list[str]:
        if item.items:
            return [
                name
                for inner in item.items
                for name in collect(inner, (*trail, item.name))
            ]
        name = _viewed(planner, item.view_name)
        if name is None:
            return []
        docs[name].menus.append((MENU_SEPARATOR.join(trail), item.name))
        if name in placed:
            return []
        placed.add(name)
        return [name]

    def area_of(layout: Layout) -> Area:
        area = Area(layout.name, [], [])
        for entry in layout.items:
            if entry.container is not None:
                found = collect(entry.container, (layout.name,))
                if found:
                    area.sections.append(Section(entry.container.name, found))
            elif entry.link is not None:
                area.objects += collect(entry.link, (layout.name,))
        return area

    areas = [area_of(layout) for layout in planner.schema.layouts]
    return (
        [area for area in areas if area.sections or area.objects],
        [name for name in docs if name not in placed],
    )


def build_plan(raw: dict[str, Any], stalwart_version: str) -> Plan:
    schema = Schema.model_validate(corrected(raw))
    planner = Planner(schema, stalwart_version)
    _ = planner.build()
    modules = place(planner)
    data_types = sorted(strip(o) for o in planner.top)
    docs = object_docs(planner, modules)
    areas, other = arrange(planner, docs)
    return Plan(stalwart_version, modules, data_types, docs, areas, other)
