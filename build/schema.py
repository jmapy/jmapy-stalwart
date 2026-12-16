# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
The parts of Stalwart's schema.json that the bindings are generated from.

Stalwart publishes the schema in its repository, at
resources/schema/schema.json.gz. It describes every object of the management API
(`objects`), the shape of each (`schemas`, `fields`), the enumerations they use
(`enums`) and how the WebUI lists and edits them (`lists`, `forms`). The WebUI's
menus (`layouts`) arrange the API reference in docs/api/, as an administrator
knows the objects from there. Its `dashboards` are not read.

The type of a property is read strictly: a kind or attribute this generator does
not know fails the build, rather than generate a wrong type.
"""

from typing import Any, ClassVar, Literal

from pydantic import BaseModel, ConfigDict, Field


class _Loose(BaseModel):
    """A part whose extra keys are UI hints or constraints the bindings ignore."""

    model_config: ClassVar[ConfigDict] = ConfigDict(extra="ignore", frozen=True)


class _Strict(BaseModel):
    """A part whose every key changes the generated code."""

    model_config: ClassVar[ConfigDict] = ConfigDict(extra="forbid", frozen=True)


TypeKind = Literal[
    "string",
    "number",
    "boolean",
    "utcDateTime",
    "objectId",
    "blobId",
    "enum",
    "object",
    "objectList",
    "set",
    "map",
]


class TypeSpec(_Strict):
    """The type of a property, or of the items, keys or values of a collection."""

    type: TypeKind
    format: str | None = None
    nullable: bool = False
    object_name: str | None = Field(None, alias="objectName")
    enum_name: str | None = Field(None, alias="enumName")
    item: "TypeSpec | None" = Field(None, alias="class")
    key: "TypeSpec | None" = Field(None, alias="keyClass")
    value: "TypeSpec | None" = Field(None, alias="valueClass")
    # Constraints and UI units: documented, but no part of the Python type.
    min: float | None = None
    max: float | None = None
    min_length: int | None = Field(None, alias="minLength")
    max_length: int | None = Field(None, alias="maxLength")
    min_items: int | None = Field(None, alias="minItems")
    max_items: int | None = Field(None, alias="maxItems")
    unit: str | None = None


class Property(_Loose):
    description: str = ""
    type: TypeSpec
    update: Literal["mutable", "immutable", "serverSet"]
    enterprise: bool = False


class Fields(_Strict):
    properties: dict[str, Property]
    defaults: dict[str, Any] = Field(default_factory=dict)


class ObjectInfo(_Loose):
    type: Literal["object", "singleton", "view"]
    description: str = ""
    object_name: str | None = Field(None, alias="objectName")
    permission_prefix: str | None = Field(None, alias="permissionPrefix")
    """What the permissions of its methods are named with, as `sysDomain`."""
    enterprise: bool = False
    user_data: bool = Field(default=False, alias="userData")


class Variant(_Strict):
    name: str
    label: str
    schema_name: str | None = Field(None, alias="schemaName")
    explanation: str | None = None


class SingleSchema(_Strict):
    type: Literal["single"]
    schema_name: str = Field(alias="schemaName")


class MultipleSchema(_Strict):
    type: Literal["multiple"]
    variants: list[Variant]


class EnumItem(_Loose):
    name: str
    label: str = ""
    explanation: str | None = None


class ListFilter(_Loose):
    type: Literal["text", "objectId", "date", "enum", "integer"]
    field: str
    label: str
    object_name: str | None = Field(None, alias="objectName")
    enum_name: str | None = Field(None, alias="enumName")


class ListInfo(_Loose):
    filters: list[ListFilter] = Field(default_factory=list)


class FormField(_Loose):
    name: str


class FormSection(_Loose):
    fields: list[FormField] = Field(default_factory=list)


class Form(_Loose):
    sections: list[FormSection] = Field(default_factory=list)


class MenuItem(_Loose):
    """An item of a menu of the WebUI: a link to a view, or a group of items."""

    name: str
    view_name: str | None = Field(None, alias="viewName")
    """What a link opens, as `x:Account/User`; a group has none."""
    items: list["MenuItem"] = Field(default_factory=list)


class MenuEntry(_Loose):
    """An item at the top of a menu, which the schema keys by its kind."""

    link: MenuItem | None = None
    container: MenuItem | None = None


class Layout(_Loose):
    """A menu of the WebUI: Management, Settings or Account."""

    name: str
    items: list[MenuEntry] = Field(default_factory=list)


class Schema(_Loose):
    objects: dict[str, ObjectInfo]
    schemas: dict[str, SingleSchema | MultipleSchema]
    fields: dict[str, Fields]
    enums: dict[str, list[EnumItem]]
    lists: dict[str, ListInfo] = Field(default_factory=dict)
    forms: dict[str, Form] = Field(default_factory=dict)
    layouts: list[Layout] = Field(default_factory=list)
