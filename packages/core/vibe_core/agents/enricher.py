"""Enricher Agent — enriches companies/leads with contact data."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from .base import AgentResult, BaseAgent


class EnricherAgent(BaseAgent):
    """Enriches company/lead data with contacts, emails, phones."""

    async def run(self, task: dict[str, Any]) -> AgentResult:
        """
        Task shape:
          {
            "company": {...},
            "sources": ["hunter", "apollo", "state_records"],
          }
        """
        start = datetime.utcnow()
        company = task["company"]

        # TODO: Wire up to enrichment sources
        # Hunter.io → email
        # Apollo → phone, LinkedIn
        # RocketReach → contact info
        # State records → owner name

        enriched = {
            **company,
            "email_work": None,
            "phone": None,
            "linkedin_url": None,
            "owner_name": None,
        }

        duration_ms = int((datetime.utcnow() - start).total_seconds() * 1000)
        return AgentResult(
            success=True,
            output=enriched,
            duration_ms=duration_ms,
        )
