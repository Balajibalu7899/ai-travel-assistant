from datetime import UTC, datetime
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
    ToolMessage,
)

from app.core.auth import get_current_user
from app.core.config import Settings
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def authenticated_user():
    """Provide an authenticated user without external requests."""

    user_id = uuid4()

    app.dependency_overrides[get_current_user] = lambda: user_id

    try:
        yield user_id
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def conversation_record(authenticated_user: UUID):
    """Provide a persistent conversation record."""

    timestamp = datetime.now(UTC)

    return SimpleNamespace(
        id=uuid4(),
        user_id=authenticated_user,
        title="Singapore trip",
        created_at=timestamp,
        updated_at=timestamp,
    )


@pytest.fixture
def mock_conversation_service(conversation_record):
    """Mock conversation persistence and ownership checks."""

    async def find_owned_conversation(
        user_id: UUID,
        thread_id: UUID,
    ):
        if (
            user_id == conversation_record.user_id
            and thread_id == conversation_record.id
        ):
            return conversation_record

        return None

    with (
        patch(
            "app.api.routes.create_conversation_record",
            new_callable=AsyncMock,
            return_value=conversation_record.id,
        ) as mock_create,
        patch(
            "app.api.routes.find_conversation",
            new_callable=AsyncMock,
            side_effect=find_owned_conversation,
        ) as mock_find,
        patch(
            "app.api.routes.update_conversation_metadata",
            new_callable=AsyncMock,
        ) as mock_update,
        patch(
            "app.api.routes.list_conversations",
            new_callable=AsyncMock,
            return_value=[],
        ) as mock_list,
    ):
        yield SimpleNamespace(
            create=mock_create,
            find=mock_find,
            update=mock_update,
            list=mock_list,
        )


def test_health_check() -> None:
    """Verify the application health endpoint."""

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_conversation(
    authenticated_user: UUID,
    conversation_record,
    mock_conversation_service,
) -> None:
    """Create a persistent conversation for the user."""

    response = client.post("/api/v1/conversations")

    assert response.status_code == 201

    assert response.json() == {
        "thread_id": str(conversation_record.id),
    }

    mock_conversation_service.create.assert_awaited_once_with(
        user_id=authenticated_user,
    )


def test_chat_endpoint(
    authenticated_user: UUID,
    conversation_record,
    mock_conversation_service,
) -> None:
    """Execute a query against an owned conversation."""

    query = "Plan a Singapore trip."

    with patch(
        "app.api.routes.execute_agent",
        new_callable=AsyncMock,
    ) as mock_agent:
        mock_agent.return_value = {
            "messages": [
                AIMessage(content="Here is your Singapore itinerary."),
            ],
        }

        response = client.post(
            "/api/v1/chat",
            json={
                "thread_id": str(conversation_record.id),
                "query": query,
            },
        )

        mock_agent.assert_awaited_once_with(
            query=query,
            thread_id=conversation_record.id,
            user_id=authenticated_user,
        )

    assert response.status_code == 200

    assert response.json() == {
        "thread_id": str(conversation_record.id),
        "answer": "Here is your Singapore itinerary.",
    }

    mock_conversation_service.find.assert_awaited_once_with(
        user_id=authenticated_user,
        thread_id=conversation_record.id,
    )

    mock_conversation_service.update.assert_awaited_once_with(
        user_id=authenticated_user,
        thread_id=conversation_record.id,
        query=query,
    )


def test_chat_rejects_empty_query(
    conversation_record,
    mock_conversation_service,
) -> None:
    """Reject blank queries."""

    response = client.post(
        "/api/v1/chat",
        json={
            "thread_id": str(conversation_record.id),
            "query": "   ",
        },
    )

    assert response.status_code == 422


def test_chat_rejects_invalid_thread_id() -> None:
    """Reject invalid conversation identifiers."""

    response = client.post(
        "/api/v1/chat",
        json={
            "thread_id": "invalid-uuid",
            "query": "Plan a trip.",
        },
    )

    assert response.status_code == 422


def test_chat_rejects_empty_agent_response(
    conversation_record,
    mock_conversation_service,
) -> None:
    """Handle an invalid agent response."""

    with patch(
        "app.api.routes.execute_agent",
        new_callable=AsyncMock,
        return_value={"messages": []},
    ):
        response = client.post(
            "/api/v1/chat",
            json={
                "thread_id": str(conversation_record.id),
                "query": "Plan a trip.",
            },
        )

    assert response.status_code == 502

    mock_conversation_service.update.assert_not_awaited()


def test_frontend_page() -> None:
    """Verify the main application page."""

    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "TravelAssist AI" in response.text


def test_static_assets() -> None:
    """Verify chat frontend assets."""

    for filename in ("style.css", "script.js"):
        response = client.get(f"/static/{filename}")

        assert response.status_code == 200


def test_unauthenticated_conversation(
    mock_conversation_service,
) -> None:
    """Reject unauthenticated conversation creation."""

    app.dependency_overrides.pop(get_current_user, None)

    response = client.post("/api/v1/conversations")

    assert response.status_code == 401

    mock_conversation_service.create.assert_not_awaited()


def test_unauthenticated_chat(
    mock_conversation_service,
) -> None:
    """Reject unauthenticated chat requests."""

    app.dependency_overrides.pop(get_current_user, None)

    response = client.post(
        "/api/v1/chat",
        json={
            "thread_id": str(uuid4()),
            "query": "Plan a trip.",
        },
    )

    assert response.status_code == 401

    mock_conversation_service.find.assert_not_awaited()


def test_conversation_ownership(
    conversation_record,
    mock_conversation_service,
) -> None:
    """Reject chat access by another authenticated user."""

    another_user = uuid4()

    app.dependency_overrides[get_current_user] = lambda: another_user

    with patch(
        "app.api.routes.execute_agent",
        new_callable=AsyncMock,
    ) as mock_agent:
        response = client.post(
            "/api/v1/chat",
            json={
                "thread_id": str(conversation_record.id),
                "query": "Show conversation details.",
            },
        )

        mock_agent.assert_not_awaited()

    assert response.status_code == 404

    mock_conversation_service.find.assert_awaited_once_with(
        user_id=another_user,
        thread_id=conversation_record.id,
    )

    mock_conversation_service.update.assert_not_awaited()


def test_unknown_conversation(
    mock_conversation_service,
) -> None:
    """Reject unknown conversation identifiers."""

    with patch(
        "app.api.routes.execute_agent",
        new_callable=AsyncMock,
    ) as mock_agent:
        response = client.post(
            "/api/v1/chat",
            json={
                "thread_id": str(uuid4()),
                "query": "Plan a trip.",
            },
        )

        mock_agent.assert_not_awaited()

    assert response.status_code == 404


def test_auth_page() -> None:
    """Verify the authentication page."""

    response = client.get("/auth")

    assert response.status_code == 200
    assert "Welcome back" in response.text


def test_public_auth_configuration(
    settings: Settings,
) -> None:
    """Expose only the required public authentication settings."""

    app.dependency_overrides.pop(get_current_user, None)

    with patch(
        "app.api.routes.get_settings",
        return_value=settings,
    ):
        response = client.get("/api/v1/auth/config")

    assert response.status_code == 200

    assert response.json() == {
        "url": settings.supabase_url,
        "publishable_key": settings.supabase_publishable_key,
    }


def test_authentication_static_assets() -> None:
    """Verify authentication frontend assets."""

    for filename in ("auth.css", "auth.js", "session.js"):
        response = client.get(f"/static/{filename}")

        assert response.status_code == 200


def test_list_conversations(
    authenticated_user: UUID,
    conversation_record,
    mock_conversation_service,
) -> None:
    """Retrieve conversation summaries for the current user."""

    mock_conversation_service.list.return_value = [
        {
            "thread_id": conversation_record.id,
            "title": conversation_record.title,
            "created_at": conversation_record.created_at,
            "updated_at": conversation_record.updated_at,
        },
    ]

    response = client.get("/api/v1/conversations")

    assert response.status_code == 200

    conversations = response.json()["conversations"]

    assert len(conversations) == 1

    assert conversations[0]["thread_id"] == str(conversation_record.id)

    assert conversations[0]["title"] == "Singapore trip"
    assert "created_at" in conversations[0]
    assert "updated_at" in conversations[0]

    mock_conversation_service.list.assert_awaited_once_with(
        user_id=authenticated_user,
    )


def test_list_empty_conversations(
    mock_conversation_service,
) -> None:
    """Return an empty history for new users."""

    response = client.get("/api/v1/conversations")

    assert response.status_code == 200
    assert response.json() == {"conversations": []}


def test_conversation_history(
    authenticated_user: UUID,
    conversation_record,
    mock_conversation_service,
) -> None:
    """Retrieve visible messages and exclude internal messages."""

    state = SimpleNamespace(
        values={
            "messages": [
                SystemMessage(
                    content="Internal system instructions.",
                ),
                HumanMessage(
                    content="Plan a Singapore trip.",
                ),
                AIMessage(
                    content="",
                    tool_calls=[
                        {
                            "name": "search_destinations",
                            "args": {"query": "Singapore"},
                            "id": "call_1",
                        },
                    ],
                ),
                ToolMessage(
                    content="Internal destination data.",
                    tool_call_id="call_1",
                ),
                AIMessage(content=""),
                AIMessage(
                    content="Here is your Singapore itinerary.",
                ),
            ],
        },
    )

    with patch("app.api.routes.get_agent") as mock_agent:
        mock_agent.return_value.aget_state = AsyncMock(
            return_value=state,
        )

        response = client.get(f"/api/v1/conversations/{conversation_record.id}")

        state_reader = mock_agent.return_value.aget_state

        state_reader.assert_awaited_once_with(
            {
                "configurable": {
                    "thread_id": (f"{authenticated_user}:{conversation_record.id}"),
                },
            },
        )

    assert response.status_code == 200

    assert response.json() == {
        "thread_id": str(conversation_record.id),
        "title": "Singapore trip",
        "messages": [
            {
                "role": "user",
                "content": "Plan a Singapore trip.",
            },
            {
                "role": "assistant",
                "content": "Here is your Singapore itinerary.",
            },
        ],
    }


def test_conversation_history_ownership(
    conversation_record,
    mock_conversation_service,
) -> None:
    """Reject access to another user's conversation history."""

    another_user = uuid4()

    app.dependency_overrides[get_current_user] = lambda: another_user

    with patch("app.api.routes.get_agent") as mock_agent:
        response = client.get(f"/api/v1/conversations/{conversation_record.id}")

        mock_agent.assert_not_called()

    assert response.status_code == 404

    mock_conversation_service.find.assert_awaited_once_with(
        user_id=another_user,
        thread_id=conversation_record.id,
    )


def test_unauthenticated_conversation_list(
    mock_conversation_service,
) -> None:
    """Reject unauthenticated conversation listing."""

    app.dependency_overrides.pop(get_current_user, None)

    response = client.get("/api/v1/conversations")

    assert response.status_code == 401

    mock_conversation_service.list.assert_not_awaited()


def test_unauthenticated_conversation_history(
    mock_conversation_service,
) -> None:
    """Reject unauthenticated history requests."""

    app.dependency_overrides.pop(get_current_user, None)

    response = client.get(f"/api/v1/conversations/{uuid4()}")

    assert response.status_code == 401

    mock_conversation_service.find.assert_not_awaited()


def test_rename_conversation(
    authenticated_user: UUID,
    conversation_record,
) -> None:
    """Rename an authenticated user's conversation."""

    title = "Singapore Family Vacation"

    with patch(
        "app.api.routes.rename_conversation",
        new_callable=AsyncMock,
        return_value=True,
    ) as mock_rename:
        response = client.patch(
            f"/api/v1/conversations/{conversation_record.id}",
            json={"title": title},
        )

        mock_rename.assert_awaited_once_with(
            user_id=authenticated_user,
            thread_id=conversation_record.id,
            title=title,
        )

    assert response.status_code == 200

    assert response.json() == {
        "thread_id": str(conversation_record.id),
        "title": title,
    }


def test_rename_strips_whitespace(
    authenticated_user: UUID,
    conversation_record,
) -> None:
    """Normalize conversation titles before service execution."""

    with patch(
        "app.api.routes.rename_conversation",
        new_callable=AsyncMock,
        return_value=True,
    ) as mock_rename:
        response = client.patch(
            f"/api/v1/conversations/{conversation_record.id}",
            json={"title": "  Singapore Vacation  "},
        )

        mock_rename.assert_awaited_once_with(
            user_id=authenticated_user,
            thread_id=conversation_record.id,
            title="Singapore Vacation",
        )

    assert response.status_code == 200
    assert response.json()["title"] == "Singapore Vacation"


@pytest.mark.parametrize(
    "title",
    [
        "",
        "   ",
        "a" * 201,
    ],
)
def test_rename_rejects_invalid_title(
    conversation_record,
    title: str,
) -> None:
    """Reject invalid titles before calling the service."""

    with patch(
        "app.api.routes.rename_conversation",
        new_callable=AsyncMock,
    ) as mock_rename:
        response = client.patch(
            f"/api/v1/conversations/{conversation_record.id}",
            json={"title": title},
        )

        mock_rename.assert_not_awaited()

    assert response.status_code == 422


def test_rename_conversation_ownership(
    conversation_record,
) -> None:
    """Reject renaming another user's conversation."""

    another_user = uuid4()

    app.dependency_overrides[get_current_user] = lambda: another_user

    with patch(
        "app.api.routes.rename_conversation",
        new_callable=AsyncMock,
        return_value=False,
    ) as mock_rename:
        response = client.patch(
            f"/api/v1/conversations/{conversation_record.id}",
            json={"title": "Unauthorized rename"},
        )

        mock_rename.assert_awaited_once_with(
            user_id=another_user,
            thread_id=conversation_record.id,
            title="Unauthorized rename",
        )

    assert response.status_code == 404


def test_unauthenticated_rename(
    conversation_record,
) -> None:
    """Reject unauthenticated rename requests."""

    app.dependency_overrides.pop(get_current_user, None)

    with patch(
        "app.api.routes.rename_conversation",
        new_callable=AsyncMock,
    ) as mock_rename:
        response = client.patch(
            f"/api/v1/conversations/{conversation_record.id}",
            json={"title": "Updated title"},
        )

        mock_rename.assert_not_awaited()

    assert response.status_code == 401


def test_delete_conversation(
    authenticated_user: UUID,
    conversation_record,
) -> None:
    """Delete an authenticated user's conversation."""

    with patch(
        "app.api.routes.delete_conversation",
        new_callable=AsyncMock,
        return_value=True,
    ) as mock_delete:
        response = client.delete(f"/api/v1/conversations/{conversation_record.id}")

        mock_delete.assert_awaited_once_with(
            user_id=authenticated_user,
            thread_id=conversation_record.id,
        )

    assert response.status_code == 204
    assert response.content == b""


def test_delete_conversation_ownership(
    conversation_record,
) -> None:
    """Reject deleting another user's conversation."""

    another_user = uuid4()

    app.dependency_overrides[get_current_user] = lambda: another_user

    with patch(
        "app.api.routes.delete_conversation",
        new_callable=AsyncMock,
        return_value=False,
    ) as mock_delete:
        response = client.delete(f"/api/v1/conversations/{conversation_record.id}")

        mock_delete.assert_awaited_once_with(
            user_id=another_user,
            thread_id=conversation_record.id,
        )

    assert response.status_code == 404


def test_unauthenticated_delete(
    conversation_record,
) -> None:
    """Reject unauthenticated deletion requests."""

    app.dependency_overrides.pop(get_current_user, None)

    with patch(
        "app.api.routes.delete_conversation",
        new_callable=AsyncMock,
    ) as mock_delete:
        response = client.delete(f"/api/v1/conversations/{conversation_record.id}")

        mock_delete.assert_not_awaited()

    assert response.status_code == 401
