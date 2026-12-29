import asyncio
from uuid import UUID

from fastapi import APIRouter, HTTPException, Response, status
from groq import APIStatusError, RateLimitError
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.errors import GraphRecursionError

from app.agents.agent import execute_agent, get_agent
from app.core.auth import AuthenticatedUser
from app.core.config import get_settings
from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
    ConversationHistoryResponse,
    ConversationListResponse,
    ConversationMessage,
    ConversationRenameRequest,
    ConversationRenameResponse,
    ConversationResponse,
)
from app.services.conversation_service import (
    create_conversation_record,
    delete_conversation,
    find_conversation,
    list_conversations,
    rename_conversation,
    update_conversation_metadata,
)

router = APIRouter(
    prefix="/api/v1",
    tags=["Travel Assistant"],
)


@router.post(
    "/conversations",
    response_model=ConversationResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_conversation(
    user_id: AuthenticatedUser,
) -> ConversationResponse:
    """Create a persistent conversation."""

    thread_id = await create_conversation_record(
        user_id=user_id,
    )

    return ConversationResponse(
        thread_id=thread_id,
    )


@router.post(
    "/chat",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
    user_id: AuthenticatedUser,
) -> ChatResponse:
    """Process a travel query within a conversation."""
    conversation = await find_conversation(
        user_id=user_id,
        thread_id=request.thread_id,
    )
    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )
    try:
        async with asyncio.timeout(120):
            result = await execute_agent(
                query=request.query,
                thread_id=request.thread_id,
                user_id=user_id,
            )

    except GraphRecursionError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="The query exceeded the agent execution limit.",
        ) from error

    except TimeoutError as error:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="The assistant took too long to respond.",
        ) from error

    except RateLimitError as error:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=("AI service rate limit reached. Please try again shortly."),
        ) from error

    except APIStatusError as error:
        if error.status_code == 413:
            raise HTTPException(
                status_code=413,
                detail=(
                    "Request exceeds the AI token limit. "
                    "Start a new conversation or shorten your query."
                ),
            ) from error

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The AI service is temporarily unavailable.",
        ) from error

    messages = result.get("messages", [])

    if not messages or not isinstance(messages[-1], AIMessage):
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The assistant did not generate a valid response.",
        )

    final_message = messages[-1]
    answer = str(final_message.text).strip()

    if not answer or final_message.tool_calls:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The assistant did not generate a complete response.",
        )
    await update_conversation_metadata(
        user_id=user_id,
        thread_id=request.thread_id,
        query=request.query,
    )
    return ChatResponse(
        thread_id=request.thread_id,
        answer=answer,
    )


@router.get("/auth/config")
async def auth_config() -> dict[str, str]:
    settings = get_settings()

    return {
        "url": settings.supabase_url,
        "publishable_key": settings.supabase_publishable_key,
    }


@router.get(
    "/conversations",
    response_model=ConversationListResponse,
)
async def get_conversations(
    user_id: AuthenticatedUser,
) -> ConversationListResponse:
    """Retrieve conversations owned by the authenticated user."""

    conversations = await list_conversations(
        user_id=user_id,
    )

    return ConversationListResponse(
        conversations=conversations,
    )


@router.get(
    "/conversations/{thread_id}",
    response_model=ConversationHistoryResponse,
)
async def get_conversation_history(
    thread_id: UUID,
    user_id: AuthenticatedUser,
) -> ConversationHistoryResponse:
    """Retrieve visible messages for an owned conversation."""

    conversation = await find_conversation(
        user_id=user_id,
        thread_id=thread_id,
    )

    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )

    state = await get_agent().aget_state(
        {
            "configurable": {
                "thread_id": f"{user_id}:{thread_id}",
            },
        },
    )

    messages: list[ConversationMessage] = []

    for message in state.values.get("messages", []):
        if isinstance(message, HumanMessage):
            messages.append(
                ConversationMessage(
                    role="user",
                    content=str(message.text),
                )
            )

        elif isinstance(message, AIMessage):
            if message.tool_calls:
                continue

            content = str(message.text).strip()

            if content:
                messages.append(
                    ConversationMessage(
                        role="assistant",
                        content=content,
                    )
                )

    return ConversationHistoryResponse(
        thread_id=thread_id,
        title=conversation.title,
        messages=messages,
    )


@router.patch(
    "/conversations/{thread_id}",
    response_model=ConversationRenameResponse,
)
async def rename_conversation_endpoint(
    thread_id: UUID,
    request: ConversationRenameRequest,
    user_id: AuthenticatedUser,
) -> ConversationRenameResponse:
    """Rename a conversation owned by the authenticated user."""

    renamed = await rename_conversation(
        user_id=user_id,
        thread_id=thread_id,
        title=request.title,
    )

    if not renamed:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )

    return ConversationRenameResponse(
        thread_id=thread_id,
        title=request.title,
    )


@router.delete(
    "/conversations/{thread_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
async def delete_conversation_endpoint(
    thread_id: UUID,
    user_id: AuthenticatedUser,
) -> Response:
    """Delete an owned conversation and its associated memory."""

    deleted = await delete_conversation(
        user_id=user_id,
        thread_id=thread_id,
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )

    return Response(
        status_code=status.HTTP_204_NO_CONTENT,
    )
