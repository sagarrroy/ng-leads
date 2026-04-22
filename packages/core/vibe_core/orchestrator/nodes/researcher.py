"""Researcher node — parallel discovery across selected channels."""

from __future__ import annotations

import asyncio
from datetime import datetime

from .state import AgentLogEntry, WorkflowState

# Lazy import scrapers to avoid loading heavy deps on import
_scrapers: dict[str, type] = {}


def _get_scraper(channel: str):
    """Get scraper class for a channel."""
    if not _scrapers:
        try:
            from vibe_core.scrapers.bing_places import BingPlacesScraper
            _scrapers["bing_places"] = BingPlacesScraper
        except ImportError:
            pass
        try:
            # Add more scrapers here as they're implemented
            pass
        except ImportError:
            pass
    return _scrapers.get(channel)


async def run(state: WorkflowState) -> WorkflowState:
    """Run parallel researchers for each selected channel."""
    channels = state.selected_channels
    parsed = state.parsed_query
    logs = list(state.agent_logs)
    query = parsed.get("industry", state.raw_query)
    location = parsed.get("city", "") + ", " + parsed.get("state", "") if parsed.get("city") else parsed.get("location", "")

    logs.append(AgentLogEntry(
        agent="researcher",
        action="starting",
        message=f"Starting discovery on {len(channels)} channels",
        timestamp=datetime.utcnow(),
    ))

    all_discovered = []

    async def scrape_channel(channel: str) -> tuple[str, list[dict]]:
        """Scrape a single channel, return (channel, results)."""
        scraper_cls = _get_scraper(channel)
        if scraper_cls is None:
            return channel, []

        try:
            scraper = scraper_cls()
            results = await scraper.scrape(
                query=query,
                location=location,
                limit=parsed.get("limit", 100),
            )
            return channel, [r.to_dict() for r in results]
        except Exception as e:
            return channel, []

    # Run all channels in parallel
    tasks = [scrape_channel(ch) for ch in channels]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    total_found = 0
    for result in results:
        if isinstance(result, Exception):
            continue
        channel, discovered = result
        all_discovered.extend(discovered)
        total_found += len(discovered)

        logs.append(AgentLogEntry(
            agent=f"researcher_{channel}",
            action="done",
            message=f"Channel {channel}: found {len(discovered)} leads",
            timestamp=datetime.utcnow(),
            metadata={"found": len(discovered)},
        ))

    logs.append(AgentLogEntry(
        agent="researcher",
        action="complete",
        message=f"Discovery complete: {total_found} leads from {len(channels)} channels",
        timestamp=datetime.utcnow(),
        metadata={"total_found": total_found, "channels": channels},
    ))

    return WorkflowState(
        **state.model_dump(),
        discovered_companies=all_discovered,
        progress=45,
        current_node="deduplicator",
        agent_logs=logs,
    )
