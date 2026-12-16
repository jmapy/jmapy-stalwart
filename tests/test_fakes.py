# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

from jmapy.capability.stalwart import STALWART_VERSION
from tests.fakes import IMITATES


def test_imitates_this_stalwart() -> None:
    # The fake's answers were recorded from one line of Stalwart releases. When
    # the bindings move to another, record them again: see tests/fakes.py.
    assert STALWART_VERSION.startswith(f"{IMITATES}.")
