# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
Download Stalwart's schema.json for a release, checked against its checksum.

The schema is in Stalwart's repository at resources/schema/, gzipped, next to a
file with its SHA-256 (unpadded base64url, of the gzipped file). Each release's
is kept in build/schema/<tag>/, so building again needs no network.

A release is named in full, as v1.3.0, or by its line, as 1.3: the newest
release of the line, which GitHub is asked for.
"""

import base64
import gzip
import hashlib
import json
import re
import urllib.request
from pathlib import Path
from typing import TYPE_CHECKING, Any, cast

if TYPE_CHECKING:
    from http.client import HTTPResponse

REPOSITORY = "stalwartlabs/stalwart"
LATEST_RELEASE_URL = f"https://api.github.com/repos/{REPOSITORY}/releases/latest"
RELEASES_URL = (
    f"https://api.github.com/repos/{REPOSITORY}/releases?per_page=100&page={{page}}"
)
# Where Stalwart's own reference lists the objects it has a page for.
REFERENCE_INDEX_URL = "https://stalw.art/docs/ref/"
SCHEMA_URL = (
    f"https://raw.githubusercontent.com/{REPOSITORY}/{{tag}}/resources/schema/{{name}}"
)
SCHEMA_FILE = "schema.json.gz"
CHECKSUM_FILE = "schema.json.sha256"
CACHE_DIR = Path(__file__).parent / "schema"
USER_AGENT = "jmapy-stalwart-codegen"
TIMEOUT = 60

_TAG = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")
_LINE = re.compile(r"^v?(\d+)\.(\d+)$")
_REFERENCE_PAGE = re.compile(r"/docs/ref/object/([a-z0-9-]+)")
# More pages of releases than Stalwart has: the listing ends at an empty one.
_MAX_PAGES = 20


def _get(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})  # noqa: S310
    opened = urllib.request.urlopen(request, timeout=TIMEOUT)  # pyright: ignore[reportAny]  # noqa: S310
    with cast("HTTPResponse", opened) as response:
        return response.read()


def latest_tag() -> str:
    """Return the tag of Stalwart's latest release, such as v1.3.0."""
    release = cast("dict[str, Any]", json.loads(_get(LATEST_RELEASE_URL)))
    return cast("str", release["tag_name"])


def normalize_tag(version: str) -> str:
    """Return the tag of the release `version` names: v1.3.0 for "1.3.0" or "v1.3.0"."""
    match = _TAG.match(version.strip())
    if match is None:
        msg = f"'{version}' is not a Stalwart release such as v1.3.0"
        raise ValueError(msg)
    return "v{}.{}.{}".format(*match.groups())


def released_tags() -> list[str]:
    """Return the tag of every release of Stalwart, leaving out pre-releases."""
    tags: list[str] = []
    for page in range(1, _MAX_PAGES + 1):
        releases = cast(
            "list[dict[str, Any]]", json.loads(_get(RELEASES_URL.format(page=page)))
        )
        if not releases:
            break
        tags += [
            cast("str", release["tag_name"])
            for release in releases
            if not (release["draft"] or release["prerelease"])
        ]
    return tags


def newest_of(line: str, tags: list[str]) -> str:
    """Return the newest of `tags` in the release line `line`: v1.0.3 for "1.0"."""
    match = _LINE.match(line.strip())
    if match is None:
        msg = f"'{line}' is not a line of Stalwart releases such as 1.3"
        raise ValueError(msg)
    major, minor = match.groups()
    patches = [
        int(found.group(3))
        for tag in tags
        if (found := _TAG.match(tag)) and found.group(1, 2) == (major, minor)
    ]
    if not patches:
        msg = f"Stalwart has no release in the line {major}.{minor}"
        raise ValueError(msg)
    return f"v{major}.{minor}.{max(patches)}"


def resolve_tag(version: str) -> str:
    """
    Return the tag `version` names: a release, or the newest of a line of them.

    v1.3.0 for "1.3.0", and for "1.3" while 1.3.0 is the newest 1.3 release.
    """
    if _LINE.match(version.strip()):
        return newest_of(version, released_tags())
    return normalize_tag(version)


def documented_objects() -> set[str] | None:
    """
    Return the objects Stalwart's reference has a page for, as their pages' names.

    The reference is of Stalwart's latest release, so an object an older release
    had may have none. None when the reference can't be read: a link to it is
    then made for every object.
    """
    try:
        index = _get(REFERENCE_INDEX_URL).decode(errors="replace")
    except OSError:
        return None
    return set(_REFERENCE_PAGE.findall(index)) or None


def version_of(tag: str) -> str:
    """Return the version a tag names, v1.3.0 being 1.3.0."""
    return normalize_tag(tag).removeprefix("v")


def _checksum(data: bytes) -> str:
    digest = hashlib.sha256(data).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode()


def load_schema(tag: str, cache_dir: Path = CACHE_DIR) -> dict[str, Any]:
    """
    Return the schema of the release `tag`, downloading it unless it is cached.

    Raise ValueError if the schema does not match the checksum published with it.
    """
    folder = cache_dir / tag
    archive = folder / SCHEMA_FILE
    checksum = folder / CHECKSUM_FILE
    if not (archive.is_file() and checksum.is_file()):
        folder.mkdir(parents=True, exist_ok=True)
        data = _get(SCHEMA_URL.format(tag=tag, name=SCHEMA_FILE))
        expected = _get(SCHEMA_URL.format(tag=tag, name=CHECKSUM_FILE))
        _ = checksum.write_bytes(expected)
        _ = archive.write_bytes(data)

    data = archive.read_bytes()
    expected = checksum.read_text().strip()
    if _checksum(data) != expected:
        archive.unlink()
        msg = f"The schema of {tag} does not match its published SHA-256 {expected}"
        raise ValueError(msg)
    return cast("dict[str, Any]", json.loads(gzip.decompress(data)))
