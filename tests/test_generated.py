# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
Offline checks of the generated package: no server needed.

They check that every class builds, that variants are told apart by `@type`,
that the methods of every data type build the calls they should, and, when the
generator's copy of Stalwart's schema is at hand, that every default the schema
gives validates against the generated types and is sent back as it was.

They hold for the bindings of any Stalwart release, so they count nothing
exactly: a release adds objects, variants and filters.
"""

import gzip
import importlib
import json
import re
from pathlib import Path
from typing import TYPE_CHECKING, Any, cast

import pytest
from jmapy.orm import (
    DataType,
    GetResponse,
    GettableData,
    QueryableData,
    SetResponse,
    SettableData,
)
from pydantic import TypeAdapter, ValidationError

from jmapy.capability import stalwart
from jmapy.capability.stalwart import (
    STALWART_VERSION,
    Account,
    AccountVariant,
    Action,
    Credential,
    DkimManagementManual,
    Domain,
    GroupAccount,
    Locale,
    Log,
    PasswordCredential,
    SecondaryCredential,
    StalwartCapability,
    SystemSettings,
    Trace,
    UserAccount,
    UserRolesAdmin,
)

if TYPE_CHECKING:
    from collections.abc import Callable

    from jmapy.orm.filtering import FilterCondition

SCHEMA = (
    Path(__file__).parent.parent
    / "build"
    / "schema"
    / f"v{STALWART_VERSION}"
    / "schema.json.gz"
)
BEFORE_1_0 = tuple(int(part) for part in STALWART_VERSION.split(".")[:2]) < (1, 0)
"""
Whether the schema is one of those before Stalwart 1.0, which say less.

They have a permission for every method of every object, though the server
refuses to create a log entry, say. And they give some defaults as the WebUI's
forms take them, a duration as "1m" and a list as an array, which the API sends
as a number and as an object.
"""


def _data_types() -> list[type[DataType]]:
    found = [cast("object", getattr(stalwart, name)) for name in stalwart.__all__]
    return [t for t in found if isinstance(t, type) and issubclass(t, DataType)]


def _name(data_type: type[object]) -> str:
    return cast("str", vars(data_type)["__data_type_name__"])


def _class_name(value: object) -> str:
    """Name a test by its class parameter."""
    return cast("type[object]", value).__name__


def _variants(holder: type[object]) -> object:
    """Return the union of the variants of `holder`, which a module defines with it."""
    module = importlib.import_module(holder.__module__)
    return cast("object", getattr(module, f"{holder.__name__}Variant"))


HOLDERS = {
    t.__name__: t
    for t in StalwartCapability.DATA_TYPES
    if hasattr(importlib.import_module(t.__module__), f"{t.__name__}Variant")
}
"""The data types with variants, by name."""
FILTERS = {
    f"{t.__name__}.{attribute}": cast(
        "Callable[[object], FilterCondition]", getattr(t, attribute)
    )
    for t in StalwartCapability.DATA_TYPES
    for attribute in vars(t)
    if attribute.startswith("filter_")
}
"""The filters on other than a property, by class and method."""


def test_every_class_builds() -> None:
    classes = _data_types()
    assert len(classes) > 400
    for cls in classes:
        model = cls.__pydantic_model__
        _ = model.model_rebuild()
        assert model.__pydantic_complete__, cls.__name__


def test_data_types() -> None:
    names = [
        cast("str", vars(t)["__data_type_name__"])
        for t in StalwartCapability.DATA_TYPES
    ]
    assert len(names) > 100
    assert len(set(names)) == len(names)
    assert all(n.startswith("x:") for n in names)
    assert Account in StalwartCapability.DATA_TYPES
    assert UserAccount not in StalwartCapability.DATA_TYPES


def test_singleton_never_queried() -> None:
    assert issubclass(SystemSettings, GettableData)
    assert issubclass(SystemSettings, SettableData)
    assert not issubclass(SystemSettings, QueryableData)


@pytest.mark.skipif(BEFORE_1_0, reason="its schema has every method for each object")
def test_methods_follow_permissions() -> None:
    # x:Action can only be created, and x:Log only read.
    assert issubclass(Action, SettableData)
    assert not issubclass(Action, GettableData | QueryableData)
    assert issubclass(Log, GettableData)
    assert issubclass(Log, QueryableData)
    assert not issubclass(Log, SettableData)


def test_server_defaults_left_out() -> None:
    # Objects the server gives a default for, and enumerations, aren't required.
    assert Domain(name="example.org").to_dict() == {"name": "example.org"}
    domain = Domain(name="example.org", dkim_management=DkimManagementManual())
    assert domain.to_dict()["dkimManagement"] == {"@type": "Manual"}


@pytest.mark.skipif(
    not hasattr(stalwart, "Brand"), reason="this Stalwart has no branding"
)
def test_schema_errata() -> None:
    # Stalwart sends null for this, though its schema says it is never null.
    domain = TypeAdapter(Domain).validate_python(
        {"name": "example.org", "branding": {"hidePoweredBy": None}}
    )
    branding = cast("object", getattr(domain, "branding"))  # noqa: B009
    assert getattr(branding, "hide_powered_by") is None  # noqa: B009


@pytest.mark.parametrize(
    "holder",
    [h for h in HOLDERS.values() if issubclass(h, GettableData)],
    ids=_class_name,
)
def test_holder_get(holder: type[GettableData]) -> None:
    # A /get of some properties asks for @type too, and reads every variant.
    [call] = holder.get(properties=["id"]).calls
    assert call.method_name == f"{_name(holder)}/get"
    assert call.args["properties"] == ["id", "@type"]
    assert call.resp_cls is GetResponse[_variants(holder)]


@pytest.mark.parametrize(
    "holder",
    [h for h in HOLDERS.values() if issubclass(h, SettableData)],
    ids=_class_name,
)
def test_holder_set(holder: type[SettableData]) -> None:
    [call] = holder.set(destroy=["x"]).calls
    assert call.method_name == f"{_name(holder)}/set"
    assert call.args["destroy"] == ["x"]
    assert call.resp_cls is SetResponse[holder]


def test_every_holder_has_a_method() -> None:
    assert len(HOLDERS) >= 20
    assert all(issubclass(h, GettableData | SettableData) for h in HOLDERS.values())


@pytest.mark.parametrize("method", FILTERS)
def test_filters(method: str) -> None:
    # Each filters on what its docstring names.
    function = FILTERS[method]
    [wire] = cast("list[str]", re.findall(r"`([^`]+)`", function.__doc__ or ""))
    assert function("value").to_dict() == {wire: "value"}


def test_filters_found() -> None:
    assert len(FILTERS) >= 10
    assert "Domain.filter_text" in FILTERS


def test_object_made_here_in_a_union() -> None:
    # Its @type, set when it was made, picks its class as one from the server's.
    credential = TypeAdapter[Credential](Credential).validate_python(
        PasswordCredential(secret="s")
    )
    assert isinstance(credential, PasswordCredential)
    with pytest.raises(ValidationError):
        _ = TypeAdapter[Credential](Credential).validate_python(Domain(name="x"))


def test_variants_by_type() -> None:
    response = TypeAdapter(GetResponse[AccountVariant]).validate_python(
        {
            "accountId": "a",
            "state": "s",
            "notFound": [],
            "list": [
                {"@type": "User", "id": "u", "name": "alice", "domainId": "d"},
                {"@type": "Group", "id": "g", "name": "sales", "domainId": "d"},
            ],
        }
    )
    user, group = response.list
    assert isinstance(user, UserAccount)
    assert isinstance(group, GroupAccount)
    assert user.name == "alice"
    assert group.id == "g"


def test_one_class_for_several_types() -> None:
    adapter = TypeAdapter[Credential](Credential)
    for tag in ("AppPassword", "ApiKey"):
        credential = adapter.validate_python({"@type": tag, "description": "d"})
        assert isinstance(credential, SecondaryCredential)
        assert credential.data_type == tag
    assert isinstance(
        adapter.validate_python({"@type": "Password", "secret": "s"}),
        PasswordCredential,
    )


@pytest.mark.parametrize("value", [{"@type": "Unknown"}, {"secret": "no type"}])
def test_unknown_variant_refused(value: dict[str, Any]) -> None:
    with pytest.raises(ValidationError):
        _ = TypeAdapter[Credential](Credential).validate_python(value)


def test_unknown_enum_value_kept() -> None:
    user = TypeAdapter(UserAccount).validate_python(
        {"@type": "User", "locale": "tlh-QO", "quotas": {"maxNewThings": 3}}
    )
    assert user.locale == "tlh-QO"
    assert user.quotas == {"maxNewThings": 3}
    known = TypeAdapter(UserAccount).validate_python({"locale": "en-US"})
    assert known.locale == Locale.EN_US


def test_recursive_trace_values() -> None:
    trace = TypeAdapter(Trace).validate_python(
        {
            "id": "t",
            "events": {
                "0": {
                    "event": "smtp.mail-from",
                    "keyValues": {
                        "0": {
                            "key": "details",
                            "value": {
                                "@type": "Event",
                                "event": "smtp.rcpt-to",
                                "value": {
                                    "0": {
                                        "key": "to",
                                        "value": {"@type": "String", "value": "x"},
                                    }
                                },
                            },
                        }
                    },
                }
            },
        }
    )
    assert trace.to_dict()["events"]["0"]["keyValues"]["0"]["value"]["@type"] == "Event"


def test_create_sends_type() -> None:
    user = UserAccount(
        name="alice",
        domain_id="d",
        roles=UserRolesAdmin(),
        credentials={"0": PasswordCredential(secret="s")},
        locale=Locale.FR_FR,
    )
    [call] = Account.set(create={"new": user}).calls
    assert call.method_name == "x:Account/set"
    created = cast("dict[str, object]", call.args["create"]["new"])
    assert created["@type"] == "User"
    assert created["roles"] == {"@type": "Admin"}
    assert "permissions" not in created
    assert created["credentials"] == {"0": {"@type": "Password", "secret": "s"}}
    assert created["locale"] == "fr-FR"
    assert call.resp_cls is SetResponse[Account]


def test_get_asks_for_type() -> None:
    [call] = Account.get(properties=[Account.name, "description"]).calls
    assert call.method_name == "x:Account/get"
    assert call.args["properties"] == ["name", "description", "@type"]
    assert call.resp_cls is GetResponse[AccountVariant]
    [whole] = Account.get().calls
    assert "properties" not in whole.args


def test_filters_and_patches() -> None:
    assert Domain.filter_text("example").to_dict() == {"text": "example"}
    assert (Account.name == "alice").to_dict() == {"name": "alice"}
    [call] = Account.set(update={"a": {UserAccount.description: "d"}}).calls
    assert call.args["update"] == {"a": {"description": "d"}}
    [call] = SystemSettings.set(update={"singleton": {"defaultHostname": "h"}}).calls
    assert call.method_name == "x:SystemSettings/set"


@pytest.mark.skipif(not SCHEMA.is_file(), reason="the schema isn't downloaded")
def test_schema_defaults_round_trip() -> None:
    schema = cast("dict[str, Any]", json.loads(gzip.decompress(SCHEMA.read_bytes())))
    checked = 0
    for name, fields in cast("dict[str, dict[str, Any]]", schema["fields"]).items():
        defaults = cast("dict[str, Any]", fields.get("defaults") or {})
        cls = cast(
            "type[DataType] | None", getattr(stalwart, name.removeprefix("x:"), None)
        )
        if not defaults or not name.startswith("x:") or cls is None:
            continue
        try:
            sent = TypeAdapter[DataType](cls).validate_python(defaults).to_dict()
        except ValidationError as error:
            kinds = {problem["type"] for problem in error.errors()}
            if BEFORE_1_0 and kinds <= {"int_parsing", "dict_type"}:
                continue
            raise
        assert _as_given(sent, defaults) == defaults, name
        checked += 1
    assert checked > 150


def _as_given(sent: object, given: object) -> object:
    """
    Return `sent` without the nulls jmapy adds: those of the properties not given.

    jmapy reads a nullable property the input leaves out as None, and sends it.
    """
    if not isinstance(sent, dict) or not isinstance(given, dict):
        return cast("object", sent)
    sent_ = cast("dict[str, object]", sent)
    given_ = cast("dict[str, object]", given)
    added = {k: v for k, v in sent_.items() if k not in given_}
    assert all(v is None for v in added.values()), added
    return {k: _as_given(sent_.get(k), v) for k, v in given_.items()}
