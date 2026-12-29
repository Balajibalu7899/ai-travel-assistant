from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class AgentContext:
    """Trusted application context for agent execution."""

    user_id: UUID
