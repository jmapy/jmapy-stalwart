# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from collections.abc import Iterable, Mapping
from enum import StrEnum
from typing import Annotated, Any, ClassVar, Literal, Self, cast, override

from jmapy.models import ID
from jmapy.orm import (
    DataType,
    DictReference,
    GetResponse,
    GettableData,
    ListReference,
    NullReference,
    QueryableData,
    Reference,
    SetResponse,
    SettableData,
)
from jmapy.orm.base import DEFAULT, DEFAULT_ACCOUNT, MethodChain, ReferenceBase
from jmapy.orm.set import Patch
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE, returning, with_type
from jmapy.capability.stalwart.common import SecretKey, SecretText


class VideoChecksumAlgorithm(StrEnum):
    SHA1 = "sha1"
    """SHA-1."""
    SHA256 = "sha256"
    """SHA-256."""
    SHA384 = "sha384"
    """SHA-384."""
    SHA512 = "sha512"
    """SHA-512."""


class VideoGuestPolicy(StrEnum):
    ALWAYS_ACCEPT = "alwaysAccept"
    """Enter directly."""
    ASK_MODERATOR = "askModerator"
    """Wait for a moderator."""
    ALWAYS_DENY = "alwaysDeny"
    """Only moderators."""


class VideoZoomGuestEntry(StrEnum):
    AFTER_HOST = "afterHost"
    """Wait until the host starts the meeting."""
    BEFORE_HOST = "beforeHost"
    """Join before the host."""
    WAITING_ROOM = "waitingRoom"
    """Wait in the waiting room until admitted."""


type VideoProviderVariant = Annotated[
    Annotated[VideoProviderJitsi, Tag("Jitsi")]
    | Annotated[VideoProviderGalene, Tag("Galene")]
    | Annotated[VideoProviderZoom, Tag("Zoom")]
    | Annotated[VideoProviderBigBlueButton, Tag("BigBlueButton")]
    | Annotated[VideoProviderOpenVidu, Tag("OpenVidu")]
    | Annotated[VideoProviderMiroTalk, Tag("MiroTalk")]
    | Annotated[VideoProviderUrlTemplate, Tag("UrlTemplate")],
    BY_TYPE,
]
"""VideoProvider of any variant, by its `@type`."""


type VideoJitsiAuth = Annotated[
    Annotated[VideoJitsiAuthNone, Tag("None")]
    | Annotated[VideoJitsiToken, Tag("Token")],
    BY_TYPE,
]


type VideoGaleneKey = Annotated[
    Annotated[VideoGaleneSharedKey, Tag("Hs256")]
    | Annotated[VideoGalenePrivateKey, Tag("Es256")],
    BY_TYPE,
]


type VideoMiroTalkPresenter = Annotated[
    Annotated[VideoMiroTalkPresenterFirstToJoin, Tag("FirstToJoin")]
    | Annotated[VideoMiroTalkHostUser, Tag("HostUser")],
    BY_TYPE,
]


class VideoProviderZoom(DataType):
    """Zoom."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Zoom"]] = Reference(
        Literal["Zoom"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the service."""
    zoom_account_id: Reference[Self, str] = Reference(str)
    """Account ID of the Server-to-Server OAuth app."""
    client_id: Reference[Self, str] = Reference(str)
    """Client ID of the Server-to-Server OAuth app."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    client_secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Client secret of the Server-to-Server OAuth app."""
    host_user: NullReference[Self, str] = NullReference(str, default=None)
    """
    Zoom user, by email address or user ID, that hosts every meeting. When empty, each
    meeting is hosted by the Zoom user whose email address is the primary address of the
    host account.
    """
    guest_entry: Reference[Self, VideoZoomGuestEntry | str] = Reference(
        VideoZoomGuestEntry | str, default=VideoZoomGuestEntry.AFTER_HOST
    )
    """How guests enter a meeting the host has not started."""
    delete_on_cancel: Reference[Self, bool] = Reference(bool, default=True)
    """
    Delete the Zoom meeting when the booking or poll meeting is cancelled or moved.
    """
    api_url: Reference[Self, str] = Reference(str, default="https://api.zoom.us/v2")
    """Address of the Zoom REST API."""
    token_url: Reference[Self, str] = Reference(
        str, default="https://zoom.us/oauth/token"
    )
    """Address of the Zoom OAuth token endpoint."""
    room_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, default=20)
    """Number of random characters in room names."""


class VideoProviderBigBlueButton(DataType):
    """BigBlueButton."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["BigBlueButton"]] = Reference(
        Literal["BigBlueButton"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the service."""
    api_url: Reference[Self, str] = Reference(str)
    """Address of the BigBlueButton API, ending in /bigbluebutton/api."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    shared_secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Shared secret used to sign API calls."""
    checksum_algorithm: Reference[Self, VideoChecksumAlgorithm | str] = Reference(
        VideoChecksumAlgorithm | str, default=VideoChecksumAlgorithm.SHA256
    )
    """Hash algorithm the server expects for API checksums."""
    guest_policy: Reference[Self, VideoGuestPolicy | str] = Reference(
        VideoGuestPolicy | str, default=VideoGuestPolicy.ALWAYS_ACCEPT
    )
    """Whether guests wait for a moderator to let them in."""
    max_participants: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of participants per meeting."""
    allow_recording: Reference[Self, bool] = Reference(bool, default=...)
    """Let moderators record meetings."""
    end_on_cancel: Reference[Self, bool] = Reference(bool, default=True)
    """End a running meeting when the booking or poll meeting is cancelled."""
    room_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, default=20)
    """Number of random characters in room names."""


class VideoProviderOpenVidu(DataType):
    """OpenVidu Meet."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["OpenVidu"]] = Reference(
        Literal["OpenVidu"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the service."""
    api_url: Reference[Self, str] = Reference(str)
    """
    Public address of the OpenVidu Meet deployment, ending in /meet. The join links are
    returned by OpenVidu Meet, which builds them from its own MEET_BASE_URL setting when
    set, otherwise from this address.
    """
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """API key created in the OpenVidu Meet console."""
    lock_room: Reference[Self, bool] = Reference(bool, default=...)
    """Guests wait until a moderator admits them (OpenVidu Meet 3.10 or later)."""
    max_participants: NullReference[Self, int] = NullReference(int, default=None)
    """Maximum number of participants per meeting."""
    allow_recording: Reference[Self, bool] = Reference(bool, default=...)
    """Let moderators record meetings."""
    delete_on_cancel: Reference[Self, bool] = Reference(bool, default=True)
    """
    Delete the room, ending a running meeting, when the booking or poll meeting is
    cancelled or moved.
    """
    room_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, default=20)
    """Number of random characters in room names."""


class VideoProviderUrlTemplate(DataType):
    """Link template."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["UrlTemplate"]] = Reference(
        Literal["UrlTemplate"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the service."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    template: Reference[Self, str] = Reference(
        str, default="https://meet.example.com/{room}"
    )
    """Link of a room, with {room} replaced by the room name."""
    room_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, default=20)
    """Number of random characters in room names."""


class VideoJitsiAuthNone(DataType):
    """Anyone with the link."""

    data_type: Reference[Self, Literal["None"]] = Reference(
        Literal["None"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class VideoJitsiToken(DataType):
    """Signed JWT."""

    data_type: Reference[Self, Literal["Token"]] = Reference(
        Literal["Token"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    app_id: Reference[Self, str] = Reference(str)
    """Application identifier, sent as the token issuer."""
    app_secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Shared secret that signs the token (HS256, at least 32 bytes)."""
    audience: Reference[Self, str] = Reference(str, default="jitsi")
    """Audience claim expected by the server."""
    subject: Reference[Self, str] = Reference(str, default="*")
    """Subject claim, the Jitsi tenant or * for any."""
    valid_before: Reference[Self, int] = Reference(int, default=3600000)
    """
    How long before the meeting start a token is accepted.

    In milliseconds.
    """
    valid_after: Reference[Self, int] = Reference(int, default=3600000)
    """
    How long after the meeting end a token is accepted.

    In milliseconds.
    """


class VideoProviderJitsi(DataType):
    """Jitsi Meet."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Jitsi"]] = Reference(
        Literal["Jitsi"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the service."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    base_url: Reference[Self, str] = Reference(str, default="https://meet.jit.si")
    """Address of the Jitsi Meet server."""
    auth: Reference[Self, VideoJitsiAuth] = Reference(VideoJitsiAuth, default=...)
    """How participants are authorized."""
    room_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, default=20)
    """Number of random characters in room names."""


class VideoGaleneSharedKey(DataType):
    """Shared secret (HS256)."""

    data_type: Reference[Self, Literal["Hs256"]] = Reference(
        Literal["Hs256"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key_id: NullReference[Self, str] = NullReference(str, default=None)
    """Key ID (kid) of the key in authKeys."""
    secret: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """The k value of the JWK, base64url encoded, 32 bytes once decoded."""


class VideoGalenePrivateKey(DataType):
    """Private key (ES256)."""

    data_type: Reference[Self, Literal["Es256"]] = Reference(
        Literal["Es256"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    key_id: NullReference[Self, str] = NullReference(str, default=None)
    """Key ID (kid) of the key in authKeys."""
    private_key_pem: Reference[Self, SecretText] = Reference(SecretText, default=...)
    """
    P-256 private key in PKCS#8 PEM format (BEGIN PRIVATE KEY); convert SEC1 keys (BEGIN
    EC PRIVATE KEY) with openssl pkcs8 -topk8 -nocrypt.
    """


class VideoProviderGalene(DataType):
    """Galène."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["Galene"]] = Reference(
        Literal["Galene"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the service."""
    base_url: Reference[Self, str] = Reference(str)
    """Address of the Galène server."""
    group: Reference[Self, str] = Reference(str)
    """Group with automatic subgroups enabled under which rooms are created."""
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    key: Reference[Self, VideoGaleneKey] = Reference(VideoGaleneKey, default=...)
    """Key listed in the group's authKeys that signs the tokens."""
    valid_before: Reference[Self, int] = Reference(int, default=3600000)
    """
    How long before the meeting start a token is accepted.

    In milliseconds.
    """
    valid_after: Reference[Self, int] = Reference(int, default=3600000)
    """
    How long after the meeting end a token is accepted.

    In milliseconds.
    """
    allow_recording: Reference[Self, bool] = Reference(bool, default=...)
    """Let hosts record meetings."""
    room_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, default=20)
    """Number of random characters in room names."""


class VideoMiroTalkPresenterFirstToJoin(DataType):
    """First participant to join."""

    data_type: Reference[Self, Literal["FirstToJoin"]] = Reference(
        Literal["FirstToJoin"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class VideoMiroTalkHostUser(DataType):
    """Host user token."""

    data_type: Reference[Self, Literal["HostUser"]] = Reference(
        Literal["HostUser"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    username: Reference[Self, str] = Reference(str)
    """Username listed in HOST_USERS."""
    password: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """Password of that user."""


class VideoProviderMiroTalk(DataType):
    """MiroTalk SFU."""

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[Self, Literal["MiroTalk"]] = Reference(
        Literal["MiroTalk"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str)
    """Short description of the service."""
    base_url: Reference[Self, str] = Reference(str)
    """
    Public address of the MiroTalk SFU server. MiroTalk builds join links from the host
    name it is reached at, always over HTTPS.
    """
    enable: Reference[Self, bool] = Reference(bool, default=True)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, default=None)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    api_key: Reference[Self, SecretKey] = Reference(SecretKey, default=...)
    """API key secret set in API_KEY_SECRET."""
    presenter: Reference[Self, VideoMiroTalkPresenter] = Reference(
        VideoMiroTalkPresenter, default=...
    )
    """How hosts become presenters."""
    end_on_cancel: Reference[Self, bool] = Reference(bool, default=...)
    """
    End a running meeting when the booking or poll meeting is cancelled (needs
    API_ALLOW_MEETING_END).
    """
    room_prefix: NullReference[Self, str] = NullReference(str, default=None)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, default=20)
    """Number of random characters in room names."""


class VideoProvider(GettableData, SettableData, QueryableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:VideoProvider` object.

    Defines a video conferencing service that creates meeting rooms for bookings and
    finalized polls. Invitations carry a stable server link that sends hosts and guests
    to the room with their own role.
    """

    __data_type_name__: ClassVar[str] = "x:VideoProvider"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    data_type: Reference[
        Self,
        Literal[
            "Jitsi",
            "Galene",
            "Zoom",
            "BigBlueButton",
            "OpenVidu",
            "MiroTalk",
            "UrlTemplate",
        ],
    ] = Reference(
        Literal[
            "Jitsi",
            "Galene",
            "Zoom",
            "BigBlueButton",
            "OpenVidu",
            "MiroTalk",
            "UrlTemplate",
        ],
        attr_name="@type",
        init=False,
    )
    """The variant this is, its `@type`."""
    description: Reference[Self, str] = Reference(str, init=False)
    """Short description of the service."""
    enable: Reference[Self, bool] = Reference(bool, init=False)
    """Whether bookings and polls can use this provider."""
    member_tenant_id: NullReference[Self, ID] = NullReference(ID, init=False)
    """
    Tenant whose accounts may use this provider. When empty, only accounts without a
    tenant may use it.

    Enterprise feature.
    """
    room_prefix: NullReference[Self, str] = NullReference(str, init=False)
    """Text put before the random room name."""
    room_name_length: Reference[Self, int] = Reference(int, init=False)
    """Number of random characters in room names."""

    @override
    @classmethod
    def get(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        ids: Iterable[ID] | ReferenceBase[Any, list[ID]] | None = None,
        properties: Iterable[str | ReferenceBase[Any, Any]]
        | ListReference[Any, str]
        | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[GetResponse[VideoProviderVariant]]:
        """
        Fetch VideoProvider objects, each as the class of its variant.

        When `properties` names some, `@type` is asked for too: it tells the
        variants apart.
        """
        return returning(
            super().get(ids, with_type(properties), account_id),
            GetResponse[VideoProviderVariant],
        )

    @override
    @classmethod
    def set(  # pyright: ignore[reportIncompatibleMethodOverride]
        cls,
        if_in_state: str | Reference[Any, str] | None = None,
        create: Mapping[ID, VideoProviderVariant]
        | DictReference[Any, ID, Any]
        | None = None,
        update: Mapping[ID, Patch[Any]] | None = None,
        destroy: Iterable[ID] | ListReference[Any, ID] | None = None,
        account_id: ID | Reference[Any, ID] | DEFAULT_ACCOUNT = DEFAULT,
    ) -> MethodChain[SetResponse[Self]]:
        """
        Create, update and destroy VideoProvider objects.

        Each one created is an object of a variant's class. An update patches the
        properties it names, those of a variant's class too.
        """
        # Each variant's class is an object of the type, for the server.
        created = cast(
            "Mapping[ID, Self] | DictReference[Any, ID, Self] | None", create
        )
        return super().set(if_in_state, created, update, destroy, account_id)
