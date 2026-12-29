import pytest
from pydantic import ValidationError

from app.core.config import Settings, get_settings


def test_valid_settings(settings: Settings) -> None:
    assert settings.app_name == "TravelAssist AI"
    assert settings.app_version == "0.1.0"
    assert settings.app_env == "testing"

    assert settings.groq_model == "openai/gpt-oss-120b"

    assert settings.groq_api_key.get_secret_value() == "gsk_test_key"

    assert settings.supabase_url == "https://example.supabase.co"

    assert settings.supabase_publishable_key == "sb_publishable_test"


def test_invalid_groq_api_key() -> None:
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            groq_api_key="invalid_key",
            supabase_url="https://example.supabase.co",
            supabase_publishable_key="sb_publishable_test",
        )


def test_invalid_temperature() -> None:
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            groq_api_key="gsk_test_key",
            groq_temperature=3.0,
            supabase_url="https://example.supabase.co",
            supabase_publishable_key="sb_publishable_test",
        )


def test_invalid_environment() -> None:
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            groq_api_key="gsk_test_key",
            app_env="invalid",
            supabase_url="https://example.supabase.co",
            supabase_publishable_key="sb_publishable_test",
        )


def test_secret_values_are_masked(settings: Settings) -> None:
    assert str(settings.groq_api_key) == "**********"
    assert "gsk_test_key" not in repr(settings)


def test_settings_cache(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("GROQ_API_KEY", "gsk_test_key")

    monkeypatch.setenv(
        "SUPABASE_URL",
        "https://example.supabase.co",
    )

    monkeypatch.setenv(
        "SUPABASE_PUBLISHABLE_KEY",
        "sb_publishable_test",
    )

    get_settings.cache_clear()

    try:
        first = get_settings()
        second = get_settings()

        assert first is second

    finally:
        get_settings.cache_clear()
