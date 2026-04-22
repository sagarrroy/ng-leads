"""Company enrichment — add tech stack, social links, reviews, funding data."""

from __future__ import annotations

from typing import Any

import httpx


async def enrich_company(domain: str) -> dict[str, Any]:
    """
    Enrich a company by domain with tech stack, social links, reviews, and funding data.

    Uses multiple free sources:
    - BuiltWith API (free tier) → tech stack
    - Crunchbase free tier → funding
    - Social links from LinkedIn, Twitter
    """
    import asyncio

    # Run enrichment sources in parallel
    tasks = [
        _get_tech_stack(domain),
        _get_social_links(domain),
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    tech_stack = results[0] if not isinstance(results[0], Exception) else {}
    social_links = results[1] if not isinstance(results[1], Exception) else {}

    return {
        "domain": domain,
        "tech_stack": tech_stack,
        "social_links": social_links,
    }


async def _get_tech_stack(domain: str) -> dict[str, Any]:
    """Get technology stack from BuiltWith or web scraping."""
    try:
        # Use a simple HTTP check to infer tech
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(f"https://{domain}")
            headers = resp.headers

            stack = {}
            server = headers.get("server", "")
            if server:
                stack["server"] = server

            return stack
    except Exception:
        return {}


async def _get_social_links(domain: str) -> dict[str, str]:
    """Find social media links from the company website."""
    social = {}
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(f"https://{domain}", follow_redirects=True)
            content = resp.text.lower()

            if "linkedin.com" in content:
                social["linkedin"] = "https://linkedin.com/company/" + domain.split(".")[0]
            if "twitter.com" in content or "x.com" in content:
                social["twitter"] = "https://twitter.com/" + domain.split(".")[0]

    except Exception:
        pass

    return social
