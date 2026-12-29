from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Centralized application configuration."""

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="forbid",
        env_ignore_empty=True,
        frozen=True,
        hide_input_in_errors=True,
    )

    # Application
    app_name: str = "TravelAssist AI"
    app_version: str = "0.1.0"
    app_env: Literal[
        "development",
        "testing",
        "production",
    ] = "development"
    app_debug: bool = False

    # Groq
    groq_api_key: SecretStr
    groq_model: str = "openai/gpt-oss-120b"

    groq_temperature: float = Field(
        default=0.1,
        ge=0.0,
        le=2.0,
    )

    groq_max_tokens: int = Field(
        default=2048,
        gt=0,
    )

    groq_timeout: float = Field(
        default=60.0,
        gt=0,
    )

    groq_max_retries: int = Field(
        default=2,
        ge=0,
        le=5,
    )

    # Database
    database_url: SecretStr | None = None
    database_pool_size: int = Field(
        default=3,
        ge=1,
        le=20,
    )

    database_max_overflow: int = Field(
        default=2,
        ge=0,
        le=20,
    )

    database_pool_timeout: float = Field(
        default=30.0,
        gt=0,
    )
    database_pool_recycle: int = Field(
        default=1800,
        gt=0,
    )

    database_connect_timeout: int = Field(
        default=10,
        gt=0,
    )

    # External APIs
    http_timeout: float = Field(
        default=15.0,
        gt=0,
    )

    # Agent
    agent_recursion_limit: int = Field(
        default=25,
        ge=1,
        le=100,
    )
    # Development user
    supabase_url: str
    supabase_publishable_key: str

    @field_validator("groq_api_key")
    @classmethod
    def validate_groq_api_key(
        cls,
        value: SecretStr,
    ) -> SecretStr:
        """Reject empty credentials and configuration placeholders."""

        api_key = value.get_secret_value().strip()

        if not api_key.startswith("gsk_") or len(api_key) <= 4:
            raise ValueError("A valid Groq API key is required.")

        return SecretStr(api_key)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached application settings instance."""

    return Settings()
