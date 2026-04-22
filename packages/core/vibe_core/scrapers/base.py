"""Base scraper class — all channel scrapers inherit from this."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ScrapedCompany:
    """Normalized company data from any source."""

    source: str
    source_id: str | None = None
    name: str = ""
    domain: str | None = None
    address: str | None = None
    city: str | None = None
    state: str | None = None
    zip_code: str | None = None
    country: str = "US"
    phone: str | None = None
    email: str | None = None
    website: str | None = None
    industry: str | None = None
    size: str | None = None
    reviews: dict[str, Any] = field(default_factory=dict)
    license_number: str | None = None
    license_status: str | None = None
    linkedin_url: str | None = None
    crunchbase_url: str | None = None
    raw_data: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "source": self.source,
            "source_id": self.source_id,
            "name": self.name,
            "domain": self.domain,
            "city": self.city,
            "state": self.state,
            "zip_code": self.zip_code,
            "country": self.country,
            "phone": self.phone,
            "email": self.email,
            "website": self.website,
            "industry": self.industry,
            "size": self.size,
            "reviews": self.reviews,
            "license_number": self.license_number,
            "license_status": self.license_status,
            "linkedin_url": self.linkedin_url,
            "crunchbase_url": self.crunchbase_url,
        }


class BaseScraper(ABC):
    """Abstract base for all channel scrapers."""

    name: str = "base"
    rate_limit: float = 1.0  # Seconds between requests

    @abstractmethod
    async def scrape(
        self,
        query: str,
        location: str | None = None,
        limit: int = 100,
        **kwargs,
    ) -> list[ScrapedCompany]:
        """
        Scrape the channel for companies matching the query.

        Args:
            query: Search query (category, keyword, etc.)
            location: City, state, or zip code
            limit: Maximum results
            **kwargs: Channel-specific options

        Returns:
            List of ScrapedCompany objects
        """
        ...

    async def _validate_website(self, url: str | None) -> bool:
        """Check if a URL returns a valid website (not just a placeholder)."""
        if not url:
            return False
        import httpx

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.get(url, follow_redirects=True)
                if resp.status_code != 200:
                    return False
                # Check for placeholder site
                content = resp.text.lower()
                if any(x in content for x in ["wix.com", "site123", "weebly.com", "placeholder", "coming soon"]):
                    return False
                return True
        except Exception:
            return False
