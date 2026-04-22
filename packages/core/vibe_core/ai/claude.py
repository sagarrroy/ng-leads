"""Claude API client via Anthropic SDK."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, AsyncIterator

from anthropic import Anthropic, NOT_GIVEN, NotGiven
from anthropic.lib.streaming import MessageStreamEvent
from pydantic import BaseModel

from ..config import settings


class ClaudeResponse(BaseModel):
    id: str
    model: str
    content: str
    stop_reason: str
    usage: dict[str, int]


@dataclass
class Message:
    role: str
    content: str


class ClaudeClient:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or settings.anthropic_api_key
        if not self.api_key:
            raise RuntimeError("ANTHROPIC_API_KEY is not set")
        self.client = Anthropic(api_key=self.api_key)
        self.default_model = "claude-sonnet-4-20250514"

    async def complete(
        self,
        messages: list[Message | dict],
        model: str | None = None,
        system: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
        stream: bool = False,
    ) -> ClaudeResponse | AsyncIterator[str]:
        """
        Send a completion request to Claude.

        Args:
            messages: List of messages
            model: Model name (defaults to claude-sonnet-4-20250514)
            system: System prompt
            temperature: Sampling temperature
            max_tokens: Max tokens to generate
            stream: Whether to stream the response
        """
        # Normalize messages
        normalized = []
        for m in messages:
            if isinstance(m, Message):
                normalized.append({"role": m.role, "content": m.content})
            elif isinstance(m, dict):
                normalized.append(m)
            else:
                normalized.append({"role": "user", "content": str(m)})

        # Build content blocks
        content_blocks: list[dict[str, Any]] = []
        for m in normalized:
            role = m["role"]
            if role == "system":
                system = (system or "") + "\n" + m["content"]
            else:
                if isinstance(m["content"], str):
                    content_blocks.append({"type": "text", "text": m["content"]})
                elif isinstance(m["content"], list):
                    for block in m["content"]:
                        content_blocks.append(block)

        extra_kwargs: dict[str, Any] = {}
        if stream:
            extra_kwargs["stream"] = True

        model = model or self.default_model
        system_param: str | NotGiven = system if system else NOT_GIVEN

        if stream:
            return self._stream(content_blocks, model, system_param, temperature, max_tokens, extra_kwargs)

        response = self.client.messages.create(
            model=model,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": content_blocks}],  # type: ignore[arg-type]
            system=system_param if system_param != NOT_GIVEN else None,
            temperature=temperature,
            **extra_kwargs,
        )

        text = "".join(
            block.text for block in response.content if block.type == "text"
        )
        return ClaudeResponse(
            id=response.id,
            model=response.model,
            content=text,
            stop_reason=response.stop_reason or "end_turn",
            usage={
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens,
            },
        )

    def _stream(
        self,
        content_blocks: list[dict[str, Any]],
        model: str,
        system: str | NotGiven,
        temperature: float,
        max_tokens: int,
        extra_kwargs: dict[str, Any],
    ) -> AsyncIterator[str]:
        with self.client.messages.stream(
            model=model,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": content_blocks}],  # type: ignore[arg-type]
            system=system if system != NOT_GIVEN else None,
            temperature=temperature,
            **extra_kwargs,
        ) as stream:
            for event in stream:
                if event.type == "content_block_delta":
                    if hasattr(event.delta, "text"):
                        yield event.delta.text

    async def complete_json(
        self,
        messages: list[dict],
        system: str | None = None,
        model: str | None = None,
    ) -> dict[str, Any]:
        """Call Claude and parse response as JSON."""
        messages = [{"role": "user", "content": m["content"] if isinstance(m, dict) else str(m)} for m in messages]
        response = await self.complete(
            messages,
            system=system + "\n\nYou must respond with valid JSON only. No markdown, no explanation." if system else "Respond with valid JSON only.",
            model=model,
            temperature=0.1,
        )
        if isinstance(response, ClaudeResponse):
            import json as _json

            text = response.content.strip()
            # Strip markdown code blocks if present
            if text.startswith("```"):
                text = text.split("\n", 1)[1]
                text = text.rsplit("```", 1)[0]
            return _json.loads(text.strip())
        return {}

    async def generate_email(
        self,
        lead_data: dict,
        signal_data: list[dict],
        style_profile: dict | None = None,
        tone: str = "friendly",
    ) -> dict[str, Any]:
        """Generate a personalized email for a lead."""
        system = f"""You are an expert B2B cold email copywriter. Write personalized emails that:
1. Reference specific signals/data about the company
2. Have a compelling subject line (under 60 chars)
3. Open with a personalized hook (not generic)
4. Keep the body to 3-5 short sentences
5. End with a single clear CTA
6. Use a {tone} tone

Respond with valid JSON containing:
- "subject": the subject line
- "body": the email body (plain text, no HTML)
- "hook": the specific data point used as the opener
- "reasoning": brief explanation of the personalization approach"""

        content = f"""Lead:
- Name: {lead_data.get('first_name', '')} {lead_data.get('last_name', '')}
- Title: {lead_data.get('title', '')}
- Company: {lead_data.get('company_name', 'their company')}
- Industry: {lead_data.get('industry', 'unknown')}

Signals (use 1-2 of the most compelling):
{chr(10).join(f'- {s.get("headline", "")} (confidence: {s.get("confidence", 0):.0%})' for s in signal_data[:3])}

Style profile: {style_profile or {"voice": "friendly"}}

Generate one personalized email:"""

        return await self.complete_json([{"role": "user", "content": content}], system=system)

    async def generate_variants(
        self,
        base_email: dict,
        lead_data: dict,
        variant_count: int = 3,
    ) -> list[dict[str, str]]:
        """Generate A/B variants of a base email."""
        system = """You are an expert B2B copywriter. Generate A/B test variants of emails.
Each variant should take a different ANGLE:
- A: Social proof angle
- B: Urgency/FOMO angle
- C: Curiosity/pain point angle
- D: Personal connection angle

Respond with valid JSON containing an array of variants."""

        content = f"""Base email for {lead_data.get('first_name', '')} at {lead_data.get('company_name', '')}:
Subject: {base_email.get('subject', '')}
Body: {base_email.get('body', '')}

Generate {variant_count} variants (A, B, C...), each with:
- variant: "A", "B", "C", etc.
- angle: "social_proof", "urgency", "curiosity", "personal"
- subject: new subject line
- body: new email body"""

        result = await self.complete_json([{"role": "user", "content": content}], system=system)
        variants = result.get("variants", [])
        return variants[:variant_count]
