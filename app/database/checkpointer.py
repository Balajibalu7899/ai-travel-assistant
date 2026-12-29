from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from psycopg import AsyncConnection
from psycopg.rows import dict_row

from app.core.config import get_settings


@asynccontextmanager
async def checkpoint_scope() -> AsyncIterator[AsyncPostgresSaver]:
    """Manage the PostgreSQL checkpoint connection."""

    settings = get_settings()

    if settings.database_url is None:
        raise RuntimeError("DATABASE_URL is not configured.")

    database_url = settings.database_url.get_secret_value().replace(
        "postgresql+psycopg://", "postgresql://", 1
    )

    async with await AsyncConnection.connect(
        database_url,
        autocommit=True,
        prepare_threshold=None,
        row_factory=dict_row,
        connect_timeout=settings.database_connect_timeout,
    ) as connection:
        await connection.execute("SET search_path TO agent_memory")

        checkpointer = AsyncPostgresSaver(connection)

        await checkpointer.setup()

        yield checkpointer
