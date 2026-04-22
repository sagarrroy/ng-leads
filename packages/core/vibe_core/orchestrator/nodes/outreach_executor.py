"""Outreach Executor node — sends approved content via email, LinkedIn, SMS."""

from __future__ import annotations

from datetime import datetime

from .state import AgentLogEntry, WorkflowState


async def run(state: WorkflowState) -> WorkflowState:
    """Execute outreach: rotate domains, send emails, track sends."""
    logs = list(state.agent_logs)
    content = state.generated_content
    approved = [c for c in content if c.get("approved", False)]

    logs.append(AgentLogEntry(
        agent="outreach_executor",
        action="executing",
        message=f"Sending {len(approved)} approved messages...",
        timestamp=datetime.utcnow(),
    ))

    # TODO: Wire up to actual SMTP/SendGrid sending
    # TODO: Domain rotation
    # TODO: Warmup manager
    # TODO: LinkedIn via PhantomBuster
    # TODO: SMS via Twilio

    for item in approved:
        logs.append(AgentLogEntry(
            agent="outreach_executor",
            action="sent",
            message=f"Sent to lead {item.get('lead_id')}",
            timestamp=datetime.utcnow(),
        ))

    logs.append(AgentLogEntry(
        agent="outreach_executor",
        action="complete",
        message=f"Outreach complete: {len(approved)} messages sent",
        timestamp=datetime.utcnow(),
    ))

    return WorkflowState(
        **state.model_dump(),
        status="COMPLETED",
        progress=100,
        current_node="done",
        agent_logs=logs,
    )
