"""Research Agent — discovers companies from a specific channel."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from .base import AgentResult, BaseAgent


class ResearchAgent(BaseAgent):
    """Discovers companies from a specific data source."""

    async def run(self, task: dict[str, Any]) -> AgentResult:
        """
        Task shape:
          {
            "channel": "bing_places" | "state_license" | "reddit" | ...
            "query": "plumbers in Austin TX",
            "parsed_filters": {...}
          }
        """
        start = datetime.utcnow()
        channel = task["channel"]
        query = task["query"]

        # TODO: Wire up to actual scraper for this channel
        # from scrapers import get_scraper
        # scraper = get_scraper(channel)
        # results = await scraper.scrape(query, **task.get("parsed_filters", {}))

        # Placeholder: return empty results
        results = []

        duration_ms = int((datetime.utcnow() - start).total_seconds() * 1000)
        return AgentResult(
            success=True,
            output={"channel": channel, "found": len(results), "companies": results},
            duration_ms=duration_ms,
            metadata={"channel": channel, "query": query},
        )
