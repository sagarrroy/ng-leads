# Vibe Lead Generator — Implementation Plan

## Context

You want a production-grade, agentic lead generation platform that combines Apify's web scraping infrastructure with vibe prospecting's signal-driven methodology to generate warm leads with high reply probability. The goal is to build something better, faster, and more comprehensive than Apollo.io, Clay, or similar tools — and eventually open-source it.

The application also serves your website selling use case: write a query, generate warm leads with maximum reply probability using the same signal-driven, hyper-personalized approach.

---

## Architecture Decision: MCP Server + Standalone App (Both)

### Why Both

- **MCP Server**: Powers prospecting directly from Claude Code, Cursor, Windsurf, and any MCP-compatible AI client. Native tool-calling — use lead gen tools without leaving your AI workflow.
- **Standalone App**: Full web UI for campaign management, lead management, analytics, scheduling, batch processing, and outreach execution.
- Both share the same core engine.

### Architecture Diagram

```
┌─────────────────────────────────────────┐
│  STANDALONE APP (Next.js 15 + Prisma)   │
│  - Web UI: campaigns, leads, analytics  │
│  - Background job processing            │
│  - Outreach execution (SMTP/Integrations)│
├─────────────────────────────────────────┤
│  MCP SERVER (TypeScript)                │
│  - Tool interface for any MCP client    │
│  - Standalone CLI mode                  │
└─────────────────────────────────────────┘
         ▲ shared core
┌─────────────────────────────────────────┐
│  CORE ENGINE (TypeScript)               │
│  - Multi-agent research orchestrator    │
│  - Signal detection engine              │
│  - Lead scoring algorithm               │
│  - Content generation engine           │
│  - Crawlee crawler integration          │
└─────────────────────────────────────────┘
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | TypeScript (full-stack) |
| Runtime | Node.js 20+ |
| Web Framework | Next.js 15 (App Router) |
| Database | SQLite (dev) → PostgreSQL (prod) via Prisma |
| Agent Framework | Custom planner-worker orchestrator + Claude SDK |
| Crawler | Crawlee (Apify's open-source SDK) |
| AI | Claude API (primary) via `@anthropic-ai/sdk` |
| MCP | `@modelcontextprotocol/sdk` |

**Decision**: TypeScript throughout because MCP is TypeScript-native, and a unified codebase simplifies open-sourcing. Python subprocess calls for heavy ML tasks if needed.

---

## Project Structure (Monorepo)

```
lead-generator/
├── package.json                 # Workspace root
├── tsconfig.base.json          # Base TypeScript config
├── .env.example                # Environment template
├── docker-compose.yml          # PostgreSQL + Next.js dev
├── packages/
│   └── core/
│       ├── src/
│       │   ├── agents/         # Multi-agent system
│       │   │   ├── orchestrator.ts
│       │   │   ├── planner/    # PlannerAgent, tools, prompt
│       │   │   └── workers/    # WebSearch, CompanyResearch, ContactDiscovery, Content
│       │   ├── signals/        # Signal detection engine
│       │   │   ├── SignalEngine.ts
│       │   │   └── detectors/  # Funding, Hiring, TechChange, News, Expansion
│       │   ├── scoring/        # Lead scoring (signal + ICP + engagement + composite)
│       │   ├── crawler/        # Crawlee integration, playwright config
│       │   ├── content/        # Email, LinkedIn, SubjectLine, Variant generators
│       │   ├── storage/        # Prisma repos (Company, Lead, Signal, Campaign, Content)
│       │   ├── outreach/       # EmailSender, SequenceManager, ReplyDetector
│       │   ├── types/         # Shared interfaces
│       │   └── utils/         # Logger, config, rate limiter
│       └── tests/
├── app/                        # Next.js 15 standalone application
│   ├── prisma/schema.prisma    # Database schema
│   ├── src/
│   │   ├── app/                # Pages (dashboard, leads, campaigns, analytics, settings)
│   │   ├── components/         # shadcn/ui + domain components
│   │   └── lib/                # Prisma client, auth, utils
└── mcp-server/                 # MCP server (TypeScript, standalone)
    └── src/
        ├── server.ts          # MCP server class
        └── tools/             # 16 tools exposed to AI clients
```

---

## Database Schema (Prisma)

Core entities designed around vibe prospecting: **signals are first-class citizens**.

| Model | Purpose |
|---|---|
| `User` | Auth + API keys |
| `Company` | Domain, name, industry, size, funding, techStack, metadata |
| `Signal` | companyId, type (FUNDING/HIRING/TECH_CHANGE/NEWS/EXPANSION/etc), source, headline, confidence, urgency, rawData |
| `Lead` | companyId, contact details, ICP fit, signal score, engagement score, composite score, warmth tier, status |
| `ResearchJob` | type, status, progress, agentLogs, result |
| `GeneratedContent` | leadId, type (EMAIL/LINKEDIN/SUBJECT), content, subject, variants, qualityScore, approved |
| `Campaign` | name, status, targetCriteria, sendingDomain, dailyLimit, sequenceSteps |
| `CampaignLead` | campaignId, leadId, sequenceStep, status (PENDING→SENT→DELIVERED→OPENED→REPLIED) |
| `EmailEvent` | leadId, campaignId, eventType, timestamp |
| `SignalConversion` | signalId, leadId, converted, revenue |
| `ContentStyle` | userId, samples, learnedPatterns |

### Signal Weights (Initial Calibration)

| Signal Type | Base Warmth | Recency Decay | Urgency Multiplier |
|---|---|---|---|
| FUNDING | 75 | -2 pts/day after 30d | 1.5x if < 60 days |
| HIRING_SURGE | 60 | -1.5 pts/day after 45d | 1.3x if growth role |
| TECH_CHANGE | 55 | -1 pt/day after 60d | 1.2x if competing tool |
| NEWS | 50 | -2 pts/day after 14d | 1.4x if negative |
| EXPANSION | 70 | -1.5 pts/day after 90d | 1.2x |
| LEADERSHIP | 65 | -2 pts/day after 30d | 1.3x |
| PAIN_POINT | 80 | -0.5 pts/day | 1.6x |

### Warmth Tier Thresholds (Composite Score 0-100)

- **ICE_COLD**: 0-15
- **COLD**: 16-40
- **WARM**: 41-65
- **HOT**: 66-85
- **ON_FIRE**: 86-100

---

## Multi-Agent Architecture

### Planner-Worker Pattern (Anthropic's approach)

```
User query
    │
    ▼
PlannerAgent (Claude SDK)
    │
    ├── Decomposes into typed ResearchTasks
    ├── Spawns WorkerAgents in parallel (max 5 concurrent)
    ├── Monitors progress via event bus
    └── Synthesizes worker outputs → Lead records
    │
    ▼
WorkerAgents (specialized Claude sessions)
    │
    ├── WebSearchWorker      — search for companies, signals, news
    ├── CompanyResearchWorker — deep-dive company pages, LinkedIn
    ├── ContactDiscoveryWorker — find contacts, verify emails
    └── ContentWorker        — generate outreach from research
    │
    ▼
Result → Stored in DB → Signal/Lead/Content records
```

### Planner Tools (LLM function-calling)

1. `create_research_task` — spawn a worker task
2. `query_lead_database` — search existing leads/companies
3. `get_signal_history` — retrieve company signal timeline
4. `score_lead` — recalculate lead warmth score
5. `generate_outreach_content` — create personalized email/LinkedIn
6. `report_completion` — synthesize and report results

---

## Signal Detection Engine

### Sources
- **Web search** (Claude-powered): news, LinkedIn, press releases
- **Crawlee**: company pages, job boards, tech blogs
- **Crunchbase API**: funding data
- **News API**: real-time news triggers
- **Custom**: user-defined RSS feeds, webhooks

### Detection Pipeline
1. **Ingest** from multiple sources in parallel
2. **Deduplicate** by URL + company + type
3. **Classify** signal type
4. **Score** confidence + urgency
5. **Store** in Signal table
6. **Link** to existing leads → recalculate warmth score

### Signal Types
`FUNDING`, `HIRING_SURGE`, `TECH_CHANGE`, `NEWS`, `EXPANSION`, `LEADERSHIP`, `PRODUCT_LAUNCH`, `PAIN_POINT`

---

## Content Generation Pipeline

Research data flows into hyper-personalized emails referencing specific signals:

```
Research Data (company, contact, signals, style)
    │
    ▼
ContentGenerator
    │
    ├── Signal context block ("I noticed [Company] raised $20M Series B")
    ├── Company insight block (products, pain points from deep research)
    ├── Contact personalization (their role, recent activity)
    └── Question CTA (not a call request)
    │
    ▼
Claude (email generation)
    │
    ├── Constraints: 50-100 words, no attachments, question CTA
    ├── Output: body + subjectLine + 2-3 A/B variants + quality score
    │
    ▼
User reviews → edits → approves → queued for sending
```

### Style Training
- User submits 3-5 email samples
- Claude extracts patterns (voice, sentence length, vocabulary, quirks)
- Style profile stored → applied to all future content generation

---

## MCP Server Tools (16 total)

```
Company Tools:
  company_search(query, limit) → Company[]
  company_research(domain, depth) → Company + Signals + Contacts
  get_company_signals(domain, since) → Signal[]
  add_company(domain) → Company

Lead Tools:
  search_leads(filter, limit) → Lead[]
  get_lead(id) → Lead + Signals + ResearchData
  create_lead(data) → Lead
  update_lead(id, data) → Lead
  score_lead(id) → { icp, signal, engagement, composite }

Research Tools:
  run_research(query, depth) → ResearchJob
  get_research_status(jobId) → status, progress, results
  scan_signals(types, since) → Signal[]

Content Tools:
  generate_email(leadId, tone, variantCount) → GeneratedContent[]
  generate_linkedin(leadId, tone) → GeneratedContent
  optimize_subject(leadId) → string[]
  train_style(samples) → StyleProfile

Campaign Tools:
  list_campaigns(status) → Campaign[]
  create_campaign(config) → Campaign
  add_leads_to_campaign(campaignId, leadIds) → CampaignLead[]
  execute_campaign(campaignId) → { sent, pending }
  get_campaign_stats(campaignId) → CampaignStats

Analytics Tools:
  get_reply_rates(campaignId?) → ReplyRateStats
  get_signal_conversion(signalType?) → SignalConversionStats
  get_top_signals(limit) → Signal[]
```

---

## Email Infrastructure Decision

Since you don't have existing email infrastructure, we'll build **SMTP-based sending with built-in warmup**. This gives full control and is ideal for open source:

- **SMTP Sending**: Configure any SMTP provider (Gmail, SendGrid, AWS SES, Resend, Postmark) via settings page
- **Multi-domain rotation**: Use multiple sending domains to distribute volume and protect reputation
- **Built-in warmup**: The app tracks warmup progress per domain — starts slow, ramps up over 30 days
- **Reply threading**: Custom `In-Reply-To` / `References` headers for proper reply tracking
- **Open/link tracking**: Tracking pixels in emails (optional, configurable)
- **Integration-ready**: If you later want to use Instantly/Smartlead, we add API hooks — the architecture supports both

**For your website selling use case**: You'll add your sending domains in settings, the app handles warmup scheduling and rotation automatically.

---

## Implementation Phases

### Phase 0: Foundation (Weeks 1-2)
- Monorepo setup (pnpm workspaces, TypeScript project references)
- Prisma schema + migrations + seed data
- Next.js 15 app scaffold (App Router, shadcn/ui)
- Core package scaffold (all directories, types, exports)
- Environment config, logging (pino), Docker Compose

**Deliverable**: `pnpm dev` starts working app with empty database.

### Phase 1: Core Engine (Weeks 3-5)
- Agent types + message bus
- PlannerAgent (Claude SDK integration, tool definitions)
- WebSearchWorker + CompanyResearchWorker
- CrawlerManager + CompanyCrawler (Crawlee)
- SignalEngine + Funding/Hiring/News detectors
- Lead scoring (signal + ICP + engagement + composite)
- ResearchJob tracking with progress

**Deliverable**: `research.run({ query: "SaaS companies raised funding last 30 days" })` → Company + Lead + Signal records in DB.

### Phase 2: Content Generation (Weeks 6-8)
- EmailGenerator (prompt construction, Claude call, output parsing)
- SubjectLineOptimizer + VariantGenerator (2-3 A/B variants)
- StyleTrainer (sample submission, pattern extraction)
- LinkedInGenerator
- App integration (API routes, EmailPreview, ContentEditor)

**Deliverable**: Lead detail page shows generated email with subject line and variants. User can edit and approve.

### Phase 3: Outreach Execution (Weeks 9-11)
- EmailSender (Nodemailer/SMTP integration)
- SequenceManager (drip sequencing, delay enforcement)
- Campaign CRUD + wizard
- Reply detection (webhook endpoint)
- Rate limiting, domain rotation, daily limits
- Campaign stats + analytics UI

**Deliverable**: Create campaign → add leads → approve content → execute → replies tracked.

### Phase 4: MCP Server (Week 12)
- All 16 tools with tool-to-engine mapping
- MCP resource schemas + prompt templates
- CLI mode (standalone execution)
- MCP config docs for Claude Code users

**Deliverable**: Claude Code can use `company_research`, `generate_email`, `search_leads` via MCP.

### Phase 5: Analytics & Learning (Weeks 13-14)
- Signal-to-conversion tracking
- Reply rate analytics (per-campaign, per-signal-type, per-variant)
- A/B test performance with statistical significance
- Feedback loop: reply outcomes → score refinement
- Analytics dashboard

**Deliverable**: Analytics page shows signal-to-conversion rates, informs scoring.

### Phase 6: Polish & Open Source (Week 15+)
- Error handling, retry logic, timeout handling
- Monitoring (Sentry), health checks
- Performance tuning (crawler concurrency, DB indexes, API caching)
- Documentation (README, architecture, API reference, contributing guide)
- Security audit, GitHub release

---

## Next.js App Pages

| Route | Purpose |
|---|---|
| `/` | Dashboard home (stats overview) |
| `/leads` | Lead list (filterable by warmth tier, signal type, score) |
| `/leads/[id]` | Lead detail (research data, signals, content preview) |
| `/companies` | Company list (signal counts) |
| `/companies/[id]` | Company detail + signal timeline |
| `/campaigns` | Campaign list |
| `/campaigns/new` | Campaign creation wizard |
| `/campaigns/[id]` | Campaign detail + sequence editor + stats |
| `/research` | Research runner UI (natural language query → live progress) |
| `/content` | Generated content library |
| `/analytics` | Reply rates, signal-to-conversion, A/B tests |
| `/settings` | API keys, SMTP config, style training |

---

## Critical Files (Create First)

1. `packages/core/package.json` + `tsconfig.json` — workspace entry, path aliases
2. `app/prisma/schema.prisma` — all entity definitions, Prisma type generation source
3. `packages/core/src/types/index.ts` — shared interfaces across all packages
4. `packages/core/src/storage/PrismaClient.ts` — Prisma singleton
5. `packages/core/src/agents/orchestrator.ts` — the core orchestration loop (highest-value piece)

---

## Key Differentiators (Why This Beats Existing Tools)

1. **Signal quality**: Jigsaw approach (layer multiple data sources) vs single provider
2. **Research depth**: Agentic multi-pass research (not just database lookup) = genuinely warm leads
3. **Content quality**: LLM-generated from real research vs template mail-merge
4. **Speed**: Autonomous agents parallelize research across all leads simultaneously
5. **Learning**: Feedback loops that improve over time vs static scoring
6. **Open source**: Transparent, community-improved vs black-box proprietary
7. **MCP-first**: Native AI integration vs plugin hacks
8. **Cost**: Self-hosted scraping vs expensive proxy + scraping API bills

---

## Verification Plan

1. **Phase 0**: `pnpm dev` starts Next.js app, Prisma migrations run, database accessible
2. **Phase 1**: Run research query → verify Company/Lead/Signal records created with correct data
3. **Phase 2**: Open lead detail → verify email generated with signal reference + variants
4. **Phase 3**: Execute campaign → verify emails sent → check reply webhook → see stats
5. **Phase 4**: Configure Claude Code MCP → invoke `company_research` → verify JSON response
6. **Phase 5**: Run 20 campaigns → verify reply rate analytics update correctly
7. **End-to-end**: Query "SaaS companies that raised Series A in the last 30 days" → research completes → leads scored HOT → emails generated → campaign executes → replies tracked → analytics show signal-to-conversion