from datetime import UTC, datetime
from unittest.mock import AsyncMock, MagicMock, patch
from uuid import uuid4

import pytest

from app.database.models import Conversation
from app.services.conversation_service import (
    create_conversation_record,
    delete_conversation,
    find_conversation,
    list_conversations,
    rename_conversation,
    update_conversation_metadata,
)


@pytest.fixture
def mock_session():
    """Provide a mocked asynchronous database session."""

    session = MagicMock()

    session.flush = AsyncMock()
    session.scalar = AsyncMock()
    session.scalars = AsyncMock()

    with patch(
        "app.services.conversation_service.session_scope",
    ) as mock_scope:
        mock_scope.return_value.__aenter__.return_value = session

        yield session


async def test_create_conversation_record(mock_session) -> None:
    """Verify conversation creation and ownership."""

    user_id = uuid4()
    thread_id = uuid4()

    def assign_id():
        conversation = mock_session.add.call_args.args[0]
        conversation.id = thread_id

    mock_session.flush.side_effect = assign_id

    result = await create_conversation_record(
        user_id=user_id,
    )

    assert result == thread_id

    mock_session.add.assert_called_once()
    mock_session.flush.assert_awaited_once()

    conversation = mock_session.add.call_args.args[0]

    assert isinstance(conversation, Conversation)
    assert conversation.user_id == user_id


async def test_find_conversation(mock_session) -> None:
    """Retrieve a conversation owned by the user."""

    user_id = uuid4()
    thread_id = uuid4()

    conversation = Conversation(
        id=thread_id,
        user_id=user_id,
        title="Singapore trip",
    )

    mock_session.scalar.return_value = conversation

    result = await find_conversation(
        user_id=user_id,
        thread_id=thread_id,
    )

    assert result is conversation

    statement = mock_session.scalar.await_args.args[0]
    parameters = statement.compile().params

    assert user_id in parameters.values()
    assert thread_id in parameters.values()
    assert "user_id" in str(statement.whereclause)


async def test_find_unknown_conversation(mock_session) -> None:
    """Return None for missing or inaccessible conversations."""

    mock_session.scalar.return_value = None

    result = await find_conversation(
        user_id=uuid4(),
        thread_id=uuid4(),
    )

    assert result is None


async def test_list_conversations(mock_session) -> None:
    """Retrieve recent conversations for one user."""

    user_id = uuid4()
    thread_id = uuid4()
    timestamp = datetime.now(UTC)

    conversation = Conversation(
        id=thread_id,
        user_id=user_id,
        title="Singapore trip",
        created_at=timestamp,
        updated_at=timestamp,
    )

    scalar_result = MagicMock()
    scalar_result.all.return_value = [conversation]

    mock_session.scalars.return_value = scalar_result

    result = await list_conversations(
        user_id=user_id,
        limit=10,
    )

    assert result == [
        {
            "thread_id": thread_id,
            "title": "Singapore trip",
            "created_at": timestamp,
            "updated_at": timestamp,
        },
    ]

    statement = mock_session.scalars.await_args.args[0]
    parameters = statement.compile().params

    assert user_id in parameters.values()
    assert 10 in parameters.values()
    assert "user_id" in str(statement.whereclause)
    assert "updated_at DESC" in str(statement)


async def test_list_empty_conversations(mock_session) -> None:
    """Return an empty list when no conversations exist."""

    scalar_result = MagicMock()
    scalar_result.all.return_value = []

    mock_session.scalars.return_value = scalar_result

    result = await list_conversations(
        user_id=uuid4(),
    )

    assert result == []


async def test_update_initial_title(mock_session) -> None:
    """Use the first query as the conversation title."""

    user_id = uuid4()
    thread_id = uuid4()

    conversation = Conversation(
        id=thread_id,
        user_id=user_id,
        title="New conversation",
        updated_at=datetime(2026, 1, 1, tzinfo=UTC),
    )

    previous_timestamp = conversation.updated_at

    mock_session.scalar.return_value = conversation

    await update_conversation_metadata(
        user_id=user_id,
        thread_id=thread_id,
        query="  Plan a Singapore trip.  ",
    )

    assert conversation.title == "Plan a Singapore trip."
    assert conversation.updated_at > previous_timestamp

    statement = mock_session.scalar.await_args.args[0]
    parameters = statement.compile().params

    assert user_id in parameters.values()
    assert thread_id in parameters.values()


async def test_preserve_existing_title(mock_session) -> None:
    """Do not overwrite the original conversation title."""

    user_id = uuid4()
    thread_id = uuid4()

    conversation = Conversation(
        id=thread_id,
        user_id=user_id,
        title="Singapore trip",
        updated_at=datetime(2026, 1, 1, tzinfo=UTC),
    )

    previous_timestamp = conversation.updated_at

    mock_session.scalar.return_value = conversation

    await update_conversation_metadata(
        user_id=user_id,
        thread_id=thread_id,
        query="What is my travel budget?",
    )

    assert conversation.title == "Singapore trip"
    assert conversation.updated_at > previous_timestamp


async def test_title_length_limit(mock_session) -> None:
    """Limit automatically generated titles to 80 characters."""

    user_id = uuid4()
    thread_id = uuid4()

    conversation = Conversation(
        id=thread_id,
        user_id=user_id,
        title="New conversation",
    )

    mock_session.scalar.return_value = conversation

    await update_conversation_metadata(
        user_id=user_id,
        thread_id=thread_id,
        query="a" * 200,
    )

    assert conversation.title == "a" * 80


async def test_update_unknown_conversation(mock_session) -> None:
    """Do nothing when the conversation is inaccessible."""

    mock_session.scalar.return_value = None

    await update_conversation_metadata(
        user_id=uuid4(),
        thread_id=uuid4(),
        query="Plan a trip.",
    )

    mock_session.scalar.assert_awaited_once()
    mock_session.add.assert_not_called()
    mock_session.flush.assert_not_awaited()


async def test_rename_conversation(mock_session) -> None:
    """Rename a conversation owned by the user."""

    user_id = uuid4()
    thread_id = uuid4()

    mock_session.scalar.return_value = thread_id

    result = await rename_conversation(
        user_id=user_id,
        thread_id=thread_id,
        title="Singapore Family Vacation",
    )

    assert result is True

    mock_session.scalar.assert_awaited_once()

    statement = mock_session.scalar.await_args.args[0]
    parameters = statement.compile().params

    assert user_id in parameters.values()
    assert thread_id in parameters.values()
    assert "Singapore Family Vacation" in parameters.values()
    assert "user_id" in str(statement.whereclause)


async def test_rename_strips_whitespace(mock_session) -> None:
    """Remove surrounding whitespace from conversation titles."""

    thread_id = uuid4()

    mock_session.scalar.return_value = thread_id

    result = await rename_conversation(
        user_id=uuid4(),
        thread_id=thread_id,
        title="  Singapore Vacation  ",
    )

    assert result is True

    statement = mock_session.scalar.await_args.args[0]
    parameters = statement.compile().params

    assert "Singapore Vacation" in parameters.values()
    assert "  Singapore Vacation  " not in parameters.values()


async def test_rename_unknown_conversation(mock_session) -> None:
    """Reject missing or inaccessible conversations."""

    mock_session.scalar.return_value = None

    result = await rename_conversation(
        user_id=uuid4(),
        thread_id=uuid4(),
        title="Updated title",
    )

    assert result is False


async def test_rename_empty_title(mock_session) -> None:
    """Reject blank conversation titles."""

    with pytest.raises(
        ValueError,
        match="Conversation title cannot be empty",
    ):
        await rename_conversation(
            user_id=uuid4(),
            thread_id=uuid4(),
            title="   ",
        )

    mock_session.scalar.assert_not_awaited()


async def test_rename_title_length_limit(mock_session) -> None:
    """Reject titles exceeding the permitted length."""

    with pytest.raises(
        ValueError,
        match="Conversation title cannot exceed 200 characters",
    ):
        await rename_conversation(
            user_id=uuid4(),
            thread_id=uuid4(),
            title="a" * 201,
        )

    mock_session.scalar.assert_not_awaited()


async def test_delete_conversation(mock_session) -> None:
    """Delete an owned conversation and its checkpoints."""

    user_id = uuid4()
    thread_id = uuid4()

    mock_session.scalar.return_value = thread_id
    mock_session.execute = AsyncMock()

    result = await delete_conversation(
        user_id=user_id,
        thread_id=thread_id,
    )

    assert result is True

    mock_session.scalar.assert_awaited_once()

    statement = mock_session.scalar.await_args.args[0]
    parameters = statement.compile().params

    assert user_id in parameters.values()
    assert thread_id in parameters.values()
    assert "user_id" in str(statement.whereclause)

    assert mock_session.execute.await_count == 3

    expected_tables = [
        "agent_memory.checkpoint_writes",
        "agent_memory.checkpoint_blobs",
        "agent_memory.checkpoints",
    ]

    for call, table in zip(
        mock_session.execute.await_args_list,
        expected_tables,
        strict=True,
    ):
        sql = str(call.args[0])
        parameters = call.args[1]

        assert f"DELETE FROM {table}" in sql
        assert "WHERE thread_id = :thread_id" in sql

        assert parameters == {
            "thread_id": f"{user_id}:{thread_id}",
        }


async def test_delete_unknown_conversation(mock_session) -> None:
    """Do not delete checkpoints for inaccessible conversations."""

    mock_session.scalar.return_value = None
    mock_session.execute = AsyncMock()

    result = await delete_conversation(
        user_id=uuid4(),
        thread_id=uuid4(),
    )

    assert result is False

    mock_session.scalar.assert_awaited_once()
    mock_session.execute.assert_not_awaited()


async def test_delete_checkpoint_failure(mock_session) -> None:
    """Propagate checkpoint deletion failures."""

    thread_id = uuid4()

    mock_session.scalar.return_value = thread_id

    mock_session.execute = AsyncMock(
        side_effect=RuntimeError(
            "Checkpoint deletion failed.",
        ),
    )

    with pytest.raises(
        RuntimeError,
        match="Checkpoint deletion failed",
    ):
        await delete_conversation(
            user_id=uuid4(),
            thread_id=thread_id,
        )

    mock_session.execute.assert_awaited_once()
