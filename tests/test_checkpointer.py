from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from psycopg.rows import dict_row

from app.core.config import Settings
from app.database.checkpointer import checkpoint_scope


async def test_checkpoint_scope(settings: Settings) -> None:
    """Verify PostgreSQL checkpointer initialization."""

    assert settings.database_url is not None

    connection = MagicMock()
    connection.execute = AsyncMock()
    connection.__aenter__ = AsyncMock(
        return_value=connection,
    )
    connection.__aexit__ = AsyncMock(
        return_value=False,
    )

    with (
        patch(
            "app.database.checkpointer.get_settings",
            return_value=settings,
        ),
        patch(
            "app.database.checkpointer.AsyncConnection.connect",
            new_callable=AsyncMock,
        ) as mock_connect,
        patch(
            "app.database.checkpointer.AsyncPostgresSaver",
        ) as mock_saver,
    ):
        mock_connect.return_value = connection

        saver = mock_saver.return_value
        saver.setup = AsyncMock()

        async with checkpoint_scope() as checkpointer:
            assert checkpointer is saver

            saver.setup.assert_awaited_once()

            connection.execute.assert_awaited_once_with(
                "SET search_path TO agent_memory"
            )

        expected_url = settings.database_url.get_secret_value().replace(
            "postgresql+psycopg://", "postgresql://", 1
        )

        mock_connect.assert_awaited_once_with(
            expected_url,
            autocommit=True,
            prepare_threshold=None,
            row_factory=dict_row,
            connect_timeout=settings.database_connect_timeout,
        )

        mock_saver.assert_called_once_with(connection)

        connection.__aexit__.assert_awaited_once_with(
            None,
            None,
            None,
        )


async def test_missing_database_url(settings: Settings) -> None:
    """Reject missing checkpoint database configuration."""

    invalid_settings = settings.model_copy(
        update={"database_url": None},
    )

    with (
        patch(
            "app.database.checkpointer.get_settings",
            return_value=invalid_settings,
        ),
        patch(
            "app.database.checkpointer.AsyncConnection.connect",
            new_callable=AsyncMock,
        ) as mock_connect,
    ):
        with pytest.raises(
            RuntimeError,
            match="DATABASE_URL is not configured",
        ):
            async with checkpoint_scope():
                pytest.fail("Checkpointer should not initialize.")

        mock_connect.assert_not_awaited()


async def test_checkpoint_setup_failure(
    settings: Settings,
) -> None:
    """Verify cleanup when checkpoint setup fails."""

    connection = MagicMock()
    connection.execute = AsyncMock()
    connection.__aenter__ = AsyncMock(
        return_value=connection,
    )
    connection.__aexit__ = AsyncMock(
        return_value=False,
    )

    with (
        patch(
            "app.database.checkpointer.get_settings",
            return_value=settings,
        ),
        patch(
            "app.database.checkpointer.AsyncConnection.connect",
            new_callable=AsyncMock,
            return_value=connection,
        ),
        patch(
            "app.database.checkpointer.AsyncPostgresSaver",
        ) as mock_saver,
    ):
        mock_saver.return_value.setup = AsyncMock(
            side_effect=RuntimeError("Checkpoint setup failed."),
        )

        with pytest.raises(
            RuntimeError,
            match="Checkpoint setup failed",
        ):
            async with checkpoint_scope():
                pytest.fail("Checkpointer should not initialize.")

        connection.__aexit__.assert_awaited_once()
