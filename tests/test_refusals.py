# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

"""What the server refuses, read through jmapy's SetError, as the docs tell it."""

from jmapy.session import JMAPSession

from jmapy.capability.stalwart import (
    Account,
    BlockedIp,
    Domain,
    PasswordCredential,
    UserAccount,
)


async def _domain_id(session: JMAPSession, name: str = "example.com") -> str:
    response = await session.execute(Domain.query(filter=Domain.name == name))
    (domain_id,) = response.expect_first().ids
    return domain_id


async def test_weak_password(session: JMAPSession) -> None:
    user = UserAccount(
        name="bob",
        domain_id=await _domain_id(session),
        credentials={"0": PasswordCredential(secret="abc")},
    )
    response = await session.execute(Account.set(create={"new": user}))
    result = response.expect_first()
    assert not result.created
    assert result.not_created is not None
    error = result.not_created["new"]
    assert error.type == "invalidProperties"
    assert error.properties == ["secret"]
    assert error.description == "Password must be at least 8 characters long."


async def test_weak_password_in_a_patch(session: JMAPSession) -> None:
    response = await session.execute(Account.query(filter=Account.name == "superadmin"))
    (admin,) = response.expect_first().ids
    response = await session.execute(
        Account.set(
            update={
                admin: {UserAccount.credentials["0"]: PasswordCredential(secret="abc")}
            }
        )
    )
    result = response.expect_first()
    assert result.not_updated is not None
    assert result.not_updated[admin].type == "invalidProperties"


async def test_name_taken(session: JMAPSession) -> None:
    domain_id = await _domain_id(session)
    response = await session.execute(
        Domain.set(create={"again": Domain(name="example.com")}).then(
            Account.set(
                create={"again": UserAccount(name="superadmin", domain_id=domain_id)}
            )
        )
    )
    domains, accounts = response.expect_all()
    assert domains.not_created is not None
    assert domains.not_created["again"].type == "primaryKeyViolation"
    assert domains.not_created["again"].properties == ["name"]
    assert accounts.not_created is not None
    assert accounts.not_created["again"].type == "primaryKeyViolation"
    assert accounts.not_created["again"].properties == ["email"]


async def test_same_name_in_another_domain(session: JMAPSession) -> None:
    other = await _domain_id(session, "example2.xyz")
    response = await session.execute(
        Account.set(create={"new": UserAccount(name="superadmin", domain_id=other)})
    )
    assert response.expect_first().created


async def test_no_such_domain(session: JMAPSession) -> None:
    response = await session.execute(
        Account.set(create={"new": UserAccount(name="bob", domain_id="nope")})
    )
    result = response.expect_first()
    assert result.not_created is not None
    assert result.not_created["new"].type == "invalidForeignKey"


async def test_no_such_object(session: JMAPSession) -> None:
    response = await session.execute(
        Account.set(update={"nope": {Account.description: "d"}}, destroy=["nope"])
    )
    result = response.expect_first()
    assert result.not_updated is not None
    assert result.not_updated["nope"].type == "notFound"
    assert result.not_destroyed is not None
    assert result.not_destroyed["nope"].type == "notFound"


async def test_not_an_address(session: JMAPSession) -> None:
    response = await session.execute(
        BlockedIp.set(create={"new": BlockedIp(address="not an address")})
    )
    result = response.expect_first()
    assert result.not_created is not None
    assert result.not_created["new"].type == "invalidPatch"
    assert result.not_created["new"].properties == ["address"]
