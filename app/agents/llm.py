from functools import lru_cache

from langchain_groq import ChatGroq

from app.core.config import Settings, get_settings


def create_llm(settings: Settings) -> ChatGroq:
    """Create a Groq chat model using application settings."""

    return ChatGroq(
        model=settings.groq_model,
        api_key=settings.groq_api_key.get_secret_value(),
        temperature=settings.groq_temperature,
        max_tokens=settings.groq_max_tokens,
        timeout=settings.groq_timeout,
        max_retries=settings.groq_max_retries,
        verbose=False,
    )


@lru_cache(maxsize=1)
def get_llm() -> ChatGroq:
    """Return the cached Groq chat model instance."""

    return create_llm(get_settings())
