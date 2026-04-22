"""Domain warmup manager — auto-ramps new sending domains over 6-8 weeks."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class WarmupDay:
    day: int
    target_sends: int
    engagement_rate: float  # 0.0-1.0


# Warmup schedule: 8 weeks from 5 → full daily limit
WARMUP_SCHEDULE = [
    WarmupDay(1, 5, 0.1),
    WarmupDay(3, 10, 0.15),
    WarmupDay(7, 15, 0.2),
    WarmupDay(14, 25, 0.25),
    WarmupDay(21, 40, 0.3),
    WarmupDay(28, 60, 0.35),
    WarmupDay(35, 80, 0.4),
    WarmupDay(42, 100, 0.45),
    WarmupDay(49, 125, 0.5),
    WarmupDay(56, 150, 0.5),
]


class WarmupManager:
    """
    Manages domain warmup over 6-8 weeks.
    Tracks daily sends and engagement to determine readiness.
    """

    def __init__(self, domain: str, daily_limit: int = 100):
        self.domain = domain
        self.daily_limit = daily_limit
        self.started_at = datetime.utcnow()
        self.status = "cold"
        self.current_day = 0
        self.engagement_scores: list[float] = []

    def get_schedule(self) -> list[WarmupDay]:
        """Get the warmup schedule for this domain."""
        return WARMUP_SCHEDULE

    def get_current_limit(self) -> int:
        """Get today's send limit based on warmup progress."""
        day = self.days_elapsed()
        self.current_day = day

        for entry in WARMUP_SCHEDULE:
            if day <= entry.day:
                return int(entry.target_sends * (self.daily_limit / 100))

        return self.daily_limit

    def days_elapsed(self) -> int:
        """Days since warmup started."""
        return (datetime.utcnow() - self.started_at).days

    def record_engagement(self, open_rate: float, reply_rate: float) -> None:
        """Record engagement metrics for warmup tracking."""
        score = (open_rate * 0.6) + (reply_rate * 0.4)
        self.engagement_scores.append(score)

        avg = sum(self.engagement_scores) / len(self.engagement_scores)
        if avg >= 0.3 and self.days_elapsed() >= 42:
            self.status = "warmed"
        elif self.days_elapsed() >= 14:
            self.status = "warming"

    def is_ready(self) -> bool:
        """Check if domain is fully warmed up."""
        return self.status == "warmed"
