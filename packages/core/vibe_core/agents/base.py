"""Base agent class — all specialized agents inherit from this."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from vibe_core.ai import AIRouter


@dataclass
class AgentResult:
    success: bool
    output: dict[str, Any] | None = None
    error: str | None = None
    tokens_used: int = 0
    duration_ms: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)


class BaseAgent(ABC):
    """Abstract base for all agents."""

    def __init__(self, router: AIRouter, max_retries: int = 3):
        self.router = router
        self.max_retries = max_retries
        self.name = self.__class__.__name__.replace("Agent", "")

    @abstractmethod
    async def run(self, task: dict[str, Any]) -> AgentResult:
        """Execute the agent's task. Must be implemented by subclasses."""
        ...

    async def _run_with_retries(self, task: dict[str, Any]) -> AgentResult:
        """Run with automatic retry on failure."""
        import time

        last_error = None
        for attempt in range(self.max_retries):
            try:
                return await self.run(task)
            except Exception as e:
                last_error = str(e)
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
        return AgentResult(success=False, error=last_error)
