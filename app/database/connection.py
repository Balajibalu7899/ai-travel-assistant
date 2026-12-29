from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from functools import lru_cache

from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import Settings, get_settings


def create_database_engine(
    settings: Settings,
) -> AsyncEngine:
    """Create an asynchronous PostgreSQL engine."""

    if settings.database_url is None:
        raise RuntimeError("DATABASE_URL is not configured.")

    return create_async_engine(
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


@lru_cache(maxsize=1)
def get_engine() -> AsyncEngine:
    """Return the cached database engine."""

    return create_database_engine(get_settings())


@lru_cache(maxsize=1)
def get_session_factory() -> async_sessionmaker[AsyncSession]:
    """Return the cached database session factory."""

    return async_sessionmaker(
        bind=get_engine(),
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )


@asynccontextmanager
async def session_scope() -> AsyncIterator[AsyncSession]:
    """Provide a session with automatic transaction management."""

    session_factory = get_session_factory()

    async with session_factory.begin() as session:
        yield session


async def check_database_connection() -> None:
    """Verify that PostgreSQL is reachable."""

    async with get_engine().connect() as connection:
        await connection.execute(text("SELECT 1"))


async def close_database_connection() -> None:
    """Dispose of cached database connections."""

    if get_engine.cache_info().currsize:
        await get_engine().dispose()

    get_session_factory.cache_clear()
    get_engine.cache_clear()
