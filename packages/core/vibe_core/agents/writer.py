"""Writer Agent — generates personalized outreach content via Claude."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from .base import AgentResult, BaseAgent


class WriterAgent(BaseAgent):
    """Generates personalized emails, LinkedIn messages, SMS via Claude."""

    async def run(self, task: dict[str, Any]) -> AgentResult:
        """
        Task shape:
          {
            "type": "EMAIL" | "LINKEDIN" | "SMS",
            "lead": {...},
            "signals": [...],
            "tone": "friendly",
            "style_profile": {...},
            "variant_count": 1,
          }
        """
        start = datetime.utcnow()
        content_type = task["type"]
        lead = task["lead"]
        tone = task.get("tone", "friendly")

        if content_type == "EMAIL":
            result = await self.router.complete(
                "generate_email",
                [
                    {
                        "role": "user",
                        "content": f"Generate email for lead: {lead}. Tone: {tone}",
                    }
                ],
            )
        elif content_type == "LINKEDIN":
            result = await self.router.complete(
                "generate_linkedin",
                [
                    {
                        "role": "user",
                        "content": f"Generate LinkedIn message for lead: {lead}. Tone: {tone}",
                    }
                ],
            )
        else:  # SMS
            result = await self.router.complete(
                "generate_sms",
                [
                    {
                        "role": "user",
                        "content": f"Generate SMS for lead: {lead}",
                    }
                ],
            )

        content = result.content if hasattr(result, "content") else str(result)

        duration_ms = int((datetime.utcnow() - start).total_seconds() * 1000)
        return AgentResult(
            success=True,
            output={"type": content_type, "content": content, "lead_id": lead.get("id")},
            duration_ms=duration_ms,
        )
