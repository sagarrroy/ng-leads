"""Query Interpreter node — parses natural language into structured filters."""

from __future__ import annotations

from datetime import datetime

from vibe_core.ai import AIRouter
from .state import AgentLogEntry, WorkflowState


async def run(state: WorkflowState, router: AIRouter) -> WorkflowState:
    """Parse the user's natural language query into structured filters."""
    logs = list(state.agent_logs)
    logs.append(AgentLogEntry(
        agent="query_interpreter",
        action="parsing",
        message=f"Parsing query: {state.raw_query}",
        timestamp=datetime.utcnow(),
    ))

    try:
        import json as _json

        result = await router.complete(
            "interpret_query",
            [
                {
                    "role": "user",
                    "content": f"""Parse this lead generation query into structured JSON filters.

Query: {state.raw_query}

Return ONLY valid JSON with this structure:
{{
  "industry": "plumber | real estate agent | roofer | etc.",
  "location": "Austin, TX | Houston | 78701",
  "state": "TX",
  "city": "Austin",
  "size": "1-10 | 11-50 | etc. (or null if not specified)",
  "signals": ["NO_WEBSITE", "STRONG_REVIEWS", etc.],
  "channels": ["bing_places", "state_license", etc.],
  "warmth_min": 66,
  "limit": 100
}}

Only extract what is explicitly mentioned. Use null for unspecified fields.""",
                }
            ],
        )

        if hasattr(result, "choices"):
            content = result.choices[0]["message"]["content"]
            parsed = _json.loads(content)
        else:
            parsed = {}

        logs.append(AgentLogEntry(
            agent="query_interpreter",
            action="done",
            message=f"Parsed: industry={parsed.get('industry')}, location={parsed.get('location')}, signals={parsed.get('signals')}",
            timestamp=datetime.utcnow(),
            metadata={"parsed": parsed},
        ))

        return WorkflowState(
            **state.model_dump(),
            parsed_query=parsed,
            progress=15,
            current_node="channel_selector",
            agent_logs=logs,
        )
    except Exception as e:
        logs.append(AgentLogEntry(
            agent="query_interpreter",
            action="error",
            message=f"Failed to parse query: {e}",
            timestamp=datetime.utcnow(),
        ))
        return WorkflowState(
            **state.model_dump(),
            status="FAILED",
            error=str(e),
            agent_logs=logs,
        )
