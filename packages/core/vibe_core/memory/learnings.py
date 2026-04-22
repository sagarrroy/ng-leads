"""Learnings tracker — records what worked and what didn't across campaigns."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class Learning:
    id: str
    type: str  # "signal_outcome", "content_style", "channel_performance", "timing"
    description: str
    metric: float  # e.g., reply rate, conversion rate
    confidence: float  # How sure we are (based on sample size)
    campaign_id: str
    metadata: dict[str, Any] = field(default_factory=dict)
    recorded_at: datetime = field(default_factory=datetime.utcnow)


class LearningsTracker:
    """
    Tracks learnings from campaign outcomes to improve future performance.
    Integrates with Hermes memory for long-term skill building.
    """

    def __init__(self):
        self.learnings: list[Learning] = []

    def record(
        self,
        type: str,
        description: str,
        metric: float,
        confidence: float,
        campaign_id: str,
        metadata: dict | None = None,
    ) -> Learning:
        """Record a new learning."""
        import uuid

        learning = Learning(
            id=str(uuid.uuid4()),
            type=type,
            description=description,
            metric=metric,
            confidence=confidence,
            campaign_id=campaign_id,
            metadata=metadata or {},
        )
        self.learnings.append(learning)
        return learning

    def record_signal_outcome(
        self,
        signal_type: str,
        reply_rate: float,
        campaign_id: str,
        sample_size: int,
    ) -> Learning:
        """Record how well a signal type performed."""
        confidence = min(1.0, sample_size / 50)  # More data = higher confidence
        return self.record(
            type="signal_outcome",
            description=f"Signal {signal_type} achieved {reply_rate:.1%} reply rate",
            metric=reply_rate,
            confidence=confidence,
            campaign_id=campaign_id,
            metadata={"signal_type": signal_type, "sample_size": sample_size},
        )

    def get_top_signals(self, min_confidence: float = 0.5) -> list[Learning]:
        """Get the highest-performing signal types."""
        return [
            l
            for l in self.learnings
            if l.type == "signal_outcome" and l.confidence >= min_confidence
        ]

    def get_insights(self) -> dict[str, Any]:
        """Get a summary of all learnings."""
        if not self.learnings:
            return {"total": 0, "insights": []}

        top_signals = self.get_top_signals()
        return {
            "total": len(self.learnings),
            "top_signals": [
                {
                    "signal": l.metadata.get("signal_type"),
                    "reply_rate": l.metric,
                    "confidence": l.confidence,
                }
                for l in top_signals[:5]
            ],
        }
