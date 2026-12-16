# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
Build the docs site: a folder for each line of Stalwart releases.

    site.py versions DEFAULT_BRANCH   # the branches to build, for a job matrix
    site.py build SOURCE FOLDER       # the docs of the checkout SOURCE
    site.py index SITE VERSIONS       # SITE's versions.json and first page

The default branch has the bindings of the newest line of Stalwart releases,
and a branch named for a line, such as 1.0, has that line's. `versions` lists
them, from the repository it is run in, with every branch fetched. `build`
makes one branch's docs with the packages its uv.lock names, and `index`
writes what joins the folders: versions.json, which the selector in each
page's sidebar reads (docs/_static/versions.js), and a first page that leads
to the newest line's docs.

.github/workflows/docs.yml runs the three, the default branch's copy of this
file for every branch.
"""

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import TypedDict, cast

PACKAGE = "src/jmapy/capability/stalwart/__init__.py"
LINE_BRANCH = re.compile(r"\d+\.\d+")
STALWART_VERSION = re.compile(r'^STALWART_VERSION = "([^"]+)"$', re.MULTILINE)

FIRST_PAGE = """\
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>jmapy-stalwart</title>
<link rel="canonical" href="{line}/">
<meta http-equiv="refresh" content="0; url={line}/">
<p>The docs of jmapy-stalwart, for Stalwart {line}: <a href="{line}/">{line}/</a>.</p>
</html>
"""


class Version(TypedDict):
    """One line's docs: where they are built from, and what they are for."""

    branch: str
    line: str
    """The line of Stalwart releases, such as 1.3: the folder of its docs."""
    stalwart: str
    """The Stalwart release its bindings are generated from, such as 1.3.0."""


def git(*args: str) -> str:
    done = subprocess.run(("git", *args), check=True, capture_output=True, text=True)  # noqa: S607
    return done.stdout


def line_of(stalwart: str) -> str:
    """Return the line of the release `stalwart`: 1.3 for 1.3.0."""
    return ".".join(stalwart.split(".")[:2])


def order(version: Version) -> tuple[int, ...]:
    return tuple(int(part) for part in version["line"].split("."))


def stalwart_of(package: str) -> str:
    """Return the Stalwart release the package `package`, as text, says it is for."""
    found = STALWART_VERSION.search(package)
    if found is None:
        msg = f"{PACKAGE} names no STALWART_VERSION"
        raise ValueError(msg)
    return found.group(1)


def versions(default_branch: str) -> list[Version]:
    """
    Return the lines the site has, newest first, each with its branch.

    The default branch's line comes from it alone; a branch named for a line
    must have that line's bindings.
    """
    refs = git("for-each-ref", "--format=%(refname:lstrip=3)", "refs/remotes/origin")
    branches = [name for name in refs.split() if LINE_BRANCH.fullmatch(name)]
    found: dict[str, Version] = {}
    for branch in [default_branch, *branches]:
        stalwart = stalwart_of(git("show", f"origin/{branch}:{PACKAGE}"))
        line = line_of(stalwart)
        if branch not in {default_branch, line}:
            msg = f"The branch {branch} has the bindings of Stalwart {stalwart}"
            raise ValueError(msg)
        # The default branch's, when its line has a branch too
        _ = found.setdefault(line, Version(branch=branch, line=line, stalwart=stalwart))
    return sorted(found.values(), key=order, reverse=True)


def build(source: Path, folder: Path) -> None:
    """Build the docs of the checkout `source` into `folder`, warnings being errors."""
    # What only another build would read stays out of the site
    with tempfile.TemporaryDirectory() as doctrees:
        _ = subprocess.run(
            (  # noqa: S607
                "uv",
                "run",
                "--locked",
                "--group",
                "docs",
                "sphinx-build",
                "-W",
                "--keep-going",
                "-b",
                "html",
                "-d",
                doctrees,
                "docs",
                str(folder.resolve()),
            ),
            cwd=source,
            check=True,
        )


def index(site: Path, found: list[Version], latest: str) -> None:
    """Write `site`'s versions.json and its first page, which leads to `latest`."""
    missing = [
        v["line"] for v in found if not (site / v["line"] / "index.html").is_file()
    ]
    if missing:
        msg = f"The site has no docs for {', '.join(missing)}"
        raise ValueError(msg)
    listed = [{"line": v["line"], "stalwart": v["stalwart"]} for v in found]
    _ = (site / "versions.json").write_text(
        json.dumps({"latest": latest, "versions": listed}, indent=2) + "\n"
    )
    _ = (site / "index.html").write_text(FIRST_PAGE.format(line=latest))


def main(argv: list[str]) -> None:
    match argv:
        case ["versions", default_branch]:
            found = versions(default_branch)
            print("Building", ", ".join(v["line"] for v in found), file=sys.stderr)
            # One line, as a job's output
            print(f"versions={json.dumps(found)}")
        case ["build", source, folder]:
            build(Path(source), Path(folder))
        case ["index", site, listed]:
            found = cast("list[Version]", json.loads(listed))
            # The default branch's is first only if it is the newest, so the
            # newest line is found by its number
            index(Path(site), found, max(found, key=order)["line"])
        case _:
            sys.exit((__doc__ or "").strip())


if __name__ == "__main__":
    main(sys.argv[1:])
