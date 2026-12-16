# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""
Generate jmapy.capability.stalwart, and its API reference, from Stalwart's schema.

    python -m build.main                              # the latest Stalwart release
    python -m build.main --stalwart-version 1.0       # the newest release of a line
    python -m build.main --stalwart-version v1.3.0    # a given release
    python -m build.main --post 1                     # 1.3.0.post1: a fix to the
                                                      # generator, same Stalwart

The package and docs/api/ are replaced whole. The package is run through ruff
(which must then find nothing) and imported to check it, and the project's
version is set to Stalwart's.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from typing import cast

from build.docs import write_reference
from build.fetch import (
    documented_objects,
    latest_tag,
    load_schema,
    resolve_tag,
    version_of,
)
from build.plan import build_plan
from build.render import write_package

ROOT = Path(__file__).parent.parent
TARGET = ROOT / "src" / "jmapy" / "capability" / "stalwart"
REFERENCE = ROOT / "docs" / "api"


def _run(*args: str) -> None:
    print("$", " ".join(args), flush=True)
    _ = subprocess.run(args, cwd=ROOT, check=True)  # noqa: S603


def lint(target: Path) -> None:
    """Fix and format `target` with the project's ruff, then require it clean."""
    ruff = (sys.executable, "-m", "ruff")
    path = str(target.relative_to(ROOT))
    _run(*ruff, "check", "--fix", "--silent", "--exit-zero", path)
    _run(*ruff, "format", "--quiet", path)
    _run(*ruff, "check", path)
    _run(*ruff, "format", "--check", path)


def smoke_test() -> None:
    """Import the package in a fresh interpreter: every class builds its model."""
    _run(sys.executable, "-c", "import jmapy.capability.stalwart")


def set_version(version: str) -> None:
    uv = shutil.which("uv")
    if uv is None:
        msg = "uv is needed to set the project's version; install it"
        raise FileNotFoundError(msg)
    _run(uv, "version", "--no-sync", version)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    _ = parser.add_argument(
        "--stalwart-version",
        help=(
            "the Stalwart release, such as v1.3.0, or a line of them, such as "
            "1.3, for its newest (default: the latest release)"
        ),
    )
    _ = parser.add_argument(
        "--post",
        type=int,
        default=0,
        help="publish as a post-release of the Stalwart version, for generator fixes",
    )
    _ = parser.add_argument(
        "--keep-version",
        action="store_true",
        help="leave the project's version as it is",
    )
    args = parser.parse_args(argv)
    stalwart_version = cast("str | None", args.stalwart_version)
    keep_version = cast("bool", args.keep_version)
    post = cast("int", args.post)

    tag = resolve_tag(stalwart_version) if stalwart_version else latest_tag()
    version = version_of(tag)
    print(f"Generating the bindings of Stalwart {tag}", flush=True)

    plan = build_plan(load_schema(tag), version)
    written = write_package(plan, TARGET)
    print(f"Wrote {len(written)} files to {TARGET.relative_to(ROOT)}", flush=True)

    documented = documented_objects()
    if documented is None:
        print("Stalwart's reference can't be read: linking every object to it")
    pages = write_reference(plan, REFERENCE, documented)
    print(f"Wrote {len(pages)} pages to {REFERENCE.relative_to(ROOT)}", flush=True)

    lint(TARGET)
    smoke_test()

    if not keep_version:
        set_version(f"{version}.post{post}" if post else version)


if __name__ == "__main__":
    main()
