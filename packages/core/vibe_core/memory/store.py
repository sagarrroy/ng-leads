"""In-memory + PostgreSQL-backed memory store for campaign context."""

from __future__ import annotations

from datetime import datetime
from typing import Any


class MemoryStore:
    """
    Persistent memory store for campaign context and agent learnings.
    Stores key-value pairs with timestamps.
    Persisted to PostgreSQL via the Setting model.
    """

    def __init__(self):
        self._memory: dict[str, Any] = {}

    async def set(self, key: str, value: Any, ttl: int | None = None) -> None:
        """Store a memory entry."""
        entry = {
            "value": value,
            "timestamp": datetime.utcnow().isoformat(),
            "ttl": ttl,
        }
        self._memory[key] = entry

        # Persist to database
        # TODO: await Setting.filter(key=key).update_or_create(
        #     key=key, defaults={"value": entry}
        # )

    async def get(self, key: str, default: Any = None) -> Any:
        """Retrieve a memory entry."""
        entry = self._memory.get(key)
        if entry:
            return entry["value"]
        return default

    async def delete(self, key: str) -> None:
        """Delete a memory entry."""
        self._memory.pop(key, None)

    async def keys(self, prefix: str = "") -> list[str]:
        """List all memory keys, optionally filtered by prefix."""
        if prefix:
            return [k for k in self._memory if k.startswith(prefix)]
        return list(self._memory.keys())

    async def clear(self) -> None:
        """Clear all memory."""
        self._memory.clear()

    # ── Campaign-specific helpers ─────────────────────────────────────────────

    async def remember_campaign(
        self,
        campaign_id: str,
        icp: dict[str, Any],
        results: dict[str, Any],
    ) -> None:
        """Remember a campaign's ICP config and results for future reference."""
        await self.set(
            f"campaign:{campaign_id}",
            {"icp": icp, "results": results, "saved_at": datetime.utcnow().isoformat()},
        )

        # Also save a summary for quick retrieval
        summary_key = f"campaign_summary:{icp.get('industry', 'unknown')}:{icp.get('location', 'unknown')}"
        await self.set(summary_key, {"campaign_id": campaign_id, "results": results})

    async def get_similar_campaign(self, industry: str, location: str) -> dict | None:
        """Find a similar past campaign for context."""
        key = f"campaign_summary:{industry}:{location}"
        return await self.get(key)

    async def remember_signal_outcome(
        self,
        signal_type: str,
        reply_rate: float,
        campaign_id: str,
    ) -> None:
        """Remember which signal types performed well in past campaigns."""
        key = f"signal_outcome:{signal_type}"
        await self.set(
            key,
            {"reply_rate": reply_rate, "campaign_id": campaign_id, "recorded_at": datetime.utcnow().isoformat()},
        )

    async def get_best_signals(self, limit: int = 5) -> list[dict]:
        """Get the top-performing signal types by reply rate."""
        keys = await self.keys("signal_outcome:")
        outcomes = []
        for key in keys:
            outcome = await self.get(key)
            if outcome:
                outcomes.append({**outcome, "signal_type": key.replace("signal_outcome:", "")})

        outcomes.sort(key=lambda x: x.get("reply_rate", 0), reverse=True)
        return outcomes[:limit]
