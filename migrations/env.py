import asyncio

from alembic import context
from sqlalchemy import Connection, pool
from sqlalchemy.ext.asyncio import create_async_engine

from app.core.config import get_settings
from app.database import models  # noqa: F401
from app.database.base import DATABASE_SCHEMA, Base

target_metadata = Base.metadata


def get_database_url() -> str:
    """Return the configured migration database URL."""

    settings = get_settings()

    if settings.database_url is None:
        raise RuntimeError("DATABASE_URL is not configured.")

    return settings.database_url.get_secret_value()


def include_name(
    name: str | None,
    type_: str,
    parent_names: dict,
) -> bool:
    """Limit migration discovery to the application schema."""

    if type_ == "schema":
        return name == DATABASE_SCHEMA

    return True


def run_migrations_offline() -> None:
    """Generate SQL without connecting to PostgreSQL."""

    context.configure(
        url=get_database_url(),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_schemas=True,
        include_name=include_name,
        version_table_schema=DATABASE_SCHEMA,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """Execute migrations using an active connection."""

    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        include_schemas=True,
        include_name=include_name,
        version_table_schema=DATABASE_SCHEMA,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Run database migrations asynchronously."""

    engine = create_async_engine(
        get_database_url(),
        poolclass=pool.NullPool,
        connect_args={
            "connect_timeout": (get_settings().database_connect_timeout),
        },
        echo=False,
        hide_parameters=True,
    )

    try:
        async with engine.connect() as connection:
            await connection.run_sync(do_run_migrations)
    finally:
        await engine.dispose()


def run_migrations_online() -> None:
    """Run migrations against the configured database."""

    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
