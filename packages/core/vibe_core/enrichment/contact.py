"""Contact enrichment — find owner name, email, phone from state records."""

from __future__ import annotations

from typing import Any


async def enrich_contact(company_name: str, domain: str | None = None, state: str | None = None) -> dict[str, Any]:
    """
    Find contact info for a company owner using state business records.

    Uses:
    - Secretary of State business search APIs
    - State contractor license databases
    - OpenCorporates free API
    """
    # TODO: Wire up to actual state APIs
    # TX: https://direct.sos.state.tx.us/api/
    # CA: https://bizfileonline.sos.ca.gov/
    # FL: https://search.sunbiz.org/

    return {
        "owner_name": None,
        "owner_email": None,
        "owner_phone": None,
        "source": "state_records",
    }
