# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

from jmapy.session import JMAPSession

from jmapy.capability.stalwart.account import (
    Account,
    GroupAccount,
    PasswordCredential,
    UserAccount,
    UserRolesUser,
)
from jmapy.capability.stalwart.common import PermissionsInherit, RolesDefault
from jmapy.capability.stalwart.domain import Domain


async def test_get(session: JMAPSession) -> None:
    resp = await session.execute(Account.get())
    result = resp.expect_first().list
    assert len(result) == 2


async def test_query_returns_seeded_ids(session: JMAPSession) -> None:
    resp = await session.execute(Account.query())
    ids = resp.expect_first().ids
    assert len(ids) == 2


async def test_get_by_id(session: JMAPSession) -> None:
    query_resp = await session.execute(Account.query())
    ids = query_resp.expect_first().ids

    resp = await session.execute(Account.get(ids=[ids[0]]))
    found = resp.expect_first().list
    assert len(found) == 1
    assert found[0].name in {"superadmin", "sales"}


async def test_get_specific_properties(session: JMAPSession) -> None:
    # The holder asks for @type as well, so each comes as its variant's class.
    resp = await session.execute(Account.get(properties=[Account.name]))
    accounts = resp.expect_first().list
    assert len(accounts) == 2
    by_name = {a.name: a for a in accounts}
    assert set(by_name) == {"superadmin", "sales"}
    assert isinstance(by_name["superadmin"], UserAccount)
    assert isinstance(by_name["sales"], GroupAccount)


async def _first_domain_id(session: JMAPSession) -> str:
    domains = (await session.execute(Domain.get())).expect_first().list
    return domains[0].id


async def test_set_create_user_account(session: JMAPSession) -> None:
    domain_id = await _first_domain_id(session)

    user = UserAccount(
        name="newuser",
        domain_id=domain_id,
        credentials={"0": PasswordCredential(secret="correct horse battery staple")},
    )

    resp = await session.execute(Account.set(create={"u-new": user}))
    result = resp.expect_first()
    assert result.created
    assert "u-new" in result.created
    new_id = result.created["u-new"].id

    fetched = (await session.execute(Account.get(ids=[new_id]))).expect_first().list
    assert len(fetched) == 1
    assert isinstance(fetched[0], UserAccount)
    assert fetched[0].name == "newuser"
    # Left out, the roles and permissions are the server's defaults.
    assert isinstance(fetched[0].roles, UserRolesUser)
    assert isinstance(fetched[0].permissions, PermissionsInherit)


async def test_set_create_group_account(session: JMAPSession) -> None:
    domain_id = await _first_domain_id(session)

    group = GroupAccount(
        name="newgroup",
        domain_id=domain_id,
        roles=RolesDefault(),
    )

    resp = await session.execute(Account.set(create={"g-new": group}))
    result = resp.expect_first()
    assert result.created
    assert "g-new" in result.created
    new_id = result.created["g-new"].id

    fetched = (await session.execute(Account.get(ids=[new_id]))).expect_first().list
    assert len(fetched) == 1
    assert isinstance(fetched[0], GroupAccount)
    assert fetched[0].name == "newgroup"


async def test_group_members(session: JMAPSession) -> None:
    # A set is a dict of its members: a patch names one, and null takes it out.
    by_name = {
        account.name: account.id
        for account in (await session.execute(Account.get())).expect_first().list
    }
    admin, sales = by_name["superadmin"], by_name["sales"]

    async def groups_after(*, member: bool | None) -> dict[str, bool]:
        response = await session.execute(
            Account.set(
                update={admin: {UserAccount.member_group_ids[sales]: member}}
            ).then(Account.get(ids=[admin]))
        )
        updated, read = response.expect_all()
        assert updated.updated == {admin: None}
        (user,) = read.list
        assert isinstance(user, UserAccount)
        return user.member_group_ids

    assert await groups_after(member=True) == {sales: True}
    assert await groups_after(member=None) == {}


async def test_query_then_get(session: JMAPSession) -> None:
    # The ids a query finds, read in the same request.
    response = await session.execute(
        Account.query(filter=Account.name == "sales").then(
            lambda found: Account.get(found.ids)
        )
    )
    found, accounts = response.expect_all()
    (group,) = accounts.list
    assert found.ids == [group.id]
    assert isinstance(group, GroupAccount)
    assert group.email_address == "sales@example.com"
