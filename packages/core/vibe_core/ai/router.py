"""AI task router — routes tasks to Groq or Claude based on task type."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, AsyncIterator

from .claude import ClaudeClient, ClaudeResponse
from .groq import GroqClient, GroqResponse, Message


class ModelProvider(str, Enum):
    GROQ_FAST = "groq_fast"     # Groq 8B — fast extraction, classification
    GROQ_STRONG = "groq_strong"  # Groq 70B — complex reasoning, bulk scoring
    CLAUDE_SONNET = "claude_sonnet"  # Claude Sonnet — emails, deep research


@dataclass
class TaskType:
    """Task classification for routing."""

    name: str
    description: str
    recommended_provider: ModelProvider
    max_tokens: int = 4096
    temperature: float = 0.3


TASK_ROUTING: dict[str, TaskType] = {
    # ── Fast, high-volume tasks → Groq 8B ─────────────────────────────────
    "classify_lead": TaskType(
        "classify_lead", "Classify lead against ICP", ModelProvider.GROQ_FAST, temperature=0.1
    ),
    "extract_entities": TaskType(
        "extract_entities", "Extract named entities from text", ModelProvider.GROQ_FAST, temperature=0.1
    ),
    "route_channel": TaskType(
        "route_channel", "Route query to appropriate discovery channel", ModelProvider.GROQ_FAST, temperature=0.1
    ),
    "validate_email": TaskType(
        "validate_email", "Validate email format/pattern", ModelProvider.GROQ_FAST, temperature=0.0
    ),
    "detect_signal": TaskType(
        "detect_signal", "Detect buying signals in text", ModelProvider.GROQ_FAST, temperature=0.1
    ),
    # ── Heavy reasoning, lower volume → Groq 70B ──────────────────────────
    "score_lead": TaskType(
        "score_lead", "Score lead warmth/composite score", ModelProvider.GROQ_STRONG, max_tokens=1024, temperature=0.2
    ),
    "score_batch": TaskType(
        "score_batch", "Bulk score leads (up to 100 at once)", ModelProvider.GROQ_STRONG, max_tokens=8192, temperature=0.1
    ),
    "synthesize_research": TaskType(
        "synthesize_research", "Synthesize multi-source research", ModelProvider.GROQ_STRONG, max_tokens=4096, temperature=0.3
    ),
    "interpret_query": TaskType(
        "interpret_query", "Parse natural language query into structured filters", ModelProvider.GROQ_STRONG, temperature=0.2
    ),
    # ── Quality work → Claude Sonnet ───────────────────────────────────────
    "generate_email": TaskType(
        "generate_email", "Generate personalized email", ModelProvider.CLAUDE_SONNET, max_tokens=2048, temperature=0.7
    ),
    "generate_email_variants": TaskType(
        "generate_email_variants", "Generate A/B/C variants of email", ModelProvider.CLAUDE_SONNET, max_tokens=4096, temperature=0.7
    ),
    "generate_linkedin": TaskType(
        "generate_linkedin", "Generate LinkedIn message", ModelProvider.CLAUDE_SONNET, max_tokens=1024, temperature=0.7
    ),
    "generate_sms": TaskType(
        "generate_sms", "Generate SMS message", ModelProvider.CLAUDE_SONNET, max_tokens=256, temperature=0.5
    ),
    "deep_research": TaskType(
        "deep_research", "Deep research on a specific lead/company", ModelProvider.CLAUDE_SONNET, max_tokens=4096, temperature=0.5
    ),
    "quality_review": TaskType(
        "quality_review", "Review and score generated content", ModelProvider.CLAUDE_SONNET, max_tokens=1024, temperature=0.2
    ),
    "icp_refinement": TaskType(
        "icp_refinement", "Refine ICP based on campaign outcomes", ModelProvider.CLAUDE_SONNET, max_tokens=2048, temperature=0.4
    ),
    "style_training": TaskType(
        "style_training", "Train style profile from email samples", ModelProvider.CLAUDE_SONNET, max_tokens=2048, temperature=0.3
    ),
}


class AIRouter:
    """
    Central AI routing engine.
    Routes tasks to Groq (fast/cheap) or Claude (quality) based on task type.
    """

    def __init__(
        self,
        groq_api_key: str | None = None,
        anthropic_api_key: str | None = None,
    ):
        self.groq = GroqClient(api_key=groq_api_key)
        self.claude = ClaudeClient(api_key=anthropic_api_key)

    def route(self, task_type: str) -> ModelProvider:
        """Determine which model to use for a task."""
        task = TASK_ROUTING.get(task_type)
        if task:
            return task.recommended_provider
        # Default: fast for simple tasks, strong for complex
        return ModelProvider.GROQ_STRONG

    async def complete(
        self,
        task_type: str,
        messages: list[Message | dict],
        **kwargs,
    ) -> GroqResponse | ClaudeResponse:
        """Route and execute a task to the appropriate model."""
        provider = self.route(task_type)
        task = TASK_ROUTING.get(task_type)

        if provider == ModelProvider.GROQ_STRONG:
            return await self.groq.complete(
                messages,
                model=kwargs.pop("model", None),
                temperature=kwargs.pop("temperature", task.temperature if task else 0.3),
                max_tokens=kwargs.pop("max_tokens", task.max_tokens if task else 4096),
                **kwargs,
            )
        elif provider == ModelProvider.GROQ_FAST:
            return await self.groq.complete(
                messages,
                model=self.groq.fast_model,
                temperature=kwargs.pop("temperature", task.temperature if task else 0.1),
                max_tokens=kwargs.pop("max_tokens", task.max_tokens if task else 1024),
                **kwargs,
            )
        else:  # CLAUDE_SONNET
            return await self.claude.complete(
                messages,
                model=kwargs.pop("model", None),
                system=kwargs.pop("system", None),
                temperature=kwargs.pop("temperature", task.temperature if task else 0.7),
                max_tokens=kwargs.pop("max_tokens", task.max_tokens if task else 2048),
                **kwargs,
            )

    async def stream(
        self,
        task_type: str,
        messages: list[Message | dict],
        **kwargs,
    ) -> AsyncIterator[str]:
        """Stream a task response from the appropriate model."""
        provider = self.route(task_type)
        task = TASK_ROUTING.get(task_type)

        if provider == ModelProvider.GROQ_STRONG:
            stream = await self.groq.complete(
                messages,
                model=kwargs.pop("model", None),
                temperature=kwargs.pop("temperature", task.temperature if task else 0.3),
                max_tokens=kwargs.pop("max_tokens", task.max_tokens if task else 4096),
                stream=True,
            )
        elif provider == ModelProvider.GROQ_FAST:
            stream = await self.groq.complete(
                messages,
                model=self.groq.fast_model,
                temperature=kwargs.pop("temperature", task.temperature if task else 0.1),
                max_tokens=kwargs.pop("max_tokens", task.max_tokens if task else 1024),
                stream=True,
            )
        else:
            stream = await self.claude.complete(
                messages,
                model=kwargs.pop("model", None),
                system=kwargs.pop("system", None),
                temperature=kwargs.pop("temperature", task.temperature if task else 0.7),
                max_tokens=kwargs.pop("max_tokens", task.max_tokens if task else 2048),
                stream=True,
            )

        async for chunk in stream:  # type: ignore[union-attr]
            yield chunk

    async def score_batch(
        self,
        items: list[dict],
        scoring_prompt: str,
    ) -> list[dict]:
        """Score a batch of leads via Groq 70B."""
        return await self.groq.score_batch(items, "", scoring_prompt)
