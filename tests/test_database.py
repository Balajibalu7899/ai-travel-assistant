from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from app.core.config import Settings
from app.database.connection import (
    check_database_connection,
    create_database_engine,
    get_engine,
)


def test_create_database_engine(settings: Settings) -> None:
    """Verify the database engine configuration."""

    assert settings.database_url is not None

    with patch(
        "app.database.connection.create_async_engine",
    ) as mock_engine:
        result = create_database_engine(settings)

        mock_engine.assert_called_once_with(
            url=settings.database_url.get_secret_value(),
            pool_size=settings.database_pool_size,
            max_overflow=settings.database_max_overflow,
            pool_timeout=settings.database_pool_timeout,
            pool_recycle=settings.database_pool_recycle,
            pool_pre_ping=True,
            connect_args={
                "connect_timeout": settings.database_connect_timeout,
            },
            echo=False,
            echo_pool=False,
            hide_parameters=True,
        )

        assert result is mock_engine.return_value


def test_missing_database_url(settings: Settings) -> None:
    """Reject missing database configuration."""

    settings_without_database = settings.model_copy(
        update={"database_url": None},
    )

    with pytest.raises(
        RuntimeError,
        match="DATABASE_URL is not configured",
    ):
        create_database_engine(settings_without_database)


def test_get_engine_is_cached(settings: Settings) -> None:
    """Verify engine reuse."""

    get_engine.cache_clear()

    try:
        with (
            patch(
                "app.database.connection.get_settings",
                return_value=settings,
            ),
            patch(
                "app.database.connection.create_database_engine",
            ) as mock_factory,
        ):
            first = get_engine()
            second = get_engine()

            assert first is second
            mock_factory.assert_called_once_with(settings)

    finally:
        get_engine.cache_clear()


@pytest.mark.asyncio
async def test_check_database_connection() -> None:
    """Verify execution of the database health query."""

    connection = AsyncMock()
    engine = MagicMock()

    engine.connect.return_value.__aenter__ = AsyncMock(
        return_value=connection,
    )

    engine.connect.return_value.__aexit__ = AsyncMock(
        return_value=None,
    )

    with patch(
        "app.database.connection.get_engine",
        return_value=engine,
    ):
        await check_database_connection()

    connection.execute.assert_awaited_once()

    statement = connection.execute.await_args.args[0]

    assert str(statement) == "SELECT 1"
