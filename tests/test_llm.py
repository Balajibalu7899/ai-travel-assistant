from unittest.mock import patch

from app.agents.llm import create_llm, get_llm
from app.core.config import Settings


def test_create_llm(settings: Settings) -> None:
    """Verify that model settings are passed correctly."""

    with patch("app.agents.llm.ChatGroq") as mock_groq:
        result = create_llm(settings)

        mock_groq.assert_called_once_with(
            model=settings.groq_model,
            api_key=settings.groq_api_key.get_secret_value(),
            temperature=settings.groq_temperature,
            max_tokens=settings.groq_max_tokens,
            timeout=settings.groq_timeout,
            max_retries=settings.groq_max_retries,
            verbose=False,
        )

        assert result is mock_groq.return_value


def test_get_llm_is_cached(settings: Settings) -> None:
    """Verify that the default model instance is reused."""

    get_llm.cache_clear()

    try:
        with (
            patch(
                "app.agents.llm.get_settings",
                return_value=settings,
            ),
            patch("app.agents.llm.create_llm") as mock_factory,
        ):
            first = get_llm()
            second = get_llm()

            assert first is second
            mock_factory.assert_called_once_with(settings)

    finally:
        get_llm.cache_clear()
