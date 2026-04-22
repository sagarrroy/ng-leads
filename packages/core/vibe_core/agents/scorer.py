"""Scorer Agent — scores leads using Groq with ICP + Signal + Engagement model."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from .base import AgentResult, BaseAgent
from vibe_core.db.models import SIGNAL_WARMTH, warmth_tier_from_score


class ScorerAgent(BaseAgent):
    """Scores a batch of leads using Groq."""

    async def run(self, task: dict[str, Any]) -> AgentResult:
        """
        Task shape:
          {
            "leads": [...],
            "icp_config": {...},
          }
        """
        start = datetime.utcnow()
        leads = task["leads"]

        # Route to Groq for batch scoring
        results = await self.router.score_batch(
            leads,
            scoring_prompt="Score each lead 0-100 on composite warmth: "
            "ICP fit (40%) + Signal strength (40%) + Engagement (20%). "
            "Return JSON with id, icp_fit_score, signal_score, engagement_score, composite_score, warmth_tier.",
        )

        scored = []
        for result in results:
            item = result.get("item", result)
            composite = result.get("composite_score", 50)
            scored.append({
                **item,
                "icp_fit_score": result.get("icp_fit_score", 0),
                "signal_score": result.get("signal_score", 0),
                "engagement_score": result.get("engagement_score", 0),
                "composite_score": composite,
                "warmth_tier": warmth_tier_from_score(composite),
            })

        duration_ms = int((datetime.utcnow() - start).total_seconds() * 1000)
        return AgentResult(
            success=True,
            output={"scored": scored, "total": len(scored)},
            duration_ms=duration_ms,
        )
