"""LangGraph workflow state — Pydantic model for type-safe state management."""

from __future__ import annotations

from datetime import datetime
from typing import Any, TypedDict

from pydantic import BaseModel, Field


class AgentLogEntry(BaseModel):
    agent: str
    action: str
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] | None = None


class WorkflowState(BaseModel):
    """Shared state across all LangGraph nodes."""

    # Job tracking
    job_id: str = ""
    status: str = "PENDING"  # PENDING, RUNNING, WAITING_REVIEW, COMPLETED, FAILED
    progress: int = 0
    current_node: str = ""

    # Query
    raw_query: str = ""
    parsed_query: dict[str, Any] = Field(default_factory=dict)
    selected_channels: list[str] = Field(default_factory=list)

    # Data
    discovered_companies: list[dict[str, Any]] = Field(default_factory=list)
    enriched_leads: list[dict[str, Any]] = Field(default_factory=list)
    scored_leads: list[dict[str, Any]] = Field(default_factory=list)
    hot_leads: list[dict[str, Any]] = Field(default_factory=list)

    # Content
    generated_content: list[dict[str, Any]] = Field(default_factory=list)
    approved_content: list[str] = Field(default_factory=list)

    # Campaign
    campaign_id: str | None = None

    # Logs
    agent_logs: list[AgentLogEntry] = Field(default_factory=list)

    # Error
    error: str | None = None

    class Config:
        arbitrary_types_allowed = True


def initial_state(job_id: str, raw_query: str) -> WorkflowState:
    """Create initial workflow state."""
    return WorkflowState(
        job_id=job_id,
        raw_query=raw_query,
        status="RUNNING",
        current_node="query_interpreter",
    )
