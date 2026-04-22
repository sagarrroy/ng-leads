"""Vibe Lead Generator — FastMCP Server.

Exposes lead generation tools to Claude Code, Cursor, and any MCP-compatible client.
Run: fastmcp dev mcp-server/src/server.py
Connect: Claude Code → Settings → MCP Servers → Add Server
"""

from __future__ import annotations

import httpx
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("vibe-lead-generator")


# ─── Client to the FastAPI backend ────────────────────────────────────────────

BACKEND_URL = "http://localhost:8000"


async def call_backend(path: str, method: str = "GET", json_data: dict | None = None) -> dict:
    """Call the FastAPI backend."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        if method == "GET":
            resp = await client.get(f"{BACKEND_URL}{path}")
        elif method == "POST":
            resp = await client.post(f"{BACKEND_URL}{path}", json=json_data)
        else:
            raise ValueError(f"Unknown method: {method}")
        resp.raise_for_status()
        return resp.json()


# ─── Discovery Tools ───────────────────────────────────────────────────────────

@mcp.tool()
async def scrape_directory(
    category: str,
    location: str,
    state: str | None = None,
    country: str = "US",
    limit: int = 100,
) -> dict:
    """
    Scrape a business directory (Bing Places, Yelp, BBB) by category and location.

    Args:
        category: Business category (e.g., "plumber", "roofer", "real estate agent")
        location: City or zip code
        state: Two-letter state code (e.g., "TX", "CA")
        country: Country code (default: US)
        limit: Maximum number of results (1-500)

    Returns:
        List of businesses with name, address, phone, website, reviews
    """
    return await call_backend(
        "/api/tools/scrape_directory",
        method="POST",
        json_data={
            "category": category,
            "location": location,
            "state": state,
            "country": country,
            "limit": limit,
        },
    )


@mcp.tool()
async def scrape_website(url: str) -> dict:
    """
    Check if a website exists and extract basic information.

    Args:
        url: Website URL to check

    Returns:
        { exists: bool, has_website: bool, title: str | null, tech_stack: list }
    """
    return await call_backend(
        "/api/tools/scrape_website",
        method="POST",
        json_data={"url": url},
    )


@mcp.tool()
async def search_gov_records(
    state: str,
    license_type: str | None = None,
    name: str | None = None,
    limit: int = 50,
) -> dict:
    """
    Search government databases for business records.
    Currently supports: State contractor/occupational license databases.

    Args:
        state: Two-letter state code (TX, CA, FL, etc.)
        license_type: Type of license (e.g., "plumbing", "electrical")
        name: Business or owner name to search
        limit: Maximum results

    Returns:
        List of business records with license info, owner, address
    """
    return await call_backend(
        "/api/tools/search_gov_records",
        method="POST",
        json_data={
            "state": state,
            "license_type": license_type,
            "name": name,
            "limit": limit,
        },
    )


@mcp.tool()
async def search_news(
    query: str,
    days_back: int = 30,
    source: str | None = None,
) -> dict:
    """
    Search news for funding announcements, hiring surges, product launches.

    Args:
        query: Search query (e.g., "Series A funding Austin")
        days_back: How many days to search back (1-365)
        source: Specific source (gdelt, newsapi, crunchbase)

    Returns:
        List of news articles with headline, source, date, companies mentioned
    """
    return await call_backend(
        "/api/tools/search_news",
        method="POST",
        json_data={"query": query, "days_back": days_back, "source": source},
    )


@mcp.tool()
async def get_reddit_signals(
    subreddit: str,
    keywords: list[str] | None = None,
    limit: int = 25,
) -> dict:
    """
    Monitor a subreddit for buying intent questions.

    Args:
        subreddit: Subreddit name (without r/, e.g., "smallbusiness")
        keywords: Keywords that indicate buying intent
        limit: Maximum posts to analyze

    Returns:
        List of posts with title, score, comments, sentiment, signal strength
    """
    return await call_backend(
        "/api/tools/get_reddit_signals",
        method="POST",
        json_data={"subreddit": subreddit, "keywords": keywords, "limit": limit},
    )


# ─── Enrichment Tools ───────────────────────────────────────────────────────────

@mcp.tool()
async def find_leads(
    industry: str | None = None,
    location: str | None = None,
    signals: list[str] | None = None,
    warmth_min: int = 41,
    limit: int = 50,
) -> dict:
    """
    Find leads matching criteria from all available sources.

    Args:
        industry: Target industry (e.g., "plumbing", "real estate", "SaaS")
        location: City, state, or zip code
        signals: List of signal types to filter by (e.g., ["NO_WEBSITE", "STRONG_REVIEWS"])
        warmth_min: Minimum warmth tier (0-100, default 41=WARM+)
        limit: Maximum leads to return

    Returns:
        List of leads with scores, signals, and enrichment data
    """
    return await call_backend(
        "/api/tools/find_leads",
        method="POST",
        json_data={
            "industry": industry,
            "location": location,
            "signals": signals,
            "warmth_min": warmth_min,
            "limit": limit,
        },
    )


@mcp.tool()
async def enrich_lead(lead_id: str) -> dict:
    """
    Enrich a single lead with full contact data.

    Args:
        lead_id: Lead ID to enrich

    Returns:
        Enriched lead data: email, phone, LinkedIn, company info
    """
    return await call_backend(f"/api/tools/enrich_lead/{lead_id}", method="POST")


@mcp.tool()
async def enrich_bulk(lead_ids: list[str]) -> dict:
    """
    Bulk enrich multiple leads with contact data.

    Args:
        lead_ids: List of lead IDs to enrich

    Returns:
        Map of lead_id → enriched data
    """
    return await call_backend(
        "/api/tools/enrich_bulk", method="POST", json_data={"lead_ids": lead_ids}
    )


@mcp.tool()
async def verify_email(email: str) -> dict:
    """
    Verify email deliverability.

    Args:
        email: Email address to verify

    Returns:
        { valid: bool, deliverable: bool, risk: str, reason: str }
    """
    return await call_backend(
        "/api/tools/verify_email", method="POST", json_data={"email": email}
    )


@mcp.tool()
async def find_owner_contact(
    company_name: str,
    state: str | None = None,
) -> dict:
    """
    Find owner contact info from state business records.

    Args:
        company_name: Name of the company
        state: Two-letter state code

    Returns:
        { owner_name: str, email: str | null, phone: str | null }
    """
    return await call_backend(
        "/api/tools/find_owner_contact",
        method="POST",
        json_data={"company_name": company_name, "state": state},
    )


# ─── Scoring Tools ─────────────────────────────────────────────────────────────

@mcp.tool()
async def score_lead(lead_id: str) -> dict:
    """
    Score a single lead across ICP fit, signal strength, and engagement.

    Args:
        lead_id: Lead ID to score

    Returns:
        { icp_fit_score, signal_score, engagement_score, composite_score, warmth_tier }
    """
    return await call_backend(f"/api/tools/score_lead/{lead_id}", method="POST")


@mcp.tool()
async def score_leads_bulk(lead_ids: list[str]) -> dict:
    """
    Bulk score leads (up to 10,000/sec via Groq).

    Args:
        lead_ids: List of lead IDs to score

    Returns:
        List of scores for each lead
    """
    return await call_backend(
        "/api/tools/score_leads_bulk", method="POST", json_data={"lead_ids": lead_ids}
    )


@mcp.tool()
async def get_signals(company_id: str) -> dict:
    """
    Get all signals detected for a company.

    Args:
        company_id: Company ID

    Returns:
        List of signals with type, source, warmth_score, confidence
    """
    return await call_backend(f"/api/tools/get_signals/{company_id}", method="GET")


@mcp.tool()
async def get_hot_leads(
    campaign_id: str | None = None,
    warmth_min: int = 66,
    limit: int = 50,
) -> dict:
    """
    Get leads in HOT or ON_FIRE warmth tier.

    Args:
        campaign_id: Optional campaign filter
        warmth_min: Minimum warmth (default 66=HOT)
        limit: Maximum results

    Returns:
        List of hot leads with scores and signals
    """
    return await call_backend(
        "/api/tools/get_hot_leads",
        method="POST",
        json_data={"campaign_id": campaign_id, "warmth_min": warmth_min, "limit": limit},
    )


# ─── Content Tools ─────────────────────────────────────────────────────────────

@mcp.tool()
async def generate_email(
    lead_id: str,
    signal_ids: list[str] | None = None,
    tone: str = "friendly",
) -> dict:
    """
    Generate a personalized email for a lead.

    Args:
        lead_id: Lead ID to generate email for
        signal_ids: Specific signals to reference in the email
        tone: Email tone (formal, casual, friendly)

    Returns:
        { subject, body, hook, quality_score }
    """
    return await call_backend(
        "/api/tools/generate_email",
        method="POST",
        json_data={"lead_id": lead_id, "signal_ids": signal_ids, "tone": tone},
    )


@mcp.tool()
async def generate_variants(
    base_email: dict,
    lead_id: str,
    variant_count: int = 3,
) -> dict:
    """
    Generate A/B/C/D variants of an email with different angles.

    Args:
        base_email: Base email { subject, body }
        lead_id: Lead ID
        variant_count: Number of variants (1-5)

    Returns:
        List of variants with angle, subject, body
    """
    return await call_backend(
        "/api/tools/generate_variants",
        method="POST",
        json_data={"base_email": base_email, "lead_id": lead_id, "variant_count": variant_count},
    )


@mcp.tool()
async def train_style(samples: list[str], name: str = "default") -> dict:
    """
    Train a style profile from email samples.

    Args:
        samples: List of 3-10 example emails
        name: Name for the style profile

    Returns:
        { style_id, voice, patterns, sample_count }
    """
    return await call_backend(
        "/api/tools/train_style",
        method="POST",
        json_data={"samples": samples, "name": name},
    )


@mcp.tool()
async def score_content(content_id: str) -> dict:
    """
    Score the quality of generated content.

    Args:
        content_id: Generated content ID

    Returns:
        { quality_score: 0-100, issues: list[str], recommendation: str }
    """
    return await call_backend(f"/api/tools/score_content/{content_id}", method="POST")


# ─── Campaign Tools ────────────────────────────────────────────────────────────

@mcp.tool()
async def create_campaign(
    name: str,
    icp_config: dict,
    channels: list[str] | None = None,
    tone: str = "friendly",
) -> dict:
    """
    Create a new outreach campaign.

    Args:
        name: Campaign name
        icp_config: ICP configuration { industries, size, location, signals }
        channels: Channels to use (email, linkedin, sms)
        tone: Outreach tone

    Returns:
        { campaign_id, name, status: "DRAFT" }
    """
    return await call_backend(
        "/api/campaigns",
        method="POST",
        json_data={"name": name, "icp_config": icp_config, "channels": channels, "tone": tone},
    )


@mcp.tool()
async def launch_campaign(campaign_id: str) -> dict:
    """
    Launch a campaign — sends approved content to leads.

    Args:
        campaign_id: Campaign to launch

    Returns:
        { campaign_id, status: "ACTIVE", leads_queued }
    """
    return await call_backend(
        f"/api/campaigns/{campaign_id}/launch", method="POST", json_data={}
    )


@mcp.tool()
async def get_campaign_status(campaign_id: str) -> dict:
    """
    Get campaign statistics.

    Args:
        campaign_id: Campaign ID

    Returns:
        { sent, delivered, opened, replied, bounced, reply_rate }
    """
    return await call_backend(f"/api/campaigns/{campaign_id}", method="GET")


# ─── Workflow Tools ─────────────────────────────────────────────────────────────

@mcp.tool()
async def run_research(
    query: str,
    channels: list[str] | None = None,
    limit: int = 100,
) -> dict:
    """
    Start a full research workflow: discover → enrich → score → generate content.

    Args:
        query: Natural language query (e.g., "plumbers without websites in Austin TX")
        channels: Specific channels to search
        limit: Maximum leads to find

    Returns:
        { job_id, status: "RUNNING" }
    """
    return await call_backend(
        "/api/workflow/research",
        method="POST",
        json_data={"query": query, "channels": channels, "limit": limit},
    )


@mcp.tool()
async def get_workflow_status(job_id: str) -> dict:
    """
    Get the status of a workflow job.

    Args:
        job_id: Workflow job ID

    Returns:
        { job_id, status, progress: 0-100, current_node, agent_logs }
    """
    return await call_backend(f"/api/workflow/{job_id}", method="GET")


@mcp.tool()
async def approve_content(content_ids: list[str]) -> dict:
    """
    Approve generated content for sending.

    Args:
        content_ids: List of content IDs to approve

    Returns:
        { approved: count, content_ids }
    """
    return await call_backend(
        "/api/tools/approve_content",
        method="POST",
        json_data={"content_ids": content_ids},
    )


@mcp.tool()
async def pause_campaign(campaign_id: str) -> dict:
    """Pause an active campaign."""
    return await call_backend(f"/api/campaigns/{campaign_id}/pause", method="POST")


@mcp.tool()
async def resume_campaign(campaign_id: str) -> dict:
    """Resume a paused campaign."""
    return await call_backend(f"/api/campaigns/{campaign_id}/resume", method="POST")


if __name__ == "__main__":
    mcp.run(transport="stdio")
