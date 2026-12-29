from typing import Any
from uuid import UUID

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.base import BaseCheckpointSaver

from app.agents.context import AgentContext
from app.agents.llm import get_llm
from app.agents.prompts import SYSTEM_PROMPT
from app.agents.tools import TRAVEL_TOOLS
from app.core.config import get_settings

_agent = None


def initialize_agent(
    checkpointer: BaseCheckpointSaver,
) -> None:
    """Initialize the agent with persistent memory."""

    global _agent

    _agent = create_agent(
        model=get_llm(),
        tools=TRAVEL_TOOLS,
        system_prompt=SYSTEM_PROMPT,
        context_schema=AgentContext,
        checkpointer=checkpointer,
        debug=False,
    )


def get_agent():
    """Return the initialized travel agent."""

    if _agent is None:
        raise RuntimeError("Travel agent is not initialized.")

    return _agent


def reset_agent() -> None:
    """Release the application agent reference."""

    global _agent

    _agent = None


async def execute_agent(
    query: str,
    thread_id: UUID,
    user_id: UUID,
) -> dict[str, Any]:
    """Execute a travel query using persistent memory."""

    query = query.strip()

    if not query:
        raise ValueError("Query cannot be empty.")

    if len(query) > 8000:
        raise ValueError("Query exceeds the maximum allowed length.")

    settings = get_settings()

    return await get_agent().ainvoke(
        {
            "messages": [
                HumanMessage(content=query),
            ],
        },
        config={
            "configurable": {
                "thread_id": f"{user_id}:{thread_id}",
            },
            "recursion_limit": settings.agent_recursion_limit,
        },
        context=AgentContext(
            user_id=user_id,
        ),
    )
