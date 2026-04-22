# Apify Research

## Overview
Apify is a full-stack cloud platform for web scraping, data extraction, and browser automation, founded 2015, Prague-based. Positions as "infrastructure for AI's data problem."

## Core Architecture

### Actors (Serverless Microservices)
- Containerized programs (Node.js/Python) running in Apify cloud
- Ephemeral: start, run, destroy
- Memory limits enforced (e.g. 4096MB) - OOM kills happen, must persist state via `Actor.on_abort`
- Can expose web servers (cold-start in seconds - NOT suitable for <500ms sync requests)
- Base Docker images: `apify/actor-node-playwright`, `apify/actor-python-playwright`

### Crawlee SDK
- Open-source (MIT), TypeScript/JavaScript + Python
- `CheerioCrawler`: fast HTTP-based for static pages
- `PlaywrightCrawler` / `PuppeteerCrawler`: full browser automation for JS-heavy sites
- Built-in: browser fingerprinting, auto-retry, session management, proxy rotation, request queuing with deduplication
- Runs self-hosted (portable) or on Apify platform

### Storage Architecture
- **Datasets**: append-only tabular storage, optimized for high-throughput parallel writes. NOT ACID-compliant.
- **Key-Value Stores**: blob storage for JSON, screenshots, PDFs, checkpoints
- **Request Queues**: distributed URL queues with deduplication, priority ordering, retry management

### Proxy Management
- Gateway-based model (not manual proxy lists)
- Datacenter + residential proxy pools
- Session pinning (keeps same IP for series of requests)
- Automatic rotation after configurable request counts

## Key Products

### Apify Store
- 25,000+ pre-built Actors covering popular sites (LinkedIn, Google Maps, Amazon, social media, etc.)
- Some charge per-result (e.g. $0.01/item) + compute unit cost
- Can publish own Actors and earn revenue

### Crawlee SDK
- Open-source, MIT license
- JavaScript/TypeScript + Python
- Full TypeScript support

### AI/RAG Pipeline Actors
- Website Content Crawler (Markdown export, RAG-optimized)
- AI Web Scraper (LLM-based natural language data description → structured JSON)
- RAG Pipeline Data Collector
- RAG Web Browser (Google search + scrape + Markdown for AI agents)

### Integrations
- Zapier, Make (n8n-style), Google Cloud, AWS
- GitHub Actions + CI/CD
- REST API (API v2)

## Anti-Detection & Scale
- Browser fingerprint randomization (UA, viewport, languages, WebGL)
- Session cookie management
- Stealth Actor templates (rotating residential proxies + undetectable browser)
- Per-proxy rate limiting + crawl delay configuration
- Automatic parallel scaling within plan limits

## Competitive Positioning

| vs | Differentiator |
|---|---|
| Bright Data | Apify = PaaS/workflow; Bright = IaaS/proxy breadth. Many teams use both. |
| Oxylabs | Apify = developer-centric marketplace; Oxylabs = enterprise white-glove |
| ScrapingBee | Apify = more capable/complex; ScrapingBee = simpler API-only |
| Zyte | Apify = developer-friendly self-service; Zyte = enterprise dedicated support |

**Apify's 3-fold differentiation:**
1. Actor marketplace (25,000+ pre-built)
2. End-to-end bundling (compute, proxies, storage, scheduling, webhooks, one invoice)
3. Open-source Crawlee (portability)

## Pricing
- **Compute Units**: CU = GB RAM × runtime hours. $0.30/CU on Starter ($29/mo), down to $0.20/CU on Business ($999/mo)
- Free tier: $5 credits/month
- Concurrent runs: $5/run/month extra
- Proxy traffic: billed separately (especially residential)
- Dataset storage: $1.00 per 1,000 GB-hours
- Actor per-result fees: shown separately per Actor

## Data Quality Notes
- Append-only datasets = not ACID compliant
- Pre-built Actors can break when target sites update HTML
- AI Web Scraper handles layout variations via LLM
- Markdown conversion strips nav/ads/boilerplate for LLM consumption
- 99.95% uptime SLA, SOC2/GDPR/CCPA compliant

## Key Files/Paths (for future reference)
- Crawlee docs: crawlee.dev
- Actor docs: docs.apify.com
- API reference: apify.com/docs/api

## Relevance to Lead Generator
Apify's Crawlee SDK and proxy infrastructure are directly reusable for the lead generator's web research module. The Actor marketplace is a source of pre-built research workflows. The RAG pipeline tools are directly applicable for converting scraped data into AI-digestible format for lead intelligence generation.