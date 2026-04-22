"""Content Generator node — generate personalized emails for top leads via Claude."""

from __future__ import annotations

from datetime import datetime

from vibe_core.ai import AIRouter
from .state import AgentLogEntry, WorkflowState


async def run(state: WorkflowState, router: AIRouter) -> WorkflowState:
    """Generate personalized emails for the top-scored leads."""
    logs = list(state.agent_logs)
    hot_leads = state.hot_leads

    logs.append(AgentLogEntry(
        agent="content_generator",
        action="generating",
        message=f"Generating emails for {len(hot_leads)} HOT leads via Claude...",
        timestamp=datetime.utcnow(),
    ))

    # TODO: Wire up to Claude for actual email generation
    # Use router.complete("generate_email", ...) for each lead
    content = []
    for lead in hot_leads[:50]:  # Top 50 only
        content.append({
            "lead_id": lead.get("id", "unknown"),
            "type": "EMAIL",
            "subject_line": f"Quick question about {lead.get('name', 'your business')}",
            "content": f"Hi {lead.get('first_name', 'there')},\n\nI noticed {lead.get('name', 'your business')} and thought there might be a great fit.\n\nLet's chat?",
            "quality_score": 75,
            "approved": False,
        })

    logs.append(AgentLogEntry(
        agent="content_generator",
        action="done",
        message=f"Generated {len(content)} emails",
        timestamp=datetime.utcnow(),
    ))

    return WorkflowState(
        **state.model_dump(),
        generated_content=content,
        progress=90,
        current_node="checkpoint_review",
        agent_logs=logs,
    )
