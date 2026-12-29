from unittest.mock import AsyncMock, MagicMock, patch
from uuid import uuid4

import pytest
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

from app.agents.agent import (
    execute_agent,
    get_agent,
    initialize_agent,
    reset_agent,
)
from app.agents.context import AgentContext
from app.agents.prompts import SYSTEM_PROMPT
from app.agents.tools import TRAVEL_TOOLS
from app.core.config import Settings


@pytest.fixture(autouse=True)
def isolated_agent():
    """Reset agent state before and after every test."""

    reset_agent()

    try:
        yield
    finally:
        reset_agent()


def test_initialize_agent() -> None:
    """Verify persistent agent configuration."""

    checkpointer = MagicMock(spec=AsyncPostgresSaver)

    with (
        patch("app.agents.agent.get_llm") as mock_llm,
        patch("app.agents.agent.create_agent") as mock_create,
    ):
        initialize_agent(checkpointer)

        mock_create.assert_called_once_with(
            model=mock_llm.return_value,
            tools=TRAVEL_TOOLS,
            system_prompt=SYSTEM_PROMPT,
            context_schema=AgentContext,
            checkpointer=checkpointer,
            debug=False,
        )

        assert get_agent() is mock_create.return_value


def test_uninitialized_agent() -> None:
    """Reject access before initialization."""

    with pytest.raises(
        RuntimeError,
        match="Travel agent is not initialized",
    ):
        get_agent()


def test_reset_agent() -> None:
    """Verify agent lifecycle cleanup."""

    checkpointer = MagicMock(spec=AsyncPostgresSaver)

    with (
        patch("app.agents.agent.get_llm"),
        patch("app.agents.agent.create_agent"),
    ):
        initialize_agent(checkpointer)

        reset_agent()

        with pytest.raises(RuntimeError):
            get_agent()


async def test_execute_agent(settings: Settings) -> None:
    """Verify authenticated execution and thread namespacing."""

    thread_id = uuid4()
    user_id = uuid4()

    with (
        patch(
            "app.agents.agent.get_settings",
            return_value=settings,
        ),
        patch("app.agents.agent.get_agent") as mock_agent,
    ):
        instance = mock_agent.return_value

        instance.ainvoke = AsyncMock(
            return_value={"messages": []},
        )

        result = await execute_agent(
            query="  Plan a Singapore trip.  ",
            thread_id=thread_id,
            user_id=user_id,
        )

        assert result == {"messages": []}

        instance.ainvoke.assert_awaited_once()

        arguments = instance.ainvoke.await_args

        message = arguments.args[0]["messages"][0]
        config = arguments.kwargs["config"]
        context = arguments.kwargs["context"]

        assert isinstance(message, HumanMessage)
        assert message.content == "Plan a Singapore trip."

        assert config["configurable"]["thread_id"] == (f"{user_id}:{thread_id}")

        assert config["recursion_limit"] == settings.agent_recursion_limit

        assert isinstance(context, AgentContext)
        assert context.user_id == user_id


async def test_empty_query() -> None:
    """Reject blank queries."""

    with pytest.raises(
        ValueError,
        match="cannot be empty",
    ):
        await execute_agent(
            query="   ",
            thread_id=uuid4(),
            user_id=uuid4(),
        )


async def test_query_length_limit() -> None:
    """Reject oversized queries."""

    with pytest.raises(
        ValueError,
        match="maximum allowed length",
    ):
        await execute_agent(
            query="a" * 8001,
            thread_id=uuid4(),
            user_id=uuid4(),
        )
