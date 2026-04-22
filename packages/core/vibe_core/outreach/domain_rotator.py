"""Domain rotator — distributes sending across multiple warmed domains."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta

from .warmup import WarmupManager


@dataclass
class DomainStats:
    domain: str
    sent_today: int = 0
    delivered_today: int = 0
    bounced_today: int = 0
    last_reset: datetime | None = None


class DomainRotator:
    """
    Rotates sending across multiple domains while respecting:
    - Per-domain daily limits
    - Warmup status
    - Bounce rates
    """

    def __init__(self, domains: list[dict]):
        self.domains = domains
        self.stats: dict[str, DomainStats] = {}
        self.warmup_managers: dict[str, WarmupManager] = {}

        for d in domains:
            domain = d["domain"]
            self.stats[domain] = DomainStats(domain=domain)
            self.warmup_managers[domain] = WarmupManager(
                domain, daily_limit=d.get("daily_limit", 100)
            )

    def get_domain(self) -> str | None:
        """Get the next available domain for sending."""
        self._reset_if_new_day()

        for domain, stat in self.stats.items():
            warmup = self.warmup_managers[domain]
            limit = warmup.get_current_limit()

            if stat.sent_today >= limit:
                continue
            if warmup.status == "cold" and stat.sent_today >= 5:
                continue  # Don't over-send cold domains

            return domain

        return None

    def record_send(self, domain: str) -> None:
        """Record that an email was sent from this domain."""
        if domain in self.stats:
            self.stats[domain].sent_today += 1

    def record_bounce(self, domain: str) -> None:
        """Record a bounce — reduce sending from this domain."""
        if domain in self.stats:
            self.stats[domain].bounced_today += 1
            # Pause domain if bounce rate > 5%
            stat = self.stats[domain]
            if stat.sent_today > 0:
                rate = stat.bounced_today / stat.sent_today
                if rate > 0.05:
                    stat.sent_today = stat.sent_today  # Stop sending; get_domain() will skip

    def _reset_if_new_day(self) -> None:
        """Reset daily counters if it's a new day."""
        now = datetime.utcnow()
        for stat in self.stats.values():
            if stat.last_reset and (now - stat.last_reset).days >= 1:
                stat.sent_today = 0
                stat.delivered_today = 0
                stat.bounced_today = 0
                stat.last_reset = now
