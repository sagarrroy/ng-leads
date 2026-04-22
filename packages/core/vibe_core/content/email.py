"""Email generation via Claude."""

from __future__ import annotations

from typing import Any

from vibe_core.ai import AIRouter


async def generate_email(
    router: AIRouter,
    lead: dict[str, Any],
    signals: list[dict[str, Any]],
    tone: str = "friendly",
    style_profile: dict | None = None,
) -> dict[str, Any]:
    """Generate a personalized email for a lead."""
    result = await router.complete(
        "generate_email",
        [
            {
                "role": "user",
                "content": f"""Generate a personalized cold email.

Lead:
- Name: {lead.get('first_name', '')} {lead.get('last_name', '')}
- Title: {lead.get('title', 'Unknown')}
- Company: {lead.get('company_name', 'their company')}

Signals (use 1-2 most compelling):
{chr(10).join(f'- {s.get("headline", "")}' for s in signals[:3])}

Tone: {tone}

Return JSON:
{{ "subject": "...", "body": "...", "hook": "...", "reasoning": "..." }}""",
            }
        ],
        system="You are an expert B2B cold email copywriter. Respond with valid JSON only.",
    )

    if hasattr(result, "content"):
        import json as _json
        try:
            return _json.loads(result.content)
        except Exception:
            return {"subject": "", "body": str(result.content), "hook": "", "reasoning": "parse_error"}
    return {"subject": "", "body": "", "hook": "", "reasoning": "no_result"}


async def generate_email_variants(
    router: AIRouter,
    lead: dict[str, Any],
    base_email: dict[str, Any],
    variant_count: int = 3,
) -> list[dict[str, Any]]:
    """Generate A/B/C variants of an email with different angles."""
    result = await router.complete(
        "generate_email_variants",
        [
            {
                "role": "user",
                "content": f"""Generate {variant_count} email variants for:
Lead: {lead.get('first_name', '')} {lead.get('last_name', '')}
Base subject: {base_email.get('subject', '')}
Base body: {base_email.get('body', '')}

Angles: social_proof, urgency, curiosity (one per variant).

Return JSON: {{ "variants": [{{ "variant": "A", "angle": "...", "subject": "...", "body": "..." }}] }}""",
            }
        ],
    )

    if hasattr(result, "content"):
        import json as _json
        try:
            data = _json.loads(result.content)
            return data.get("variants", [])
        except Exception:
            return []
    return []
