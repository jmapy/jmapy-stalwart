# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

from jmapy.session import JMAPSession

from jmapy.capability.stalwart.domain import (
    DkimManagementManual,
    DkimManagementProperties,
    Domain,
    SubAddressingEnabled,
)


async def test_get_all(session: JMAPSession) -> None:
    resp = await session.execute(Domain.get())
    domains = resp.expect_first().list
    assert len(domains) == 2
    names = {d.name for d in domains}
    assert names == {"example.com", "example2.xyz"}


async def test_query_returns_seeded_ids(session: JMAPSession) -> None:
    resp = await session.execute(Domain.query())
    ids = resp.expect_first().ids
    assert len(ids) == 2


async def test_get_by_id(session: JMAPSession) -> None:
    query_resp = await session.execute(Domain.query())
    ids = query_resp.expect_first().ids

    resp = await session.execute(Domain.get(ids=[ids[0]]))
    found = resp.expect_first().list
    assert len(found) == 1
    assert found[0].name in {"example.com", "example2.xyz"}


async def test_get_specific_properties(session: JMAPSession) -> None:
    resp = await session.execute(Domain.get(properties=[Domain.name]))
    domains = resp.expect_first().list
    assert len(domains) == 2
    for d in domains:
        assert d.name


async def test_set_create(session: JMAPSession) -> None:
    new_domain = Domain(
        name="created.example.org", dkim_management=DkimManagementManual()
    )
    resp = await session.execute(Domain.set(create={"d-new": new_domain}))
    result = resp.expect_first()
    assert result.created
    assert "d-new" in result.created

    after = await session.execute(Domain.get())
    domains = {d.name: d for d in after.expect_first().list}
    assert len(domains) == 3
    created = domains["created.example.org"]
    # The variant given is kept; those left out are the server's defaults.
    assert isinstance(created.dkim_management, DkimManagementManual)
    assert isinstance(domains["example.com"].dkim_management, DkimManagementProperties)
    assert isinstance(created.sub_addressing, SubAddressingEnabled)


async def test_set_update(session: JMAPSession) -> None:
    query_resp = await session.execute(Domain.query())
    target = query_resp.expect_first().ids[0]

    resp = await session.execute(
        Domain.set(update={target: {Domain.description: "Updated by test"}})
    )
    result = resp.expect_first()
    assert result.updated
    assert target in result.updated

    after = await session.execute(Domain.get(ids=[target]))
    fetched = after.expect_first().list[0]
    assert fetched.description == "Updated by test"


async def test_set_destroy(session: JMAPSession) -> None:
    before = set((await session.execute(Domain.query())).expect_first().ids)

    # Create a throwaway domain (no dependents) so destroy can't be blocked.
    # Automatic DKIM management would make keys linked to it, which block destroying.
    seed = Domain(name="todestroy.example.org", dkim_management=DkimManagementManual())
    _ = await session.execute(Domain.set(create={"d-tmp": seed}))

    after_create = set((await session.execute(Domain.query())).expect_first().ids)
    (target,) = after_create - before

    resp = await session.execute(Domain.set(destroy=[target]))
    result = resp.expect_first()
    assert result.destroyed
    assert target in result.destroyed

    after = (await session.execute(Domain.query())).expect_first().ids
    assert target not in after


async def test_set_destroy_linked(session: JMAPSession) -> None:
    # The seeded accounts and the settings use example.com, so it can't go.
    domains = (await session.execute(Domain.get())).expect_first().list
    target = next(d.id for d in domains if d.name == "example.com")

    resp = await session.execute(Domain.set(destroy=[target]))
    result = resp.expect_first()
    assert not result.destroyed
    assert result.not_destroyed
    assert result.not_destroyed[target].type == "objectIsLinked"


async def test_query_filters(session: JMAPSession) -> None:
    domains = (await session.execute(Domain.get())).expect_first().list
    by_name = {d.name: d.id for d in domains}

    resp = await session.execute(Domain.query(filter=Domain.name == "example2.xyz"))
    assert resp.expect_first().ids == [by_name["example2.xyz"]]
    # The text is a word of the name: "example2" is another
    resp = await session.execute(Domain.query(filter=Domain.filter_text("example")))
    assert resp.expect_first().ids == [by_name["example.com"]]
