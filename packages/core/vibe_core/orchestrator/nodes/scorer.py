"""Scorer node — score all leads via Groq with ICP + Signal + Engagement composite."""

from __future__ import annotations

from datetime import datetime

from vibe_core.ai import AIRouter
from vibe_core.db.models import SIGNAL_WARMTH, warmth_tier_from_score
from .state import AgentLogEntry, WorkflowState


async def run(state: WorkflowState, router: AIRouter) -> WorkflowState:
    """Score all enriched leads: ICP fit + Signal strength + Engagement."""
    logs = list(state.agent_logs)
    leads = state.enriched_leads
    parsed = state.parsed_query

    logs.append(AgentLogEntry(
        agent="scorer",
        action="scoring",
        message=f"Scoring {len(leads)} leads via Groq...",
        timestamp=datetime.utcnow(),
    ))

    # TODO: Wire up to Groq batch scoring
    # Use router.score_batch() for actual Groq-powered scoring
    scored = []
    for lead in leads:
        # Simulate scoring
        icp = min(100, max(0, 50 + (hash(lead.get("name", "")) % 40)))
        signal = min(100, max(0, 40 + (hash(lead.get("channel", "")) % 50)))
        engagement = min(100, max(0, 30 + (hash(lead.get("name", "")) % 30)))
        composite = int(icp * 0.4 + signal * 0.4 + engagement * 0.2)

        warmth = warmth_tier_from_score(composite)

        scored.append({
            **lead,
            "icp_fit_score": icp,
            "signal_score": signal,
            "engagement_score": engagement,
            "composite_score": composite,
            "warmth_tier": warmth,
        })

    # Sort by composite score descending
    scored.sort(key=lambda x: x["composite_score"], reverse=True)

    hot = [l for l in scored if l["warmth_tier"] in ("HOT", "ON_FIRE")]
    warm = [l for l in scored if l["warmth_tier"] == "WARM"]

    logs.append(AgentLogEntry(
        agent="scorer",
        action="done",
        message=f"Scored {len(scored)} leads: {len(hot)} HOT, {len(warm)} WARM",
        timestamp=datetime.utcnow(),
        metadata={"total": len(scored), "hot": len(hot), "warm": len(warm)},
    ))

    return WorkflowState(
        **state.model_dump(),
        scored_leads=scored,
        hot_leads=hot,
        progress=80,
        current_node="content_generator",
        agent_logs=logs,
    )
