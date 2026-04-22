"""Bing Places scraper — discovers businesses via Bing Places Search API.

Free tier: 5,000 transactions/month.
API docs: https://docs.microsoft.com/en-us/bingsearch/
"""

from __future__ import annotations

import os
import time
from typing import Any

import httpx

from .base import BaseScraper, ScrapedCompany


class BingPlacesScraper(BaseScraper):
    """
    Scrapes business listings via Bing Local Business Search API.
    No API key needed for basic search via the web interface.
    Falls back to web scraping if no API key is set.
    """

    name = "bing_places"
    rate_limit = 1.0  # seconds between requests

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.environ.get("BING_PLACES_API_KEY")
        self.base_url = "https://ssl.bing.com/api/maps/v1"

    async def scrape(
        self,
        query: str,
        location: str | None = None,
        limit: int = 100,
        **kwargs,
    ) -> list[ScrapedCompany]:
        """
        Search Bing Places for businesses matching query + location.

        Args:
            query: Business type (e.g., "plumber", "roofer")
            location: City, state, or "City, State" format
            limit: Max results to return

        Returns:
            List of ScrapedCompany objects
        """
        if self.api_key:
            return await self._scrape_api(query, location, limit)
        else:
            return await self._scrape_web(query, location, limit)

    async def _scrape_api(
        self, query: str, location: str | None, limit: int
    ) -> list[ScrapedCompany]:
        """Use Bing Places Search API (requires API key)."""
        companies = []

        # Bing Maps API endpoint
        url = f"{self.base_url}//search"
        params = {
            "q": f"{query} {location}" if location else query,
            "key": self.api_key,
            "$top": min(limit, 50),
            "responseFields": "places,name,address,phoneNumber,website,categories",
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.get(url, params=params)
            if resp.status_code != 200:
                return []

            data = resp.json()
            for place in data.get("places", [])[:limit]:
                company = self._parse_place(place)
                if company:
                    companies.append(company)

        return companies

    async def _scrape_web(
        self, query: str, location: str | None, limit: int
    ) -> list[ScrapedCompany]:
        """
        Web scrape Bing search results for business listings.
        More accessible than Bing Maps web interface.
        """
        companies = []
        search_query = f"{query} {location}" if location else query
        encoded_query = search_query.replace(" ", "+")

        # Bing organic search — more accessible than Maps
        url = f"https://www.bing.com/search?q={encoded_query}+business&count={min(limit, 20)}"

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/121.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br",
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-User": "?1",
            "Upgrade-Insecure-Requests": "1",
        }

        try:
            async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
                resp = await client.get(url, headers=headers)

            if resp.status_code != 200:
                return []

            companies = self._parse_html(resp.text, query, limit)

        except Exception:
            pass

        return companies[:limit]

    def _parse_place(self, place: dict[str, Any]) -> ScrapedCompany | None:
        """Parse a Bing Maps API place result."""
        name = place.get("name", "")
        if not name:
            return None

        address = place.get("address", {}) or {}
        loc = place.get("location", {}) or {}

        return ScrapedCompany(
            source="bing_places",
            source_id=place.get("id"),
            name=name,
            address=address.get("streetAddress", ""),
            city=address.get("locality", ""),
            state=address.get("adminDistrict", ""),
            zip_code=address.get("postalCode", ""),
            country=address.get("countryRegion", "US"),
            phone=place.get("phoneNumber"),
            website=place.get("website"),
            industry=place.get("categories", [None])[0] if place.get("categories") else None,
            raw_data=place,
        )

    def _parse_html(
        self, html: str, query: str, limit: int
    ) -> list[ScrapedCompany]:
        """
        Parse Bing search results HTML for business listings.
        Extracts from organic search results and any sidebar business cards.
        """
        from bs4 import BeautifulSoup

        companies = []
        soup = BeautifulSoup(html, "lxml")

        # Try Bing Maps sidebar cards first (for business queries)
        cards = soup.select("[data-business-id], .listingCard, .b_selistItem, [class*='BusinessCard']")
        for card in cards[:limit]:
            result = self._parse_bing_card(card, query)
            if result:
                companies.append(result)

        # Fallback: parse organic search result titles that look like businesses
        if len(companies) < 3:
            for item in soup.select(".b_algo h2 a, .b_ans h2 a, [class*=' listings'] a")[:limit]:
                try:
                    name = item.get_text(strip=True)
                    if not name or len(name) < 3 or "..." in name:
                        continue
                    # Skip non-business results
                    if any(kw in name.lower() for kw in ["wiki", "wikipedia", "youtube", "facebook fanpage", "twitter", "instagram"]):
                        continue

                    # Try to get snippet/address from nearby elements
                    container = item.find_parent(["div", "li", "article"])
                    snippet = ""
                    if container:
                        addr = container.select_one("[class*='addr'], [class*='address'], .b_subreg")
                        if addr:
                            snippet = addr.get_text(strip=True)

                    city = ""
                    state = ""
                    if snippet:
                        parts = [p.strip() for p in snippet.split(",")]
                        if len(parts) >= 1:
                            city = parts[0]
                        if len(parts) >= 2:
                            state = parts[-1].split()[0] if parts[-1] else ""

                    if not city and not state:
                        continue

                    companies.append(
                        ScrapedCompany(
                            source="bing_places",
                            name=name,
                            city=city,
                            state=state,
                            phone="",
                            industry=query,
                        )
                    )
                except Exception:
                    continue

        return companies

    def _parse_bing_card(self, card, query: str) -> ScrapedCompany | None:
        """Parse a Bing business card element."""
        try:
            name_el = card.select_one(
                "[class*='name'], [class*='title'], .busName, [itemprop='name']"
            )
            addr_el = card.select_one(
                "[class*='address'], .b_localAddr, [itemprop='address']"
            )
            phone_el = card.select_one(
                "[class*='phone'], .b_phtel, [itemprop='telephone']"
            )
            website_el = card.select_one("a[href*='website']")

            name = name_el.get_text(strip=True) if name_el else ""
            if not name:
                return None

            address_text = addr_el.get_text(strip=True) if addr_el else ""
            parts = [p.strip() for p in address_text.split(",")]
            city = parts[0] if len(parts) > 0 else ""
            state_zip = parts[1] if len(parts) > 1 else ""
            state = ""
            zip_code = ""
            if state_zip:
                tokens = state_zip.split()
                if len(tokens) >= 2 and len(tokens[-1]) == 5:
                    zip_code = tokens[-1]
                    state = " ".join(tokens[:-1])
                elif len(tokens) == 1 and len(tokens[0]) <= 2:
                    state = tokens[0]

            phone = phone_el.get_text(strip=True) if phone_el else ""
            website = website_el.get("href") if website_el else None

            return ScrapedCompany(
                source="bing_places",
                name=name,
                address=address_text,
                city=city,
                state=state,
                zip_code=zip_code,
                phone=phone,
                website=website,
                industry=query,
            )
        except Exception:
            return None
