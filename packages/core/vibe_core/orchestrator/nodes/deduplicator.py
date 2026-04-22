"""Deduplicator node — merge and dedupe discovered leads across sources."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from .state import AgentLogEntry, WorkflowState


async def run(state: WorkflowState) -> WorkflowState:
    """Deduplicate and normalize discovered companies."""
    logs = list(state.agent_logs)
    companies = state.discovered_companies

    logs.append(AgentLogEntry(
        agent="deduplicator",
        action="deduplicating",
        message=f"Starting deduplication of {len(companies)} raw records",
        timestamp=datetime.utcnow(),
    ))

    # TODO: Implement actual deduplication using rapidfuzz
    # Strategy: fuzzy match on company name + location
    # Use normalized name (lowercase, remove LLC, Inc, etc.)
    deduped: list[dict[str, Any]] = []
    seen: dict[str, int] = {}

    for company in companies:
        key = f"{company.get('name', '').lower().strip()}|{company.get('location', '').lower().strip()}"
        if key not in seen:
            seen[key] = len(deduped)
            deduped.append(company)

    logs.append(AgentLogEntry(
        agent="deduplicator",
        action="done",
        message=f"Deduplication complete: {len(companies)} raw → {len(deduped)} unique",
        timestamp=datetime.utcnow(),
        metadata={"raw": len(companies), "unique": len(deduped)},
    ))

    return WorkflowState(
        **state.model_dump(),
        discovered_companies=deduped,
        progress=50,
        current_node="enricher",
        agent_logs=logs,
    )
