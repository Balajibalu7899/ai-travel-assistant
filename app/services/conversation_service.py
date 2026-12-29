from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import delete, select, text, update

from app.database.connection import session_scope
from app.database.models import Conversation


async def create_conversation_record(
    user_id: UUID,
) -> UUID:
    """Create a conversation owned by a user."""

    async with session_scope() as session:
        conversation = Conversation(
            user_id=user_id,
        )

        session.add(conversation)

        await session.flush()

        return conversation.id


async def find_conversation(
    user_id: UUID,
    thread_id: UUID,
) -> Conversation | None:
    """Retrieve a conversation owned by the supplied user."""

    statement = select(Conversation).where(
        Conversation.id == thread_id,
        Conversation.user_id == user_id,
    )

    async with session_scope() as session:
        return await session.scalar(statement)


async def list_conversations(
    user_id: UUID,
    limit: int = 50,
) -> list[dict]:
    """Retrieve the user's conversations."""

    statement = (
        select(Conversation)
        .where(Conversation.user_id == user_id)
        .order_by(Conversation.updated_at.desc())
        .limit(limit)
    )

    async with session_scope() as session:
        result = await session.scalars(statement)

        return [
            {
                "thread_id": conversation.id,
                "title": conversation.title,
                "created_at": conversation.created_at,
                "updated_at": conversation.updated_at,
            }
            for conversation in result.all()
        ]


async def update_conversation_metadata(
    user_id: UUID,
    thread_id: UUID,
    query: str,
) -> None:
    """Update conversation activity and its initial title."""

    statement = select(Conversation).where(
        Conversation.id == thread_id,
        Conversation.user_id == user_id,
    )

    async with session_scope() as session:
        conversation = await session.scalar(statement)

        if conversation is None:
            return

        if conversation.title == "New conversation":
            conversation.title = query.strip()[:80]

        conversation.updated_at = datetime.now(UTC)


async def rename_conversation(
    user_id: UUID,
    thread_id: UUID,
    title: str,
) -> bool:
    """Rename a conversation owned by the authenticated user."""

    title = title.strip()

    if not title:
        raise ValueError("Conversation title cannot be empty.")

    if len(title) > 200:
        raise ValueError("Conversation title cannot exceed 200 characters.")

    statement = (
        update(Conversation)
        .where(
            Conversation.id == thread_id,
            Conversation.user_id == user_id,
        )
        .values(
            title=title,
            updated_at=datetime.now(UTC),
        )
        .returning(Conversation.id)
    )

    async with session_scope() as session:
        result = await session.scalar(statement)

        return result is not None


async def delete_conversation(
    user_id: UUID,
    thread_id: UUID,
) -> bool:
    """Delete an owned conversation and its checkpoint data."""

    checkpoint_thread_id = f"{user_id}:{thread_id}"

    statement = (
        delete(Conversation)
        .where(
            Conversation.id == thread_id,
            Conversation.user_id == user_id,
        )
        .returning(Conversation.id)
    )

    async with session_scope() as session:
        deleted_id = await session.scalar(statement)

        if deleted_id is None:
            return False

        parameters = {
            "thread_id": checkpoint_thread_id,
        }

        await session.execute(
            text(
                "DELETE FROM agent_memory.checkpoint_writes "
                "WHERE thread_id = :thread_id"
            ),
            parameters,
        )

        await session.execute(
            text(
                "DELETE FROM agent_memory.checkpoint_blobs WHERE thread_id = :thread_id"
            ),
            parameters,
        )

        await session.execute(
            text("DELETE FROM agent_memory.checkpoints WHERE thread_id = :thread_id"),
            parameters,
        )

        return True
