"""Channel Selector node — routes to appropriate discovery channels."""

from __future__ import annotations

from datetime import datetime

from .state import AgentLogEntry, WorkflowState

# Channel → source mapping
CHANNEL_SOURCES: dict[str, list[str]] = {
    "bing_places": ["bing_places"],
    "state_license": ["state_license"],
    "yelp": ["yelp"],
    "bbb": ["bbb"],
    "g2": ["g2_reviews"],
    "reddit": ["reddit"],
    "github": ["github"],
    "crunchbase": ["crunchbase"],
    "usaspending": ["usaspending"],
    "ustpo": ["ustpo"],
    "news": ["gdelt", "newsapi"],
}


def _infer_channels(parsed_query: dict) -> list[str]:
    """Infer which channels to use based on the parsed query."""
    explicit = parsed_query.get("channels", [])
    if explicit:
        return explicit

    signals = parsed_query.get("signals", [])
    channels = set()

    # Signal → channel mapping
    if any(s in signals for s in ["FUNDING_ROUND", "ACQUISITION", "EXPANSION"]):
        channels.update(["crunchbase", "news"])
    if any(s in signals for s in ["HIRING_SURGE", "LEADERSHIP_CHANGE"]):
        channels.update(["linkedin", "github"])
    if any(s in signals for s in ["GOVT_CONTRACT"]):
        channels.update(["usaspending"])
    if any(s in signals for s in ["PATENT_FILING"]):
        channels.update(["ustpo"])
    if any(s in signals for s in ["NO_WEBSITE", "STRONG_REVIEWS", "LICENSE_ACTIVE"]):
        channels.update(["bing_places", "state_license", "yelp", "bbb"])
    if any(s in signals for s in ["G2_NEGATIVE_REVIEW", "G2_CATEGORY_RESEARCH"]):
        channels.update(["g2"])
    if any(s in signals for s in ["REDDIT_QUESTION"]):
        channels.update(["reddit"])

    # Default channels if nothing matched
    if not channels:
        channels.update(["bing_places", "state_license"])

    return list(channels)


async def run(state: WorkflowState) -> WorkflowState:
    """Select which discovery channels to use based on the query."""
    logs = list(state.agent_logs)
    parsed = state.parsed_query

    selected = _infer_channels(parsed)
    logs.append(AgentLogEntry(
        agent="channel_selector",
        action="selecting",
        message=f"Selected channels: {', '.join(selected)}",
        timestamp=datetime.utcnow(),
        metadata={"channels": selected},
    ))

    return WorkflowState(
        **state.model_dump(),
        selected_channels=selected,
        progress=20,
        current_node="research",
        agent_logs=logs,
    )
