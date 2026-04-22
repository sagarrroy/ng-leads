"""Groq API client — uses httpx for async HTTP calls."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, AsyncIterator

import httpx
from pydantic import BaseModel

from ..config import settings


class GroqResponse(BaseModel):
    id: str
    model: str
    choices: list[dict[str, Any]]
    usage: dict[str, int]


@dataclass
class Message:
    role: str
    content: str


class GroqClient:
    BASE_URL = "https://api.groq.com/openai/v1"

    def __init__(
        self,
        api_key: str | None = None,
        fast_model: str | None = None,
        strong_model: str | None = None,
    ):
        self.api_key = api_key or settings.groq_api_key
        self.fast_model = fast_model or settings.groq_fast_model
        self.strong_model = strong_model or settings.groq_strong_model
        if not self.api_key:
            raise RuntimeError("GROQ_API_KEY is not set")

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    async def complete(
        self,
        messages: list[Message | dict],
        model: str | None = None,
        temperature: float = 0.3,
        max_tokens: int | None = 4096,
        stream: bool = False,
        **kwargs,
    ) -> GroqResponse | AsyncIterator[str]:
        """
        Send a completion request to Groq.

        Args:
            messages: List of messages [{role, content}] or Message objects
            model: Model name (defaults to strong_model)
            temperature: Sampling temperature
            max_tokens: Max tokens to generate
            stream: Whether to stream the response
        """
        if isinstance(messages[0], Message) if messages else False:
            body_messages = [{"role": m.role, "content": m.content} for m in messages]
        else:
            body_messages = messages  # type: ignore[assignment]

        model = model or self.strong_model

        payload: dict[str, Any] = {
            "model": model,
            "messages": body_messages,
            "temperature": temperature,
            "stream": stream,
        }
        if max_tokens:
            payload["max_tokens"] = max_tokens
        payload.update(kwargs)

        async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
            if stream:
                return self._stream(client, payload)
            resp = await client.post(
                f"{self.BASE_URL}/chat/completions",
                headers=self._headers(),
                json=payload,
            )
            resp.raise_for_status()
            return GroqResponse.model_validate(resp.json())

    async def _stream(self, client: httpx.AsyncClient, payload: dict[str, Any]) -> AsyncIterator[str]:
        payload["stream"] = True
        async with client.stream(
            "POST",
            f"{self.BASE_URL}/chat/completions",
            headers=self._headers(),
            json=payload,
        ) as resp:
            resp.raise_for_status()
            async for line in resp.aiter_lines():
                if line.startswith("data: "):
                    data = line[6:]
                    if data == "[DONE]":
                        break
                    chunk = json.loads(data)
                    delta = chunk.get("choices", [{}])[0].get("delta", {}).get("content", "")
                    if delta:
                        yield delta

    async def extract_json(
        self,
        messages: list[dict],
        model: str | None = None,
    ) -> Any:
        """Call Groq and parse response as JSON."""
        response = await self.complete(
            messages,
            model=model,
            temperature=0.1,
            response_format={"type": "json_object"},
        )
        if isinstance(response, GroqResponse):
            content = response.choices[0]["message"]["content"]
            return json.loads(content)
        return None

    async def score_batch(
        self,
        items: list[dict],
        system_prompt: str,
        scoring_instructions: str,
    ) -> list[dict]:
        """
        Score a batch of items using Groq.
        Each item gets scored based on the scoring_instructions.
        """
        batch_size = 50  # Process 50 leads at a time to stay within context
        results = []

        for i in range(0, len(items), batch_size):
            batch = items[i : i + batch_size]
            items_json = json.dumps(batch, indent=2)

            messages = [
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": f"Score these {len(batch)} items:\n\n{scoring_instructions}\n\nItems:\n{items_json}\n\nReturn a JSON array with scores for each item.",
                },
            ]

            response = await self.complete(messages, temperature=0.1)
            content = response.choices[0]["message"]["content"]
            try:
                scored = json.loads(content)
                if isinstance(scored, list):
                    results.extend(scored)
                elif isinstance(scored, dict) and "scores" in scored:
                    results.extend(scored["scores"])
            except json.JSONDecodeError:
                # Fallback: score each individually
                for item in batch:
                    results.append({"item": item, "score": 50, "reasoning": "Parse error"})

        return results
