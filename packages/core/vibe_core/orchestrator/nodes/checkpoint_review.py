"""Checkpoint Review node — human review gate before outreach sends."""

from __future__ import annotations

from datetime import datetime

from .state import AgentLogEntry, WorkflowState


async def run(state: WorkflowState) -> WorkflowState:
    """
    Human review checkpoint.
    Sets status to WAITING_REVIEW — the frontend shows a review queue.
    User approves content → status changes to RUNNING → outreach_executor runs.
    User rejects → status changes to COMPLETED (no sends).
    """
    logs = list(state.agent_logs)
    content = state.generated_content

    logs.append(AgentLogEntry(
        agent="checkpoint_review",
        action="waiting",
        message=f"{len(content)} items pending review",
        timestamp=datetime.utcnow(),
    ))

    return WorkflowState(
        **state.model_dump(),
        status="WAITING_REVIEW",
        progress=90,
        current_node="checkpoint_review",
        agent_logs=logs,
    )
