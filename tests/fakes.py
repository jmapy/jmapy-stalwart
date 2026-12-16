# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
A fake Stalwart server for the scenario tests.

`FakeStalwart` keeps in memory the management objects the scenarios use: domains,
accounts (users and groups), tracers (to stdout), blocked addresses, the message
queue and the system settings. `serve` runs it on 127.0.0.1, so jmapy's own
session and request code sends it what the bindings build, over HTTP, as it would
to a real server. Each test's server starts as the real one did for these tests,
from tests/plan.json, which `seed` applies.

It answers as Stalwart 1.3 does, as recorded from v1.3.0 (`IMITATES`):

- its session names urn:stalwart:jmap only among the account's capabilities;
- a create gets the server's defaults for what it leaves out, objects included,
  and is refused for a missing name or domain, a key the object doesn't have, a
  name or an address that is taken, or a password that is too short;
- a /get sends only the properties it asks for (ignoring those it doesn't know),
  and `@type` then only when asked; secrets come back masked;
- a singleton is read only by its id, "singleton";
- a domain that accounts, the settings or its automatic DKIM keys refer to can't
  be destroyed;
- a queued message is read, rescheduled and cancelled, and never made by a
  client: `queue` puts one there, as a message to a domain that doesn't resolve
  stands after its first try.

Other objects, variants, filters and arguments it refuses, as it doesn't know them.
"""

import base64
import copy
import ipaddress
import itertools
import re
from collections.abc import AsyncGenerator, Callable
from contextlib import asynccontextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, cast

from aiohttp import web
from aiohttp.test_utils import TestServer

type JSON = dict[str, Any]

IMITATES = "1.3"
"""
The line of Stalwart releases whose answers these are.

The shapes below, their defaults and `ECHOES_DEFAULTS` are what differs from one
line to the next: bindings generated for another line need them recorded again.
"""
ECHOES_DEFAULTS = True
"""Whether a create is answered with what the server set, or with the id alone."""

PLAN = Path(__file__).with_name("plan.json")
"""What the server is seeded with: the plan `stalwart-cli apply` gave the real one."""
LOGIN = ("superadmin", "testpasswordbutnotweak")
"""The administrator the plan creates."""

ACCOUNT = "d333333"
"""The id of the server's one account, as Stalwart names it."""
CORE_URN = "urn:ietf:params:jmap:core"
STALWART_URN = "urn:stalwart:jmap"
SINGLETON = "singleton"
CREATED_AT = "2026-12-14T22:19:51Z"
MASKED = "****"
"""What a secret reads as."""

USERNAME = web.RequestKey("username", str)
"""Who a request is made as, once its login is checked."""

CORE_SETTINGS: JSON = {
    "maxSizeUpload": 50_000_000,
    "maxConcurrentUpload": 4,
    "maxSizeRequest": 10_000_000,
    "maxConcurrentRequests": 4,
    "maxCallsInRequest": 16,
    "maxObjectsInGet": 500,
    "maxObjectsInSet": 500,
    "collationAlgorithms": ["i;ascii-numeric", "i;ascii-casemap", "i;unicode-casemap"],
}


@dataclass(frozen=True)
class Shape:
    """One shape of an object: what a client may give it, and what it gets."""

    properties: frozenset[str]
    """Every property the schema gives it."""
    required: tuple[str, ...]
    """What a create must give."""
    defaults: JSON
    """What the server sets the properties a create leaves out to."""


def _shape(properties: str, required: tuple[str, ...], defaults: JSON) -> Shape:
    return Shape(frozenset(properties.split()), required, defaults)


DOMAIN = _shape(
    "aliases allowRelaying allowScimProvisioning branding catchAllAddress "
    "certificateManagement createdAt description directoryId dkimManagement "
    "dnsManagement dnsZoneFile enable memberTenantId name publicHostname "
    "reportAddressUri subAddressing",
    ("name",),
    {
        "aliases": {},
        "enable": True,
        "createdAt": CREATED_AT,
        "description": None,
        "certificateManagement": {"@type": "Manual"},
        "dkimManagement": {
            "algorithms": {"Dkim1Ed25519Sha256": True, "Dkim1RsaSha256": True},
            "selectorTemplate": "v{version}-{algorithm}-{date-%Y%m%d}",
            "rsaKeySize": "rsa2048",
            "rotateAfter": 7_776_000_000,
            "retireAfter": 604_800_000,
            "deleteAfter": 2_592_000_000,
            "@type": "Automatic",
        },
        "dnsManagement": {"@type": "Manual"},
        "memberTenantId": None,
        "directoryId": None,
        "catchAllAddress": None,
        "subAddressing": {"@type": "Enabled"},
        "allowRelaying": False,
        "reportAddressUri": "mailto:postmaster",
        "publicHostname": None,
        "allowScimProvisioning": False,
        "branding": {
            **dict.fromkeys(
                [
                    "displayName",
                    "logo",
                    "logoDark",
                    "icon",
                    "accentColor",
                    "accentColorDark",
                    "font",
                    "corners",
                    "colorScheme",
                    "footerText",
                    "cookieNotice",
                    "hidePoweredBy",
                ]
            ),
            "links": {},
            "translations": {},
        },
    },
)
ACCOUNT_DEFAULTS: JSON = {
    "createdAt": CREATED_AT,
    "memberTenantId": None,
    "permissions": {"@type": "Inherit"},
    "quotas": {},
    "aliases": {},
    "externalId": None,
    "description": None,
    "locale": "en-US",
    "timeZone": None,
}
ACCOUNT_PROPERTIES = (
    "aliases createdAt description domainId emailAddress externalId locale "
    "memberTenantId name permissions quotas roles timeZone usedDiskQuota"
)
USER = _shape(
    f"{ACCOUNT_PROPERTIES} credentials encryptionAtRest memberGroupIds",
    ("name", "domainId"),
    {
        **ACCOUNT_DEFAULTS,
        "credentials": {},
        "memberGroupIds": {},
        "roles": {"@type": "User"},
        "encryptionAtRest": {"@type": "Disabled"},
    },
)
GROUP = _shape(
    ACCOUNT_PROPERTIES,
    ("name", "domainId"),
    {**ACCOUNT_DEFAULTS, "roles": {"@type": "Default"}},
)
STDOUT = _shape(
    "ansi buffered enable events eventsPolicy level lossy multiline",
    (),
    {
        "buffered": True,
        "ansi": False,
        "multiline": False,
        "enable": True,
        "level": "info",
        "lossy": False,
        "events": {},
        "eventsPolicy": "exclude",
    },
)
BLOCKED_IP = _shape(
    "address createdAt expiresAt reason",
    (),
    {"createdAt": CREATED_AT, "expiresAt": None, "reason": "manual"},
)
QUEUED_MESSAGE = _shape(
    "blobId createdAt envId flags nextNotify nextRetry priority receivedFromIp "
    "receivedViaPort recipients returnPath size",
    (),
    {},
)
SHAPES: dict[str, dict[str | None, Shape]] = {
    "x:Domain": {None: DOMAIN},
    "x:Account": {"User": USER, "Group": GROUP},
    "x:Tracer": {"Stdout": STDOUT},
    "x:BlockedIp": {None: BLOCKED_IP},
    "x:QueuedMessage": {None: QUEUED_MESSAGE},
}
"""The objects the fake keeps, by the shape of each `@type` (None: it has none)."""
SERVER_MADE = {"x:QueuedMessage"}
"""The objects a client can't create."""
FILTERS: dict[str, set[str]] = {
    "x:Domain": {"name", "text"},
    "x:Account": {"name", "text"},
    "x:Tracer": set(),
    "x:BlockedIp": {"address"},
    "x:QueuedMessage": {"to"},
}
"""The filters of a /query the fake knows, of those each object has."""
MIN_PASSWORD = 8
"""The length the server wants of a password, at least."""

SETTINGS: JSON = {
    # Before the plan sets them
    "defaultHostname": "localhost",
    "defaultDomainId": None,
    "defaultCertificateId": None,
    "maxConnections": 8192,
    "maxBufferedMemory": None,
    "proxyTrustedNetworks": {},
    "tenantTrustedDestinations": {},
    "mailExchangers": {"0": {"hostname": None, "priority": 10}},
    "services": {
        service: {"hostname": None, "cleartext": False}
        for service in (
            [
                "caldav",
                "carddav",
                "imap",
                "jmap",
                "managesieve",
                "pop3",
                "smtp",
                "webdav",
            ]
        )
    },
    "providerInfo": {},
    "includeSecrets": False,
}
"""The system settings, the one singleton the fake keeps."""

ARGUMENTS = {
    "get": {"accountId", "ids", "properties"},
    "query": {"accountId", "filter"},
    "set": {"accountId", "create", "update", "destroy"},
}
"""The arguments of each method the fake answers; it refuses the others."""


class MethodError(Exception):
    """A method call's error response (RFC 8620, section 3.6.2)."""

    def __init__(self, kind: str, description: str | None = None) -> None:
        super().__init__(kind)
        self.kind: str = kind
        self.description: str | None = description

    def response(self) -> JSON:
        answer: JSON = {"type": self.kind}
        if self.description is not None:
            answer["description"] = self.description
        return answer


@dataclass
class SetError(Exception):
    """Why one object of a /set wasn't created, updated or destroyed."""

    kind: str
    details: JSON = field(default_factory=dict[str, Any])

    def response(self) -> JSON:
        return {"type": self.kind, **self.details}


class FakeStalwart:
    """An in-memory Stalwart server, with its management objects in one account."""

    def __init__(self) -> None:
        self.objects: dict[str, dict[str, JSON]] = {kind: {} for kind in SHAPES}
        self.settings: JSON = copy.deepcopy(SETTINGS)
        self.api_requests: list[JSON] = []
        """Every API request body, as the server got it."""
        self._ids: itertools.count[int] = itertools.count(1)

    def new_id(self) -> str:
        return f"i{next(self._ids)}"

    def queue(self, sender: str, recipient: str) -> str:
        """Queue a message whose first delivery failed; return its id."""
        message_id = self.new_id()
        host = recipient.partition("@")[2]
        self.objects["x:QueuedMessage"][message_id] = {
            "createdAt": CREATED_AT,
            "nextRetry": "2026-12-14T22:21:51Z",
            "nextNotify": "2026-12-15T22:19:51Z",
            "blobId": f"blob-{message_id}",
            "returnPath": sender,
            "recipients": {
                recipient: {
                    "retryCount": 1,
                    "retryDue": "2026-12-14T22:21:51Z",
                    "notifyCount": 0,
                    "notifyDue": "2026-12-15T22:19:51Z",
                    "expires": {"expiresAt": "2026-12-17T22:19:51Z", "@type": "Ttl"},
                    "queueName": "remote",
                    "status": {
                        "errorType": "dnsError",
                        "errorMessage": f'No IP addresses found for "{host}".',
                        "errorCommand": None,
                        "responseHostname": host,
                        "responseCode": None,
                        "responseEnhanced": None,
                        "responseMessage": None,
                        "@type": "TemporaryFailure",
                    },
                    "flags": {},
                    "orcpt": None,
                }
            },
            "receivedFromIp": "127.0.0.1",
            "receivedViaPort": 0,
            "flags": {"authenticated": True},
            "envId": None,
            "priority": 0,
            "size": 320,
        }
        return message_id

    def calls(self, method: str) -> list[JSON]:
        """Return the arguments of every call of `method` the server got."""
        return [
            args
            for request in self.api_requests
            for name, args, _ in cast(
                "list[tuple[str, JSON, str]]", request["methodCalls"]
            )
            if name == method
        ]

    def seed(self, plan: list[JSON]) -> None:
        """
        Apply `plan`, as `stalwart-cli apply` does.

        Its "create" operations make objects, and its "update" ones change a
        singleton; "#key" stands for the id of the object made as `key`.
        """
        made: dict[str, str] = {}

        def resolve(value: object) -> object:
            if isinstance(value, str) and value.startswith("#"):
                return made[value[1:]]
            if isinstance(value, dict):
                items = cast("JSON", value).items()
                return {k: resolve(v) for k, v in items}  # pyright: ignore[reportAny]
            return value

        for operation in plan:
            kind = f"x:{operation['object']}"
            value = cast("JSON", resolve(cast("object", operation["value"])))
            if operation["@type"] == "create":
                for key, given in cast("dict[str, JSON]", value).items():
                    made[key] = cast("str", self._create(kind, given)["id"])
            else:
                self._update_settings(value)

    # HTTP

    def app(self) -> web.Application:
        app = web.Application(middlewares=[self._auth])
        _ = app.router.add_get("/.well-known/jmap", self._session)
        _ = app.router.add_post("/jmap/", self._api)
        return app

    @web.middleware
    async def _auth(
        self,
        request: web.Request,
        handler: Callable[[web.Request], Any],
    ) -> web.StreamResponse:
        login = _basic_login(request.headers.get("Authorization", ""))
        if login is None or not self._password_of(*login):
            return web.Response(status=401)
        request[USERNAME] = login[0]
        return cast("web.StreamResponse", await handler(request))

    def _password_of(self, name: str, password: str) -> bool:
        """Whether a user `name` has the password `password`, as the server checks."""
        return any(
            user.get("@type") == "User"
            and user["name"] == name
            and any(
                credential["@type"] == "Password" and credential["secret"] == password
                for credential in cast("dict[str, JSON]", user["credentials"]).values()
            )
            for user in self.objects["x:Account"].values()
        )

    async def _session(self, request: web.Request) -> web.Response:
        base = str(request.url.origin())
        return web.json_response(
            {
                # Stalwart names its own capability only in the account's
                "capabilities": {CORE_URN: CORE_SETTINGS},
                "accounts": {
                    ACCOUNT: {
                        "name": request[USERNAME],
                        "isPersonal": True,
                        "isReadOnly": False,
                        "accountCapabilities": {STALWART_URN: {}},
                    },
                },
                "primaryAccounts": {STALWART_URN: ACCOUNT},
                "username": request[USERNAME],
                "apiUrl": f"{base}/jmap/",
                "downloadUrl": (
                    f"{base}/jmap/download/{{accountId}}/{{blobId}}/{{name}}"
                    "?accept={type}"
                ),
                "uploadUrl": f"{base}/jmap/upload/{{accountId}}/",
                "eventSourceUrl": (
                    f"{base}/jmap/eventsource/?types={{types}}"
                    "&closeafter={closeafter}&ping={ping}"
                ),
                "state": "s1",
            },
        )

    async def _api(self, request: web.Request) -> web.Response:
        body = cast("JSON", await request.json())
        self.api_requests.append(body)
        using = set(cast("list[str]", body["using"]))
        if unknown := using - {CORE_URN, STALWART_URN}:
            # The whole request is refused (RFC 8620, section 3.6.1)
            return web.json_response(
                {
                    "type": "urn:ietf:params:jmap:error:unknownCapability",
                    "status": 400,
                    "detail": f"Unknown capabilities: {', '.join(sorted(unknown))}",
                },
                status=400,
                content_type="application/problem+json",
            )
        responses: list[tuple[str, JSON, str]] = []
        for name, args, call_id in cast(
            "list[tuple[str, JSON, str]]", body["methodCalls"]
        ):
            try:
                answer = self._call(name, _resolved(args, responses), using)
                responses.append((name, answer, call_id))
            except MethodError as error:
                responses.append(("error", error.response(), call_id))
        return web.json_response({"methodResponses": responses, "sessionState": "s1"})

    def _call(self, name: str, args: JSON, using: set[str]) -> JSON:
        kind, _, method = name.partition("/")
        # Without the capability in `using`, the server acts as if it had no such
        # methods (RFC 8620, section 1.8)
        if (
            kind not in {*SHAPES, "x:SystemSettings"}
            or method not in ARGUMENTS
            or STALWART_URN not in using
        ):
            raise MethodError(kind="unknownMethod", description=name)
        if unknown := set(args) - ARGUMENTS[method]:
            raise MethodError(
                kind="invalidArguments",
                description=f"Unknown arguments {sorted(unknown)}",
            )
        if args.get("accountId") != ACCOUNT:
            raise MethodError(kind="accountNotFound")
        if kind == "x:SystemSettings":
            answer = self._settings_call(method, args)
        elif method == "get":
            answer = self._get(kind, args)
        elif method == "query":
            answer = self._query(kind, args)
        else:
            answer = self._set(kind, args)
        return {"accountId": ACCOUNT, **answer}

    # Methods

    def _get(self, kind: str, args: JSON) -> JSON:
        found = self.objects[kind]
        ids = cast("list[str] | None", args.get("ids"))
        properties = cast("list[str] | None", args.get("properties"))
        listed: list[JSON] = []
        not_found: list[str] = []
        for object_id in list(found) if ids is None else ids:
            if object_id in found:
                listed.append(self._shown(kind, object_id, properties))
            else:
                not_found.append(object_id)
        return {"list": listed, "notFound": not_found}

    def _shown(self, kind: str, object_id: str, properties: list[str] | None) -> JSON:
        """Return the object `object_id` as a /get sends it."""
        whole = {**self._readable(kind, object_id), "id": object_id}
        if properties is None:
            return whole
        # Those it doesn't know are left out, and `@type` too unless asked for
        return {p: whole[p] for p in [*properties, "id"] if p in whole}

    def _readable(self, kind: str, object_id: str) -> JSON:
        """Return what the server tells of the object: secrets masked, and more."""
        stored = copy.deepcopy(self.objects[kind][object_id])
        if kind == "x:Domain":
            hostname = cast("str", self.settings["defaultHostname"])
            stored["dnsZoneFile"] = (
                f'{stored["name"]}. IN TXT "v=spf1 mx -all"\n'
                f"{stored['name']}. IN MX 10 {hostname}.\n"
            )
        elif kind == "x:Account":
            domain = self.objects["x:Domain"][cast("str", stored["domainId"])]
            stored["emailAddress"] = f"{stored['name']}@{domain['name']}"
            stored["usedDiskQuota"] = 0
            for credential in cast(
                "dict[str, JSON]", stored.get("credentials", {})
            ).values():
                credential["secret"] = MASKED
        return stored

    def _query(self, kind: str, args: JSON) -> JSON:
        condition = cast("JSON | None", args.get("filter"))
        if condition is not None and (unknown := set(condition) - FILTERS[kind]):
            raise MethodError(
                kind="unsupportedFilter", description=", ".join(sorted(unknown))
            )
        ids = [
            object_id
            for object_id, stored in self.objects[kind].items()
            if condition is None or _matches(stored, condition)
        ]
        return {
            "queryState": "n",
            "canCalculateChanges": True,
            "position": 0,
            "ids": ids,
        }

    def _set(self, kind: str, args: JSON) -> JSON:
        if args.get("create") and kind in SERVER_MADE:
            raise MethodError(
                kind="forbidden",
                description="You are not authorized to create objects of this type",
            )
        created: JSON = {}
        not_created: JSON = {}
        updated: JSON = {}
        not_updated: JSON = {}
        destroyed: list[str] = []
        not_destroyed: JSON = {}
        for cid, given in cast("dict[str, JSON]", args.get("create") or {}).items():
            try:
                created[cid] = self._create(kind, given)
            except SetError as error:
                not_created[cid] = error.response()
        for object_id, patch in cast(
            "dict[str, JSON]", args.get("update") or {}
        ).items():
            try:
                self._update(kind, object_id, patch)
                updated[object_id] = None
            except SetError as error:
                not_updated[object_id] = error.response()
        for object_id in cast("list[str]", args.get("destroy") or []):
            try:
                self._destroy(kind, object_id)
                destroyed.append(object_id)
            except SetError as error:
                not_destroyed[object_id] = error.response()
        answer: JSON = {
            "created": created,
            "notCreated": not_created,
            "updated": updated,
            "notUpdated": not_updated,
            "destroyed": destroyed,
            "notDestroyed": not_destroyed,
        }
        # Stalwart leaves out what is empty
        return {name: value for name, value in answer.items() if value}  # pyright: ignore[reportAny]

    def _create(self, kind: str, given: JSON) -> JSON:
        """Make an object of `given`; return what the server set, and its id."""
        shapes = SHAPES[kind]
        tag = cast("str | None", given.get("@type"))
        shape = shapes.get(tag)
        if shape is None:
            raise SetError(
                kind="invalidPatch",
                details={
                    "description": "Missing or invalid '@type' property in object",
                    "properties": [""],
                },
            )
        if set(given) - shape.properties - {"@type"}:
            raise SetError(
                kind="invalidPatch",
                details={"description": "Invalid key for object", "properties": [""]},
            )
        if missing := [p for p in shape.required if not given.get(p)]:
            errors = [{"type": "Required", "property": p} for p in missing]
            raise SetError(
                kind="validationFailed", details={"validationErrors": errors}
            )
        self._check(kind, given)
        stored = {**copy.deepcopy(shape.defaults), **copy.deepcopy(given)}
        for credential in cast(
            "dict[str, JSON]", stored.get("credentials", {})
        ).values():
            credential.update(
                {"credentialId": self.new_id(), "expiresAt": None, "allowedIps": {}}
            )
        object_id = self.new_id()
        self.objects[kind][object_id] = stored
        if not ECHOES_DEFAULTS:
            return {"id": object_id}
        # What it was given, the client knows already
        filled = {k: stored[k] for k in stored if k not in given}
        return {**copy.deepcopy(filled), "id": object_id}

    def _check(self, kind: str, given: JSON) -> None:
        """Refuse a create of `given` as the server would, for what it holds."""
        if kind == "x:BlockedIp":
            _check_address(cast("str | None", given.get("address")))
            return
        if kind == "x:Tracer":
            return
        name = cast("str", given["name"])
        if kind == "x:Account":
            domain_id = cast("str", given["domainId"])
            if domain_id not in self.objects["x:Domain"]:
                raise SetError(
                    kind="invalidForeignKey",
                    details={"objectId": {"object": "Domain", "id": domain_id}},
                )
            for credential in cast(
                "dict[str, JSON]", given.get("credentials", {})
            ).values():
                _check_password(credential)
        taken = next(
            (
                object_id
                for object_id, stored in self.objects[kind].items()
                if stored["name"] == name
                and stored.get("domainId") == given.get("domainId")
            ),
            None,
        )
        if taken is not None:
            # An account's key is its address, which the server names "email"
            key = "email" if kind == "x:Account" else "name"
            raise SetError(
                kind="primaryKeyViolation",
                details={
                    "properties": [key],
                    "objectId": {"object": kind.removeprefix("x:"), "id": taken},
                },
            )

    def _update(self, kind: str, object_id: str, patch: JSON) -> None:
        stored = self.objects[kind].get(object_id)
        if stored is None:
            raise SetError(kind="notFound")
        for path, value in patch.items():  # pyright: ignore[reportAny]
            if path.startswith("credentials/"):
                _check_password(cast("JSON", value))
        tag = cast("str | None", stored.get("@type"))
        _patch(stored, patch, SHAPES[kind][tag].properties)

    def _destroy(self, kind: str, object_id: str) -> None:
        if object_id not in self.objects[kind]:
            raise SetError(kind="notFound")
        if linked := self._links(kind, object_id):
            raise SetError(
                kind="objectIsLinked",
                details={
                    "objectId": {"object": kind.removeprefix("x:"), "id": object_id},
                    "linkedObjects": linked,
                },
            )
        del self.objects[kind][object_id]

    def _links(self, kind: str, object_id: str) -> list[JSON]:
        """Return the objects that refer to the object `object_id`."""
        if kind != "x:Domain":
            return []
        links: list[JSON] = [
            {"object": "Account", "id": account_id}
            for account_id, account in self.objects["x:Account"].items()
            if account["domainId"] == object_id
        ]
        if self.settings["defaultDomainId"] == object_id:
            links.append({"object": "SystemSettings", "id": SINGLETON})
        dkim = cast("JSON", self.objects[kind][object_id]["dkimManagement"])
        if dkim["@type"] == "Automatic":
            # Automatic management made a key for each algorithm
            links += [
                {"object": "DkimSignature", "id": f"{object_id}-{algorithm}"}
                for algorithm in cast("JSON", dkim["algorithms"])
            ]
        return links

    def _settings_call(self, method: str, args: JSON) -> JSON:
        if method == "get":
            ids = cast("list[str] | None", args.get("ids"))
            properties = cast("list[str] | None", args.get("properties"))
            whole = {**copy.deepcopy(self.settings), "id": SINGLETON}
            shown = (
                whole
                if properties is None
                else {p: whole[p] for p in [*properties, "id"] if p in whole}
            )
            # Read only by its id: a /get of every object finds none
            ids = ids or []
            return {
                "list": [shown for i in ids if i == SINGLETON],
                "notFound": [i for i in ids if i != SINGLETON],
            }
        if method != "set" or args.get("create") or args.get("destroy"):
            raise MethodError(
                kind="invalidArguments",
                description="A singleton is only read and updated",
            )
        answer: JSON = {}
        for object_id, patch in cast(
            "dict[str, JSON]", args.get("update") or {}
        ).items():
            if object_id != SINGLETON:
                answer.setdefault("notUpdated", {})[object_id] = {"type": "notFound"}
                continue
            try:
                self._update_settings(patch)
                answer.setdefault("updated", {})[object_id] = None
            except SetError as error:
                answer.setdefault("notUpdated", {})[object_id] = error.response()
        return answer

    def _update_settings(self, patch: JSON) -> None:
        _patch(self.settings, patch, frozenset(SETTINGS))


@asynccontextmanager
async def serve(server: FakeStalwart) -> AsyncGenerator[str]:
    """Run `server` on 127.0.0.1 and give the URL of its session resource."""
    async with TestServer(server.app(), host="127.0.0.1") as http:
        yield str(http.make_url("/.well-known/jmap"))


def _basic_login(header: str) -> tuple[str, str] | None:
    """Return the name and password of a basic Authorization header, if it is one."""
    scheme, _, encoded = header.partition(" ")
    if scheme != "Basic":
        return None
    try:
        name, _, password = (
            base64.b64decode(encoded, validate=True).decode().partition(":")
        )
    except ValueError:
        return None
    return name, password


def _resolved(args: JSON, responses: list[tuple[str, JSON, str]]) -> JSON:
    """Return `args` with each result reference replaced (RFC 8620, section 3.7)."""
    resolved: JSON = {}
    for name, value in args.items():  # pyright: ignore[reportAny]
        if not name.startswith("#"):
            resolved[name] = value
            continue
        reference = cast("JSON", value)
        found: object = next(
            (
                answer
                for method, answer, call_id in responses
                if call_id == reference["resultOf"] and method == reference["name"]
            ),
            None,
        )
        for part in cast("str", reference["path"]).split("/")[1:]:
            if not isinstance(found, dict) or part not in found:
                raise MethodError(kind="invalidResultReference")
            found = cast("dict[str, object]", found)[part]
        resolved[name[1:]] = found
    return resolved


def _check_address(address: str | None) -> None:
    """Refuse what isn't an IP address or a network."""
    if address is None:
        error = {"type": "Invalid", "property": "address", "value": "0.0.0.0"}  # noqa: S104
        raise SetError(kind="validationFailed", details={"validationErrors": [error]})
    try:
        _ = ipaddress.ip_network(address, strict=False)
    except ValueError:
        raise SetError(
            kind="invalidPatch",
            details={
                "description": "Failed to parse IpAddrOrMask from string",
                "properties": ["address"],
            },
        ) from None


def _check_password(credential: JSON) -> None:
    """Refuse a password the server finds too short."""
    if (
        credential.get("@type") == "Password"
        and len(cast("str", credential["secret"])) < MIN_PASSWORD
    ):
        raise SetError(
            kind="invalidProperties",
            details={
                "description": (
                    f"Password must be at least {MIN_PASSWORD} characters long."
                ),
                "properties": ["secret"],
            },
        )


def _matches(stored: JSON, condition: JSON) -> bool:
    """
    Whether `stored` matches the filter `condition`.

    A filter is on the name, a word of the name, the address blocked or a
    recipient of a queued message.
    """
    if "name" in condition and condition["name"] != stored["name"]:
        return False
    if "address" in condition and condition["address"] != stored["address"]:
        return False
    if "to" in condition and condition["to"] not in stored["recipients"]:
        return False
    if "text" in condition:
        words = re.split(r"[^\w]+", cast("str", stored["name"]).lower())
        return cast("str", condition["text"]).lower() in words
    return True


def _patch(stored: JSON, patch: JSON, properties: frozenset[str]) -> None:
    """Apply `patch`, whose keys are properties or paths into them (RFC 8620, 5.3)."""
    for path, value in patch.items():  # pyright: ignore[reportAny]
        head, *rest = path.split("/")
        if head not in properties:
            raise SetError(
                kind="invalidPatch",
                details={"description": "Invalid key for object", "properties": [path]},
            )
        target = stored
        for part in [head, *rest][:-1]:
            target = cast("JSON", target.setdefault(part, {}))
        if rest and value is None:
            # A null at a path takes the member out
            _ = cast("object", target.pop(rest[-1], None))
        else:
            target[[head, *rest][-1]] = value
