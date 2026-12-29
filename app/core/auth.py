from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated
from uuid import UUID

import httpx
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import or_
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import IntegrityError

from app.core.config import get_settings
from app.database.connection import session_scope
from app.database.models import User

bearer_scheme = HTTPBearer(auto_error=False)

_auth_client: httpx.AsyncClient | None = None


@asynccontextmanager
async def auth_client_scope() -> AsyncIterator[None]:
    """Manage the shared authentication HTTP client."""

    global _auth_client

    settings = get_settings()

    async with httpx.AsyncClient(
        timeout=settings.http_timeout,
        limits=httpx.Limits(
            max_connections=20,
            max_keepalive_connections=10,
            keepalive_expiry=60.0,
        ),
    ) as client:
        _auth_client = client

        try:
            yield

        finally:
            _auth_client = None


async def fetch_authenticated_user(
    access_token: str,
) -> httpx.Response:
    """Retrieve the authenticated Supabase user."""

    settings = get_settings()

    url = f"{settings.supabase_url.rstrip('/')}/auth/v1/user"

    headers = {
        "apikey": settings.supabase_publishable_key,
        "Authorization": f"Bearer {access_token}",
    }

    if _auth_client is not None:
        return await _auth_client.get(
            url,
            headers=headers,
        )

    # Support standalone calls and tests without an
    # initialized application lifespan.

    async with httpx.AsyncClient(
        timeout=settings.http_timeout,
    ) as client:
        return await client.get(
            url,
            headers=headers,
        )


async def get_current_user(
    credentials: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(bearer_scheme),
    ],
) -> UUID:
    """Validate an access token and return the authenticated user ID."""

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required.",
        )

    try:
        response = await fetch_authenticated_user(
            credentials.credentials,
        )

    except httpx.HTTPError as error:
        raise HTTPException(
            status_code=503,
            detail="Authentication service unavailable.",
        ) from error

    if response.status_code in (401, 403):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired session.",
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=503,
            detail="Authentication service unavailable.",
        )

    try:
        data = response.json()

        user_id = UUID(data["id"])

        email = data["email"]

    except (KeyError, ValueError, TypeError) as error:
        raise HTTPException(
            status_code=401,
            detail="Invalid user identity.",
        ) from error

    if not isinstance(email, str) or not email or len(email) > 255:
        raise HTTPException(
            status_code=400,
            detail="A valid email address is required.",
        )

    metadata = data.get("user_metadata") or {}

    if not isinstance(metadata, dict):
        metadata = {}

    full_name = str(metadata.get("full_name") or email.split("@")[0]).strip()[:150]

    statement = insert(User).values(
        id=user_id,
        email=email,
        full_name=full_name,
    )

    statement = statement.on_conflict_do_update(
        index_elements=["id"],
        set_={
            "email": email,
            "full_name": full_name,
        },
        where=or_(
            User.email.is_distinct_from(email),
            User.full_name.is_distinct_from(full_name),
        ),
    )

    try:
        async with session_scope() as session:
            await session.execute(statement)

    except IntegrityError as error:
        raise HTTPException(
            status_code=409,
            detail="Unable to synchronize the user profile.",
        ) from error

    return user_id


AuthenticatedUser = Annotated[
    UUID,
    Depends(get_current_user),
]
