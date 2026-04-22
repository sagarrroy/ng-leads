"""Enricher node — enrich leads with contact data from multiple sources."""

from __future__ import annotations

from datetime import datetime

from .state import AgentLogEntry, WorkflowState


async def run(state: WorkflowState) -> WorkflowState:
    """Enrich leads with contact data: email, phone, LinkedIn, company info."""
    logs = list(state.agent_logs)
    companies = state.discovered_companies

    logs.append(AgentLogEntry(
        agent="enricher",
        action="enriching",
        message=f"Enriching {len(companies)} leads...",
        timestamp=datetime.utcnow(),
    ))

    # TODO: Wire up to actual enrichment APIs
    # Strategy: Hunter.io → email, Apollo → phone + LinkedIn,
    #   RocketReach → contact, state records → owner name

    enriched = []
    for company in companies:
        # Simulate enrichment
        enriched.append({
            **company,
            "email_work": f"contact@{company.get('domain', company.get('name', 'unknown').lower().replace(' ', ''))}.com",
            "phone": f"+1555{str(hash(company.get('name', '')) % 10000000):07d}",
            "enriched": True,
        })

    logs.append(AgentLogEntry(
        agent="enricher",
        action="done",
        message=f"Enriched {len(enriched)} leads",
        timestamp=datetime.utcnow(),
    ))

    return WorkflowState(
        **state.model_dump(),
        enriched_leads=enriched,
        progress=65,
        current_node="scorer",
        agent_logs=logs,
    )
