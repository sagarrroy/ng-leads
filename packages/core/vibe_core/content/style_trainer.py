"""Style trainer — learns writing style from email samples."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from vibe_core.ai import AIRouter


@dataclass
class StyleProfile:
    voice: str = "friendly"
    opening_patterns: list[str] = None
    closing_patterns: list[str] = None
    sentence_length: str = "medium"
    vocabulary_level: str = "professional"
    sample_count: int = 0


class StyleTrainer:
    """Train a writing style profile from email samples."""

    def __init__(self, router: AIRouter):
        self.router = router

    async def train(self, samples: list[str], name: str = "default") -> StyleProfile:
        """Train a style profile from 3-10 email samples."""
        if len(samples) < 3:
            raise ValueError("Need at least 3 email samples to train a style profile")

        result = await self.router.complete(
            "style_training",
            [
                {
                    "role": "user",
                    "content": f"""Analyze these {len(samples)} emails and extract the writing style.

Samples:
{chr(10).join(f"[Email {i+1}]: {s[:500]}" for i, s in enumerate(samples))}

Return JSON with style analysis:
{{
  "voice": "friendly | professional | casual | direct",
  "opening_patterns": ["pattern1", "pattern2"],
  "closing_patterns": ["pattern1", "pattern2"],
  "sentence_length": "short | medium | long",
  "vocabulary_level": "simple | professional | technical",
  "notable_phrases": ["phrase1", "phrase2"],
  "avg_sentence_length": 15
}}""",
                }
            ],
        )

        if hasattr(result, "content"):
            import json as _json
            try:
                style_data = _json.loads(result.content)
                return StyleProfile(
                    voice=style_data.get("voice", "friendly"),
                    opening_patterns=style_data.get("opening_patterns", []),
                    closing_patterns=style_data.get("closing_patterns", []),
                    sentence_length=style_data.get("sentence_length", "medium"),
                    vocabulary_level=style_data.get("vocabulary_level", "professional"),
                    sample_count=len(samples),
                )
            except Exception:
                pass

        return StyleProfile(sample_count=len(samples))

    def extract_features(self, text: str) -> dict[str, Any]:
        """Extract style features from a single email sample."""
        sentences = re.split(r"[.!?]+", text)
        words = text.split()

        return {
            "sentence_count": len([s for s in sentences if s.strip()]),
            "word_count": len(words),
            "avg_sentence_length": len(words) / max(1, len(sentences)),
            "has_question": "?" in text,
            "has_em_dash": "—" in text or "--" in text,
            "exclamation_count": text.count("!"),
        }
