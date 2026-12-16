# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT

import datetime as dt

from jmapy.session import JMAPSession

from jmapy.capability.stalwart import DeliveryError, QueuedMessage
from tests.fakes import FakeStalwart

SENDER = "alice@example.com"
RECIPIENT = "bob@nowhere.example"


async def test_read(server: FakeStalwart, session: JMAPSession) -> None:
    queued = server.queue(SENDER, RECIPIENT)

    response = await session.execute(
        QueuedMessage.query().then(lambda found: QueuedMessage.get(found.ids))
    )
    found, messages = response.expect_all()
    assert found.ids == [queued]
    (message,) = messages.list
    assert message.return_path == SENDER
    # The recipients are by address, each with how its delivery stands
    (recipient,) = message.recipients.values()
    assert list(message.recipients) == [RECIPIENT]
    assert isinstance(recipient.status, DeliveryError)
    assert recipient.status.data_type == "TemporaryFailure"
    assert recipient.status.error_message == (
        'No IP addresses found for "nowhere.example".'
    )


async def test_filter_by_recipient(server: FakeStalwart, session: JMAPSession) -> None:
    queued = server.queue(SENDER, RECIPIENT)
    _ = server.queue(SENDER, "carol@elsewhere.example")

    response = await session.execute(
        QueuedMessage.query(filter=QueuedMessage.filter_to(RECIPIENT))
    )
    assert response.expect_first().ids == [queued]


async def test_reschedule_and_cancel(
    server: FakeStalwart, session: JMAPSession
) -> None:
    queued = server.queue(SENDER, RECIPIENT)
    soon = dt.datetime(2026, 12, 14, 22, 20, tzinfo=dt.UTC)

    response = await session.execute(
        QueuedMessage.set(update={queued: {QueuedMessage.next_retry: soon}}).then(
            QueuedMessage.get(ids=[queued], properties=[QueuedMessage.next_retry])
        )
    )
    updated, read = response.expect_all()
    assert updated.updated == {queued: None}
    assert read.list[0].next_retry == soon

    response = await session.execute(QueuedMessage.set(destroy=[queued]))
    assert response.expect_first().destroyed == [queued]
    assert not server.objects["x:QueuedMessage"]
