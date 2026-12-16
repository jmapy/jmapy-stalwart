# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

import json
from collections.abc import AsyncGenerator
from typing import cast

import pytest
from jmapy.auth import BasicLogin
from jmapy.session import JMAPSession, start_session

from jmapy.capability.stalwart import StalwartCapability
from tests.fakes import JSON, LOGIN, PLAN, FakeStalwart, serve


@pytest.fixture
def server() -> FakeStalwart:
    """Give each test a fresh fake server, seeded with the plan as the real one was."""
    server = FakeStalwart()
    server.seed(cast("list[JSON]", json.loads(PLAN.read_text())))
    return server


@pytest.fixture
async def session(server: FakeStalwart) -> AsyncGenerator[JMAPSession]:
    """Start a session on `server` as the plan's administrator, and enter it."""
    async with (
        serve(server) as endpoint,
        start_session(
            BasicLogin(*LOGIN),
            StalwartCapability,
            jmap_session_endpoint=endpoint,
        ) as session,
    ):
        yield session
