from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class ChatRequest(BaseModel):
    """Represent an incoming travel query."""

    model_config = ConfigDict(extra="forbid")

    thread_id: UUID

    query: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=8000,
        ),
    ]


class ChatResponse(BaseModel):
    """Represent the assistant's response."""

    thread_id: UUID
    answer: str


class ConversationResponse(BaseModel):
    """Represent a newly created conversation."""

    thread_id: UUID


class HealthResponse(BaseModel):
    """Represent the application health status."""

    status: str = Field(default="healthy")
    version: str


class ConversationSummary(BaseModel):
    """Represent a saved conversation."""

    thread_id: UUID
    title: str
    created_at: datetime
    updated_at: datetime


class ConversationListResponse(BaseModel):
    """Represent the user's saved conversations."""

    conversations: list[ConversationSummary]


class ConversationMessage(BaseModel):
    """Represent a visible conversation message."""

    role: Literal["user", "assistant"]
    content: str


class ConversationHistoryResponse(BaseModel):
    """Represent a conversation and its visible messages."""

    thread_id: UUID
    title: str
    messages: list[ConversationMessage]


class ConversationRenameRequest(BaseModel):
    """Represent a conversation rename request."""

    title: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=200,
        ),
    ]


class ConversationRenameResponse(BaseModel):
    """Represent a successfully renamed conversation."""

    thread_id: UUID
    title: str
