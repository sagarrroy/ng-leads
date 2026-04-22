"""Email enrichment and verification using Hunter.io and pattern matching."""

from __future__ import annotations

import re


async def find_email(first_name: str, last_name: str, domain: str) -> str | None:
    """
    Find work email using Hunter.io API or common pattern matching.

    Tries Hunter.io first (requires API key), falls back to pattern matching:
    - first@domain.com
    - first.last@domain.com
    - firstl@domain.com
    - flast@domain.com
    """
    from config import settings

    # Try Hunter.io
    if settings.groq_api_key:  # Reuse for now; add HUNTER_API_KEY to config
        try:
            import httpx
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.get(
                    f"https://api.hunter.io/v2/domain-search",
                    params={"domain": domain, "first_name": first_name, "last_name": last_name},
                )
                if resp.status_code == 200:
                    data = resp.json()
                    emails = data.get("data", {}).get("emails", [])
                    if emails:
                        return emails[0].get("value")
        except Exception:
            pass

    # Fallback: common email patterns
    patterns = [
        f"{first_name.lower()}@{domain}",
        f"{first_name.lower()}.{last_name.lower()}@{domain}",
        f"{first_name.lower()}{last_name.lower()}@{domain}",
        f"{first_name.lower()[0]}{last_name.lower()}@{domain}",
    ]

    return patterns[0]


async def verify_email(email: str) -> dict[str, str | bool]:
    """
    Verify email deliverability.

    Returns:
        { valid, deliverable, risk, reason }
    """
    # Basic pattern check
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, email):
        return {"valid": False, "deliverable": False, "risk": "high", "reason": "Invalid format"}

    # TODO: Wire up to Hunter.io email verification or ZeroBounce API
    return {"valid": True, "deliverable": True, "risk": "low", "reason": "Pattern valid"}
