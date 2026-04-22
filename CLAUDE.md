# VIBE Lead Generator — Project Instructions

> **Every AI agent working on this project MUST read this file first.**

## What This Project Is

An enterprise-grade, open-source lead generation platform combining:
- **LangGraph** (Python) for durable workflow orchestration
- **FastMCP** (Python) for MCP server exposing 24+ tools
- **Next.js 15** (TypeScript) for the web dashboard
- **Groq** Llama 3.3 70B (95% of work) + **Claude Sonnet** 4.6 (5% quality work)
- **PostgreSQL** via Prisma (TypeScript) + SQLModel (Python)
- **Hermes Agent** (Nous Research) for persistent memory

**Zero budget for data APIs.** All data comes from: government DBs (public records), free API tiers (GitHub, Reddit, GDELT), Crawlee scrapers with anti-detection.

## Architecture

```
Next.js Frontend (port 3000)
    ↕ SSE / REST
FastAPI Backend (port 8000)
    ↕
LangGraph Orchestrator (Python)
    ↕
Agent Pool (Researcher → Enricher → Scorer → Writer)
    ↕
PostgreSQL + Redis
    ↕
FastMCP Server (24+ tools)
    ↕
Hermes Agent (Docker, MCP client)
```

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js 15, React 19, TypeScript, Tailwind, shadcn/ui |
| Backend | Python 3.11+, FastAPI, LangGraph, SQLModel |
| AI | Groq (bulk) + Claude Sonnet (quality) |
| DB | PostgreSQL (Prisma TS ↔ SQLModel Python) |
| Queue | Redis + Celery |
| Scraping | Crawlee, Playwright |
| MCP | FastMCP (Python) |
| Memory | Hermes Agent (Docker) |

## Package Structure

```
packages/core/       # Python backend (uv/poetry managed)
packages/types/      # TypeScript shared types (generated from Python)
mcp-server/         # FastMCP Python server
app/                # Next.js 15 frontend
```

## Working Directory

All paths in this project are relative to:
`C:\Users\sagar\Desktop\projects\lead-generator`

## Critical Rules

### 1. Never mark something as "done" unless it actually works
- A stub file with `# TODO` is NOT done
- Code that compiles but doesn't do anything is NOT done
- The test is: can a user actually use it end-to-end?

### 2. Always check `checklist.md` before starting work
- It tracks exactly what phase we're on and what's blocking
- Don't start Phase 2 before Phase 1 is verified

### 3. Python uses `uv` for package management
- NOT `pip`, NOT `poetry` — use `uv sync --dir packages/core`
- Scripts in `packages/core/pyproject.toml` [project.scripts]

### 4. TypeScript uses `pnpm`
- `pnpm install` to install
- `pnpm dev` to run frontend
- `pnpm --filter app dev` for specific workspace

### 5. Work phase by phase
- Phase 0: Make the shell run (all deps installed, app starts)
- Phase 1: Make one thing work end-to-end (query → leads in DB → shown in UI)
- Phase 2: Build all scrapers
- Phase 3-7: Build remaining features
- Don't skip ahead

### 6. Update checklist.md after every significant milestone
- Mark items done only when verified working
- Any agent can resume from this file

## Startup Commands

```bash
# 1. Start infrastructure
docker compose up -d

# 2. Install Python deps
uv sync --dir packages/core
uv sync --dir mcp-server

# 3. Install frontend deps
pnpm install

# 4. Push DB schema
cd app && pnpm prisma db push && cd ..

# 5. Start FastAPI backend
uv run --dir packages/core fastapi dev packages/core/src/api.py --port 8000

# 6. Start Next.js (separate terminal)
pnpm dev
```

## Key Files

| File | Purpose |
|---|---|
| `packages/core/src/api.py` | FastAPI entry point, all REST + SSE endpoints |
| `packages/core/src/ai/router.py` | Task routing: Groq vs Claude |
| `packages/core/src/orchestrator/graph.py` | LangGraph workflow definition |
| `packages/core/src/scrapers/base.py` | Base scraper class |
| `packages/core/src/signals/engine.py` | Signal detection engine |
| `mcp-server/src/__init__.py` | FastMCP server + 24 tools |
| `app/prisma/schema.prisma` | Database schema |
| `checklist.md` | Progress tracker — what's done, what's next |

## Design System (Frontend)

- **Theme**: Dark (bg-[#020617]), cyan accent (cyan-400)
- **Fonts**: Outfit (display headings), Space Mono (monospace/agent output)
- **Cards**: glass-card class (backdrop-blur, border-border/50)
- **Warmth badges**: ICE_COLD=blue, COLD=emerald, WARM=amber, HOT=orange, ON_FIRE=red
- **Agent colors**: cyan=query, blue=research, green= enrichment, amber=scoring, purple=content

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Health check |
| `/api/workflow/research` | POST | Start research workflow (SSE) |
| `/api/leads` | GET | List leads |
| `/api/leads/{id}` | GET | Get single lead |
| `/api/leads/score` | POST | Bulk score leads |
| `/api/leads/{id}/generate-email` | POST | Generate email |
| `/api/campaigns` | POST/GET | Create/list campaigns |
| `/api/workflow/{job_id}` | GET | Get workflow status |

## Before Every Commit

1. Run `pnpm dev` — does it start without errors?
2. Run `uv run --dir packages/core python -c "from src import *" ` — does Python import cleanly?
3. Update `checklist.md` if you changed anything significant
4. No `# TODO` comments left in any file you modified
