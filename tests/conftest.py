import pytest

from app.core.config import Settings


@pytest.fixture
def settings() -> Settings:
    """Return isolated application settings for unit tests."""

    return Settings(
        _env_file=None,
        groq_api_key="gsk_test_key",
        supabase_url="https://example.supabase.co",
        supabase_publishable_key="sb_publishable_test",
        database_url=("postgresql+psycopg://test:test@localhost:5432/test"),
        app_env="testing",
    )
