# Lead Generator: Strategic Synthesis & Requirements

## Project Vision
A production-grade, agentic lead generation platform that combines Apify's web scraping infrastructure with vibe prospecting's signal-driven methodology to generate warm, high-probability-of-reply leads. Built to be better, faster, and more comprehensive than existing solutions. Target: 15-40%+ reply rates through deep signal-driven personalization.

## What We're Building

A multi-agent research and outreach system that:
1. **Agents discover companies** showing buying signals (funding, hiring, tech changes, expansions)
2. **Agents deep-research** each prospect (company, people, recent news, pain points)
3. **Agents score warmth** based on signal recency + type + context
4. **Agents generate hyper-personalized** outreach content referencing specific current data
5. **Agents can execute** outreach (via integrations) or output ready-to-send content
6. **Agents learn** from outcomes to refine future scoring and content generation

## Architecture Decision: MCP Server + Standalone App

### Why Both (Recommended)

**MCP Server** — serves as the AI integration layer:
- Enables prospecting directly from Claude Code, Cursor, Windsurf, and any MCP-compatible AI client
- Reusable across any AI tool the user works in daily
- Native tool-calling — the model uses your lead gen tools without leaving its workflow
- Best for: quick lookups, research tasks, inline content generation

**Standalone Application** — the full platform experience:
- Full UI with campaign management, lead management, analytics
- Scheduling, automation, multi-step workflows
- Team collaboration features
- Web-based dashboard (can run locally or deploy)
- Best for: campaign orchestration, batch processing, reporting, outreach execution

### Architecture
```
┌─────────────────────────────────────────────────────┐
│  STANDALONE APP (Next.js + Prisma + SQLite/PG)     │
│  - Web UI: campaigns, leads, analytics              │
│  - Task runner: background job processing           │
│  - Storage: structured data, leads, content          │
│  - Integrations: email sending, LinkedIn, etc.      │
├─────────────────────────────────────────────────────┤
│  MCP SERVER (TypeScript)                            │
│  - Exposes tools to any MCP-compatible AI client   │
│  - Can be run locally or deployed                   │
│  - CLI mode for standalone use                      │
└─────────────────────────────────────────────────────┘
         │
         ▼ (shared core)
┌─────────────────────────────────────────────────────┐
│  CORE ENGINE (TypeScript/Node.js)                  │
│  - Multi-agent research orchestrator                │
│  - Signal detection engine                          │
│  - Lead scoring algorithm                           │
│  - Content generation engine                        │
│  - Crawler/scraper integrations (Crawlee, Apify)   │
└─────────────────────────────────────────────────────┘
```

### Separation of Concerns
- **Core engine** is shared between MCP server and standalone app
- **MCP server** exposes a lightweight tool interface to AI models
- **Standalone app** provides UI, persistence, scheduling, and execution capabilities
- Both can be deployed independently or together

### Deployment Options
1. **Local dev**: MCP server runs locally, standalone app runs locally
2. **Cloud**: MCP server + app deployed to a VPS/cloud provider
3. **Open source**: users deploy their own instances

## Tech Stack Decision

### Primary Stack
- **Language**: TypeScript (full-stack)
- **Runtime**: Node.js 20+ (or Bun for performance)
- **Web Framework**: Next.js 15 (App Router) — for the standalone app
- **Database**: SQLite for local/dev (via better-sqlite3), PostgreSQL for production
- **ORM**: Prisma
- **Agent Framework**: LangGraph or custom multi-agent orchestrator
- **Crawler**: Crawlee (Apify's open-source SDK) for self-hosted scraping
- **AI**: Claude API (primary) + OpenAI (fallback) for content generation

### Key Libraries
- `crawlee` — web scraping and browser automation
- `@modelcontextprotocol/sdk` — MCP server implementation
- `langgraph` — multi-agent orchestration
- `ai` (Vercel SDK) or direct Anthropic SDK — AI model integration
- `puppeteer` / `playwright` — browser automation
- `nodemailer` — email sending (SMTP integration)
- `better-sqlite3` — local database
- `prisma` — ORM

### Alternative Considerations
- **Bun** vs **Node.js**: Bun is faster for I/O-bound tasks but ecosystem is smaller. Node.js is more battle-tested.
- **Python vs TypeScript**: Python has more mature ML/scrape tooling (Scrapy, Playwright, LangChain). But TypeScript gives unified codebase + MCP is TypeScript-native. Recommendation: TypeScript with Python subprocess calls for heavy scraping if needed.
- **Prisma vs Drizzle**: Drizzle is lighter and faster. Prisma has better DX and migration tooling. For this project, Prisma wins on developer experience.

## Feature Set

### Phase 1: Core Research Engine
- [ ] Multi-agent research orchestrator (planner + worker agents)
- [ ] Company signal detection (news, funding, hiring, tech)
- [ ] Contact discovery and enrichment
- [ ] Deep research on individual prospects
- [ ] Lead scoring based on vibe prospecting signals
- [ ] Structured lead output (JSON/database)

### Phase 2: Content Generation
- [ ] Hyper-personalized email generation from research data
- [ ] LinkedIn message generation
- [ ] Subject line optimization
- [ ] A/B variant generation
- [ ] Content style training (user provides examples → model learns)

### Phase 3: Outreach Execution
- [ ] Email sending via SMTP (integration with Instantly, Smartlead, etc.)
- [ ] Campaign management (sequence, timing, follow-ups)
- [ ] Reply detection and auto-response
- [ ] Email warmup integration

### Phase 4: Analytics & Learning
- [ ] Reply rate tracking
- [ ] Signal-to-conversion analysis
- [ ] A/B test performance
- [ ] Lead quality scoring over time
- [ ] Feedback loop: outcomes → signal scoring refinement

### Phase 5: Integrations & Ecosystem
- [ ] MCP server for AI client integration
- [ ] Webhook support for external tools
- [ ] API for programmatic access
- [ ] Browser extension (optional)
- [ ] Export to CSV/Google Sheets/Notion

## Why We Can Do It Better

1. **Signal quality**: Combine multiple data sources (jigsaw approach) vs single-provider
2. **Research depth**: Agentic multi-pass research (not just database lookup) for genuinely warm leads
3. **Content quality**: LLM-generated content from real research vs template mail-merge
4. **Speed**: Autonomous agents parallelize research across all leads simultaneously
5. **Learning**: Feedback loops that improve over time vs static scoring
6. **Open source**: Transparent, community-improved vs black-box proprietary tools
7. **MCP-first**: Native AI integration vs plugin hacks
8. **Cost**: Self-hosted scraping vs expensive proxy + scraping API bills

## Phase 6: Polish & Open Source (Week 15+)

### Phase 1: Internal development (user's use case)
### Phase 2: Clean up, document, publish to GitHub
### Phase 3: Community contributions, issue triage, feature roadmap

License: MIT (maximum adoption)

## Research Storage
All research files stored in `.planning/` directory:
- `apify-research.md` — Apify platform deep-dive
- `vibe-prospecting-research.md` — methodology and practitioners
- `agentic-landscape-research.md` — agentic tools, MCP, lead gen landscape
- `STRATEGIC_SYNTHESIS.md` — this file
- `IMPLEMENTATION_PLAN.md` — detailed build plan (to be created)