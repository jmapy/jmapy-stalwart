# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

from jmapy.session import JMAPSession

from jmapy.capability.stalwart.system_settings import SystemSettings


async def test_get_singleton(session: JMAPSession) -> None:
    # SystemSettings is a singleton addressed by the fixed id "singleton".
    resp = await session.execute(SystemSettings.get(ids=["singleton"]))
    settings = resp.expect_first().list
    assert len(settings) == 1
    assert settings[0].default_hostname == "example.net"
