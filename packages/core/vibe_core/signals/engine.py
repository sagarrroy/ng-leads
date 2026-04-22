"""Signal Engine — runs all 35+ signal detectors on a company/lead."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from vibe_core.db.models import SIGNAL_WARMTH, Signal
from .types import SignalType


class SignalEngine:
    """
    Detects buying signals from scraped/enriched data.
    Each signal type has a base warmth score (from SIGNAL_WARMTH).
    Confidence and urgency modify the final warmth score.
    """

    def __init__(self):
        self.detectors: dict[str, callable] = {
            "NO_WEBSITE": self._detect_no_website,
            "STRONG_REVIEWS": self._detect_strong_reviews,
            "FUNDING_ROUND": self._detect_funding_round,
            "HIRING_SURGE": self._detect_hiring_surge,
            "GOVT_CONTRACT": self._detect_govt_contract,
            "LICENSE_ACTIVE": self._detect_license_active,
            "G2_NEGATIVE_REVIEW": self._detect_g2_negative,
            "PATENT_FILING": self._detect_patent_filing,
            "REDDIT_QUESTION": self._detect_reddit_question,
            # TODO: Add remaining 25+ detectors
        }

    def detect_all(self, company_data: dict[str, Any]) -> list[Signal]:
        """Run all applicable detectors on a company."""
        signals = []
        for signal_type, detector in self.detectors.items():
            result = detector(company_data)
            if result:
                warmth = SIGNAL_WARMTH.get(signal_type, 50)
                confidence = result.get("confidence", 0.5)
                urgency = result.get("urgency", 0.5)
                signals.append(
                    Signal(
                        company_id=company_data.get("id", ""),
                        type=signal_type,
                        source=result.get("source", "engine"),
                        source_url=result.get("source_url"),
                        headline=result["headline"],
                        summary=result.get("summary"),
                        detected_at=datetime.utcnow(),
                        confidence=confidence,
                        urgency=urgency,
                        warmth_score=warmth * confidence * (0.5 + 0.5 * urgency),
                        raw_data=result.get("raw_data"),
                    )
                )
        return signals

    # ── Individual detectors ──────────────────────────────────────────────────

    def _detect_no_website(self, data: dict[str, Any]) -> dict | None:
        """Detect companies without websites (high-value SMB signal)."""
        if not data.get("has_website", True):
            return {
                "source": "website_check",
                "headline": f"{data.get('name', 'Company')} has no website",
                "summary": "Business operates without a website — prime for digital services",
                "confidence": 0.9,
                "urgency": 0.6,
            }
        return None

    def _detect_strong_reviews(self, data: dict[str, Any]) -> dict | None:
        """Detect companies with strong Google/Yelp/BBB reviews."""
        reviews = data.get("reviews", {})
        google = reviews.get("google", {})
        rating = google.get("rating", 0)
        count = google.get("count", 0)

        if rating >= 4.5 and count >= 50:
            return {
                "source": "google_business",
                "headline": f"{data.get('name')} has {count} reviews with {rating}-star average",
                "summary": f"High-volume, high-rated business — active customer base",
                "confidence": 0.9,
                "urgency": 0.5,
            }
        return None

    def _detect_funding_round(self, data: dict[str, Any]) -> dict | None:
        """Detect companies that recently raised funding."""
        funding = data.get("last_funding_round")
        if funding:
            return {
                "source": "crunchbase",
                "headline": f"{data.get('name')} raised {funding.get('amount', 'undisclosed')} in {funding.get('round', 'funding')}",
                "summary": "Recent funding = fresh budget for tools and services",
                "confidence": 0.9,
                "urgency": 0.7,
                "raw_data": funding,
            }
        return None

    def _detect_hiring_surge(self, data: dict[str, Any]) -> dict | None:
        """Detect companies aggressively hiring."""
        job_postings = data.get("job_postings", 0)
        if job_postings and job_postings >= 10:
            return {
                "source": "linkedin",
                "headline": f"{data.get('name')} posted {job_postings} job listings",
                "summary": "Hiring surge signals growth and budget availability",
                "confidence": 0.8,
                "urgency": 0.6,
            }
        return None

    def _detect_govt_contract(self, data: dict[str, Any]) -> dict | None:
        """Detect companies with government contracts."""
        contracts = data.get("govt_contracts", [])
        if contracts:
            total = sum(c.get("amount", 0) for c in contracts)
            return {
                "source": "usaspending",
                "headline": f"{data.get('name')} has {len(contracts)} active government contracts",
                "summary": f"Government contracts worth ${total:,.0f} total",
                "confidence": 0.95,
                "urgency": 0.8,
                "raw_data": {"contracts": contracts, "total": total},
            }
        return None

    def _detect_license_active(self, data: dict[str, Any]) -> dict | None:
        """Detect contractors with active state licenses."""
        if data.get("license_status") == "ACTIVE":
            return {
                "source": "state_license",
                "headline": f"{data.get('name')} has active {data.get('license_state')} {data.get('license_type', 'contractor')} license",
                "summary": "Verified active contractor — ready to do business",
                "confidence": 0.95,
                "urgency": 0.4,
            }
        return None

    def _detect_g2_negative(self, data: dict[str, Any]) -> dict | None:
        """Detect companies with negative G2/Trustpilot reviews."""
        reviews = data.get("reviews", {})
        g2 = reviews.get("g2", {})
        negative = g2.get("negative_reviews", [])
        if negative:
            return {
                "source": "g2",
                "headline": f"{data.get('name')} has {len(negative)} negative G2 reviews",
                "summary": "Unhappy customers = opportunity for better solution",
                "confidence": 0.8,
                "urgency": 0.7,
                "raw_data": {"negative_reviews": negative},
            }
        return None

    def _detect_patent_filing(self, data: dict[str, Any]) -> dict | None:
        """Detect companies with recent patent filings."""
        patents = data.get("patents", [])
        if patents:
            return {
                "source": "ustpo",
                "headline": f"{data.get('name')} filed {len(patents)} patents",
                "summary": "Innovation activity = tech-forward company",
                "confidence": 0.9,
                "urgency": 0.5,
            }
        return None

    def _detect_reddit_question(self, data: dict[str, Any]) -> dict | None:
        """Detect companies/individuals asking questions on Reddit."""
        posts = data.get("reddit_posts", [])
        if posts:
            return {
                "source": "reddit",
                "headline": f"Active discussion about {data.get('name')} on Reddit",
                "summary": "Community questions = evaluation mode",
                "confidence": 0.7,
                "urgency": 0.6,
                "raw_data": {"posts": posts},
            }
        return None
