# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

from jmapy.session import JMAPSession

from jmapy.capability.stalwart.tracer import Tracer


async def test_get_seeded_tracer(session: JMAPSession) -> None:
    resp = await session.execute(Tracer.get())
    tracers = resp.expect_first().list
    assert len(tracers) == 1


async def test_query_returns_one_id(session: JMAPSession) -> None:
    resp = await session.execute(Tracer.query())
    ids = resp.expect_first().ids
    assert len(ids) == 1
