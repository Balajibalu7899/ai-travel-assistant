from unittest.mock import AsyncMock, patch
from uuid import uuid4

import httpx
import pytest
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from app.core.auth import get_current_user
from app.core.config import Settings


async def test_missing_token() -> None:
    with pytest.raises(HTTPException) as error:
        await get_current_user(None)

    assert error.value.status_code == 401


async def test_invalid_token(settings: Settings) -> None:
    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="invalid-token",
    )

    with (
        patch(
            "app.core.auth.get_settings",
            return_value=settings,
        ),
        patch("app.core.auth.httpx.AsyncClient") as mock_client,
    ):
        client = mock_client.return_value.__aenter__.return_value

        client.get = AsyncMock(
            return_value=httpx.Response(401),
        )

        with pytest.raises(HTTPException) as error:
            await get_current_user(credentials)

    assert error.value.status_code == 401


async def test_valid_token(settings: Settings) -> None:
    user_id = uuid4()

    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="test-access-token",
    )

    with (
        patch(
            "app.core.auth.get_settings",
            return_value=settings,
        ),
        patch("app.core.auth.httpx.AsyncClient") as mock_client,
        patch("app.core.auth.session_scope") as mock_session,
    ):
        client = mock_client.return_value.__aenter__.return_value

        client.get = AsyncMock(
            return_value=httpx.Response(
                200,
                json={
                    "id": str(user_id),
                    "email": "test@example.com",
                    "user_metadata": {
                        "full_name": "Test User",
                    },
                },
            ),
        )

        session = mock_session.return_value.__aenter__.return_value

        session.execute = AsyncMock()

        result = await get_current_user(credentials)

        assert result == user_id

        client.get.assert_awaited_once_with(
            f"{settings.supabase_url}/auth/v1/user",
            headers={
                "apikey": settings.supabase_publishable_key,
                "Authorization": "Bearer test-access-token",
            },
        )

        session.execute.assert_awaited_once()


async def test_authentication_service_unavailable(
    settings: Settings,
) -> None:
    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="test-access-token",
    )

    with (
        patch(
            "app.core.auth.get_settings",
            return_value=settings,
        ),
        patch("app.core.auth.httpx.AsyncClient") as mock_client,
    ):
        client = mock_client.return_value.__aenter__.return_value

        client.get = AsyncMock(
            side_effect=httpx.ConnectError(
                "Connection failed",
            ),
        )

        with pytest.raises(HTTPException) as error:
            await get_current_user(credentials)

    assert error.value.status_code == 503
