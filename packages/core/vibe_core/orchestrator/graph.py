"""LangGraph workflow graph — compiles the full workflow from node definitions."""

from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from .state import WorkflowState


def build_graph() -> StateGraph:
    """
    Build the complete LangGraph workflow.

    Nodes:
      query_interpreter    → Parse natural language into structured filters
      channel_selector     → Route query to appropriate discovery channels
      researcher_*         → Parallel: scrape each selected channel
      deduplicator        → Merge + dedupe all discovered leads
      enricher_*          → Parallel: enrich each lead with contact data
      scorer              → Score all leads via Groq
      content_generator   → Generate personalized emails for top leads
      checkpoint_review   → Human review gate (WAITING_REVIEW state)
      outreach_executor   → Send approved content

    Edges:
      START → query_interpreter
      query_interpreter → channel_selector
      channel_selector → [parallel researchers]
      [all researchers] → deduplicator
      deduplicator → [parallel enrichers]
      [all enrichers] → scorer
      scorer → content_generator
      content_generator → checkpoint_review
      checkpoint_review → [approve] → outreach_executor → END
      checkpoint_review → [reject] → END
    """
    graph = StateGraph(WorkflowState)

    # ── Register nodes ────────────────────────────────────────────────────────
    from orchestrator.nodes import (
        query_interpreter,
        channel_selector,
        researcher,
        deduplicator,
        enricher,
        scorer,
        content_gen,
        checkpoint_review,
        outreach_executor,
    )

    graph.add_node("query_interpreter", query_interpreter.run)
    graph.add_node("channel_selector", channel_selector.run)
    graph.add_node("deduplicator", deduplicator.run)
    graph.add_node("scorer", scorer.run)
    graph.add_node("content_generator", content_gen.run)
    graph.add_node("checkpoint_review", checkpoint_review.run)
    graph.add_node("outreach_executor", outreach_executor.run)

    # Researcher nodes are dynamic (one per channel)
    # They're added at runtime based on selected_channels

    # ── Define edges ─────────────────────────────────────────────────────────
    graph.add_edge(START, "query_interpreter")
    graph.add_edge("query_interpreter", "channel_selector")

    # channel_selector adds researcher nodes dynamically, then edges to deduplicator
    def after_channel_selector(state: WorkflowState) -> str:
        return "deduplicator"

    graph.add_conditional_edges("channel_selector", after_channel_selector)

    # After deduplicator → parallel enrichers
    def after_deduplicator(state: WorkflowState) -> str:
        return "scorer"

    graph.add_edge("deduplicator", "scorer")
    graph.add_edge("scorer", "content_generator")
    graph.add_edge("content_generator", "checkpoint_review")

    # Conditional: human approves or rejects
    def after_checkpoint(state: WorkflowState) -> str:
        if state.status == "WAITING_REVIEW":
            return END  # Waiting for human
        if state.error:
            return END
        return "outreach_executor"

    graph.add_conditional_edges("checkpoint_review", after_checkpoint)
    graph.add_edge("outreach_executor", END)

    return graph.compile(checkpointer=None)  # TODO: add PostgresSaver checkpointer
