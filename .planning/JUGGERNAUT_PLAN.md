# VIBE LEAD GENERATOR — THE ULTIMATE LEAD GENERATION JUGGERNAUT

**Version: 1.0 | April 2026**

---

## The Vision

One platform that finds any lead, enriches everything about them, scores their warmth, generates personalized outreach, sends across every channel, tracks every reply, and learns what works. No limits on lead type, industry, or channel. Built to be open source, built to be the last lead gen tool you'll ever need.

---

## The Discovery Universe — Every Channel

### Tier 1: High-Intent Signal Channels

These are people **actively showing intent** — the warmest leads.

| Channel | Signal They Send | Discovery Method | Quality |
|---|---|---|---|
| **Job postings** | "We hired a VP of Sales" = new budget | Indeed, LinkedIn, Greenhouse, Lever scraper | **Very High** |
| **G2/Trustpilot/Capterra negative reviews** | Unhappy competitor users | Review scraper + sentiment analysis | **Very High** |
| **Reddit questions** | "What CRM do you use?" = evaluating | Reddit API + subreddit monitoring | **High** |
| **Product Hunt launches** | New product = new tooling needs | Product Hunt API + scraper | **High** |
| **Patent filings** | Filing patents in your space = active R&D | USPTO API + Google Patents | **Very High** |
| **Government contracts** | Just won federal/state contract = budget secured | USASpending.gov, SAM.gov API | **Very High** |
| **Funding announcements** | Fresh capital = fresh budget | Crunchbase, TechCrunch, news API | **High** |
| **Competitor comparison pages** | Someone reading G2 reviews of your competitor | G2/Trustpilot scraper + intent scoring | **Very High** |

### Tier 2: Intent-Aware Channels

People **researching solutions** — good warmth, volume available.

| Channel | Signal | Discovery | Quality |
|---|---|---|---|
| **G2 category pages** | Reading reviews in your category | G2 category page scraper | **High** |
| **Glassdoor 1-3 star reviews** | Unhappy employees at companies using competitor | Glassdoor scraper | **High** |
| **Event/conference attendees** | Investing in attending = investing in their field | Event website scraping, Luma API | **High** |
| **LinkedIn post engagement** | Commenting on posts about your category | LinkedIn API (via PhantomBuster/Sales Nav) | **Medium-High** |
| **Twitter/X mentions** | "Looking for alternatives to [competitor]" | Twitter API v2 | **Medium** |
| **Newsletter sponsorships** | Companies paying for newsletter ads = have budget | Substack, Beehiiv scraper | **High** |
| **Webinar/conference speaker lists** | Speaking at industry events = thought leader with budget | Conference website scraping | **Medium-High** |

### Tier 3: Traditional B2B Channels

Classic signal-driven prospecting for company-website businesses.

| Channel | Signal | Discovery | Quality |
|---|---|---|---|
| **Funding rounds** | Series A/B/C = new team, new tools | Crunchbase API, news search | **High** |
| **Hiring surges** | Growth roles (RevOps, SDRs) = scaling, buying | LinkedIn, Indeed, Glassdoor scraper | **High** |
| **Tech stack changes** | Switching tools = dissatisfaction or growth | Job postings mention tech, BuiltWith | **Medium-High** |
| **Leadership changes** | New CTO/VP = infrastructure review incoming | News API, LinkedIn | **High** |
| **Expansion announcements** | New office, new market = operational tools needed | News, press releases | **Medium** |
| **News/PR** | Any company in the news | NewsAPI, GDELT | **Medium** |
| **Apollo/ZoomInfo database** | ICP-matched companies | Apollo API, ZoomInfo API | **Standard** |
| **LinkedIn company pages** | ICP-matched by industry, size, location | LinkedIn API | **Standard** |

### Tier 4: No-Website SMB Channels (Your Primary Use Case)

Local businesses that need your help being found.

| Channel | Signal | Discovery | Quality |
|---|---|---|---|
| **Google Business Profile** | No website listed + strong reviews | Google Maps scraping (Crawlee) | **High** |
| **State license databases** | Licensed contractor = verified, active | CA/TX/FL/45+ state APIs | **Very High** |
| **BBB listings** | Business name, owner, rating, complaints | BBB scraper | **High** |
| **Yelp listings** | Service business with reviews, no website | Yelp scraper | **High** |
| **Yellow Pages** | Legacy businesses without web presence | YellowPages scraper | **Medium** |
| **HomeAdvisor/Angi** | Home service contractors, verified | Angi API/scraper | **High** |
| **Secretary of State filings** | Officer names for businesses | State SOS databases | **Medium** |
| **Google/Yelp reviews** | Owner responses reveal personal contact | Review scraper | **Medium** |

### Tier 5: Developer/Tech Signals (Optional, High Value)

For DevTools, SaaS infrastructure, and API products.

| Channel | Signal | Discovery | Quality |
|---|---|---|---|
| **GitHub org activity** | Active repos = engineering team with budget | GitHub API | **Very High (DevTools)** |
| **StackOverflow tags** | Answering questions in your space = using your tech | StackOverflow API | **High** |
| **NPM/PyPI download stats** | High download volume = active user base | npm/PyPI API | **Medium** |
| **Docker Hub pulls** | Using your container = current customer | Docker Hub API | **High** |
| **AWS/GCP/Azure marketplace** | Leaving reviews on your competitors | Cloud marketplace scraper | **High** |

---

## The AI Brain — Dual Model Architecture (Groq + Claude)

This is the core architectural decision that makes this platform **fast and cheap at scale, smart where it matters**.

### The Routing Pyramid

```
                    ┌─────────────────────────┐
                    │   STRATEGIC DECISIONS   │
                    │  Claude Opus/Sonnet     │
                    │  ICP refinement, complex │
                    │  multi-hop reasoning      │
                    └───────────┬─────────────┘
                                │
              ┌─────────────────┼─────────────────┐
              │                 │                 │
    ┌─────────▼─────────┐ ┌─────▼─────┐ ┌─────────▼─────────┐
    │   DEEP RESEARCH    │ │  CONTENT  │ │ COMPLEX SIGNAL   │
    │  Claude Sonnet     │ │ GENERATION│ │ DETECTION        │
    │  Company summaries │ │  Claude   │ │  Claude          │
    │  Lead dossiers     │ │ (emails,  │ │  Multi-source    │
    │  Strategic recs   │ │  LinkedIn) │ │  synthesis       │
    └─────────┬─────────┘ └─────┬─────┘ └─────────┬─────────┘
              │                 │                 │
              └─────────────────┼─────────────────┘
                                │
              ┌─────────────────┼─────────────────┐
              │                 │                 │
    ┌─────────▼─────────┐ ┌─────▼─────┐ ┌─────────▼─────────┐
    │  FAST SCORING      │ │  BATCH    │ │  ENTITY          │
    │  Groq Llama 3.3    │ │PROCESSING │ │  EXTRACTION      │
    │  Score 100 leads   │ │  Groq 70B │ │  Groq 8B         │
    │  in <1 second      │ │  10K in   │ │  Names, titles,  │
    │  $0.001 per 100     │ │  minutes  │ │  emails, tech    │
    └─────────────────────┘ └───────────┘ └──────────────────┘
              │                 │                 │
              └─────────────────┼─────────────────┘
                                │
                    ┌───────────┴───────────┐
                    │  ROUTING (FREE)       │
                    │  Regex / Heuristics   │
                    │  Instant, $0 cost     │
                    └───────────────────────┘
```

### Task Routing Table

| Task | Model | Speed | Cost | When |
|---|---|---|---|---|
| Is this a work or personal email? | Regex | <1ms | $0 | Always |
| Extract name, title, company from text | Groq 8B | <100ms | $0.00005 | Bulk |
| Score lead on ICP fit (10 dimensions) | Groq 70B | <500ms | $0.001 | Bulk |
| Score 10,000 leads | Groq (parallel) | <2min | $0.50 | Batch |
| Find decision-maker from LinkedIn profile | Groq 8B | <200ms | $0.0001 | Per lead |
| Analyze job posting → buying intent? | Groq 70B | <1s | $0.002 | Per posting |
| Analyze Reddit thread → warm lead? | Groq 70B | <1s | $0.002 | Per thread |
| Read company website + 10 news articles + Glassdoor | Claude | <30s | $0.02-0.50 | Final 500 |
| Write personalized cold email from full research | Claude | <10s | $0.005-0.05 | Per lead |
| Write 3 A/B variants of email | Claude | <15s | $0.01-0.10 | Per lead |
| Generate LinkedIn DM + follow-up | Claude | <8s | $0.004-0.02 | Per lead |
| Generate SMS (TCPA-compliant) | Groq 8B | <200ms | $0.00005 | Bulk |
| Refine ICP based on 50 successful deals | Claude | <2min | $0.20-0.50 | Monthly |
| Strategic recommendation: which campaign angle? | Claude | <30s | $0.05-0.20 | Per campaign |

### Cost Optimization Target

- **95% of inference tokens**: Groq (at $0.05/1M input)
- **5% of inference tokens**: Claude (at ~$3-15/1M input)
- **Claude used only for**: final content generation, strategic decisions, deep research synthesis
- **Groq used for everything else**: routing, scoring, extraction, batch processing, warmup generation
- **Target cost per lead**: <$0.01 for discovery + enrichment + scoring

### API Configuration

```typescript
// packages/core/src/ai/router.ts
// The AI router decides which model to use based on task complexity

interface AIConfig {
  groq: {
    apiKey: string;
    models: {
      fast: 'llama-3.1-8b-instant';      // Classification, extraction
      strong: 'llama-3.3-70b-versatile'; // Scoring, batch processing
    };
    rateLimit: { rpm: 30, tpm: 6000 };  // Free tier
  };
  claude: {
    apiKey: string;  // ANTHROPIC_API_KEY
    models: {
      sonnet: 'claude-sonnet-4-7-20251120';
      opus: 'claude-opus-4-6';
      haiku: 'claude-haiku-4-5-20250101';
    };
  };
}

async function route(task: AITask): Promise<AIResult> {
  // Free routing: instant decision
  if (task.type === 'route') return regexRoute(task);

  // Groq: fast classification and extraction
  if (['classify', 'extract', 'score_bulk', 'score_quick'].includes(task.type)) {
    return groq.complete(task);
  }

  // Claude: quality-sensitive tasks
  if (['generate_email', 'generate_linkedin', 'deep_research', 'synthesize', 'strategize'].includes(task.type)) {
    return claude.complete(task);
  }

  // Hybrid: Groq first, Claude refinement
  if (task.type === 'generate_email_fast') {
    const draft = await groq.complete({ ...task, model: 'llama-3.3-70b-versatile' });
    return claude.complete({ ...task, context: draft });
  }
}
```

---

## Complete Signal Universe

### All 35+ Signal Types

**Company Health Signals:**
| Signal | Base Warmth | Decay | Urgency |
|---|---|---|---|
| FUNDING_ROUND | 75 | -2/day after 30d | 1.5x |
| HIRING_SURGE | 60 | -1.5/day after 45d | 1.3x |
| TECH_CHANGE | 55 | -1/day after 60d | 1.2x |
| NEWS_PRESS | 50 | -2/day after 14d | 1.3x |
| EXPANSION | 70 | -1.5/day after 90d | 1.2x |
| LEADERSHIP_CHANGE | 65 | -2/day after 30d | 1.3x |
| PRODUCT_LAUNCH | 45 | -1/day after 21d | 1.1x |
| PATTERN_FILING | 70 | -1/day after 60d | 1.3x |
| GOVT_CONTRACT | 80 | -0.5/day after 30d | 1.6x |
| ACQUISITION | 60 | -2/day after 14d | 1.4x |

**Intent Signals:**
| Signal | Base Warmth | Decay | Urgency |
|---|---|---|---|
| JOB_POSTING_REV | 75 | -1/day after 21d | 1.4x |
| JOB_POSTING_GROWTH | 65 | -1/day after 30d | 1.2x |
| G2_REVIEW_NEGATIVE | 70 | -1/day after 7d | 1.5x |
| G2_CATEGORY_RESEARCH | 55 | -1/day after 14d | 1.2x |
| REDDIT_QUESTION | 60 | -2/day after 7d | 1.3x |
| TWITTER_LOOKING_FOR | 65 | -2/day after 3d | 1.4x |
| COMPETITOR_REVIEW_READING | 60 | -1/day after 14d | 1.2x |
| GLASSDOOR_UNHAPPY | 65 | -0.5/day after 30d | 1.3x |
| PRODUCT_HUNT_LAUNCH | 50 | -1/day after 7d | 1.1x |
| EVENT_ATTENDANCE | 55 | -2/day after 1d | 1.2x |

**SMB No-Website Signals:**
| Signal | Base Warmth | Decay | Urgency |
|---|---|---|---|
| NO_WEBSITE | 65 | -0.2/day | 1.4x |
| STRONG_REVIEWS | 50 | -0.5/day | 1.2x |
| LICENSE_ACTIVE | 45 | very slow | 1.1x |
| HIGH_REVIEW_VOLUME | 55 | -0.5/day | 1.3x |
| NO_SOCIAL_PRESENCE | 40 | very slow | 1.1x |
| COMPETITOR_HAS_WEBSITE | 60 | -1/day | 1.3x |
| REVIEW_TREND_UP | 50 | -0.5/day | 1.2x |
| LOCAL_MARKET_GROWTH | 55 | -1/day after 90d | 1.1x |

**DevTools/Technical Signals:**
| Signal | Base Warmth | Decay | Urgency |
|---|---|---|---|
| GITHUB_ACTIVE_REPOS | 60 | -0.5/day after 30d | 1.2x |
| NPM_HIGH_DOWNLOADS | 55 | -0.2/day | 1.1x |
| STACKOVERFLOW_ACTIVITY | 50 | -0.5/day | 1.1x |
| OPEN_SOURCE_CONTRIBUTION | 55 | -1/day after 14d | 1.2x |
| TECH_STACK_SWITCHING | 65 | -1/day after 30d | 1.3x |

**Custom Signals (user-defined):**
- Track any keyword, phrase, or pattern you define
- Examples: "mentioned on [competitor]", "using [tool X]", "attended [event Y]"
- Configurable weight, decay, and urgency per signal type

---

## Complete Feature Matrix

### Discovery Engine — 25+ Data Sources

```
[24/7 Monitoring + On-Demand Discovery]

ON-DEMAND (you ask):
  ┌──────────────────────────────────────────────┐
  │  Query: "Find SaaS companies that raised    │
  │          Series A in the last 60 days"      │
  │  Query: "Find plumbers without websites     │
  │          in Austin, TX"                     │
  │  Query: "Find companies whose G2 reviews    │
  │          mention [competitor]"              │
  │  Query: "Find Reddit posts asking about     │
  │          [your product category]"          │
  │  Query: "Find federal contracts awarded in  │
  │          [your category] last 30 days"     │
  └──────────────────────────────────────────────┘
          │
          ▼
  ┌──────────────────────────────────────────────┐
  │  AGENT ORCHESTRATOR                          │
  │  Planner breaks query into source tasks       │
  │  Workers execute sources in parallel          │
  │  Results synthesized into unified leads       │
  └──────────────────────────────────────────────┘

CONTINUOUS (runs 24/7):
  ┌──────────────────────────────────────────────┐
  │  MONITOR AGENT (scheduled every 6-24 hrs)   │
  │  Scrapes configured channels for new signals │
  │  Auto-scores new leads                      │
  │  Alerts for HOT leads (>85 warmth score)    │
  │  Queues for content generation              │
  └──────────────────────────────────────────────┘
```

**Data Source Integrations:**
- [ ] Google Maps / Business Profile API — business listings, reviews
- [ ] Google Maps Scraping (Crawlee) — categories without API
- [ ] Crunchbase API — funding rounds, valuations
- [ ] LinkedIn API — company pages, job postings, employee counts
- [ ] Indeed API — job listings by company
- [ ] Glassdoor — reviews, company ratings
- [ ] G2 API — category pages, reviews, competitor research
- [ ] Trustpilot — reviews by company
- [ ] Capterra — software reviews
- [ ] Yelp API — local business listings
- [ ] BBB API — business ratings, complaints
- [ ] YellowPages — legacy business listings
- [ ] Angi/HomeAdvisor — home service contractors
- [ ] State License APIs (CA, TX, FL + 45 more) — contractor verification
- [ ] Secretary of State APIs — officer names, business entities
- [ ] USPTO API — patent filings by technology class
- [ ] USASpending.gov API — government contracts
- [ ] SAM.gov API — federal contractor registrations
- [ ] Reddit API — subreddit monitoring, keyword alerts
- [ ] Twitter/X API v2 — mentions, keyword monitoring
- [ ] NewsAPI / GDELT — news monitoring
- [ ] Crunchbase News — press releases
- [ ] Apollo API — company/contact database
- [ ] Hunter.io API — email finding + verification
- [ ] AnyMail/Findymail API — personal email finding
- [ ] Apollo/Lusha API — phone + LinkedIn finding
- [ ] GitHub API — org activity, repo commits
- [ ] StackOverflow API — technology questions
- [ ] Product Hunt API — new product launches
- [ ] Substack API — newsletter sponsors
- [ ] Luma Events API — conference attendee lists
- [ ] Website scraper (Crawlee) — website validation, content extraction

### Enrichment Pipeline

Every lead gets enriched across multiple dimensions:
- [ ] Company: name, domain, industry, size, location, funding, tech stack, social links
- [ ] Contact: name, title, seniority, department, email (work + personal), phone, LinkedIn
- [ ] Signal: all detected signals with dates, sources, confidence scores
- [ ] Social: LinkedIn profile, Twitter, Facebook, Instagram
- [ ] Review: Google reviews, Yelp, G2, Trustpilot ratings
- [ ] Financial: funding, revenue, headcount trend
- [ ] Technographic: tools used, integrations, infrastructure
- [ ] News: recent articles, press releases, blog posts
- [ ] Intent: G2 category research, competitor page visits, review activity

### Lead Scoring Engine

**Multi-dimensional scoring** with Groq for speed, Claude for depth:

```
┌─────────────────────────────────────────────────────────────┐
│  ICP FIT SCORE (0-100)          Groq 70B, <500ms           │
│  • Industry match                                       │
│  • Company size match                                    │
│  • Geography match                                       │
│  • Technology match                                      │
│  • Revenue/headcount match                               │
└─────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────┐
│  SIGNAL SCORE (0-100)            Groq + Claude hybrid     │
│  • Sum of signal warmth scores                          │
│  • × recency decay factor                               │
│  • × urgency multiplier                                 │
│  • × source credibility factor                          │
└─────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────┐
│  ENGAGEMENT SCORE (0-100)         Groq fast              │
│  • Data completeness (how much did we find?)             │
│  • Social presence (LinkedIn, Twitter)                   │
│  • Review activity (are they managing their presence?)    │
│  • Email deliverability (verified?)                      │
└─────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────┐
│  COMPOSITE SCORE (0-100)         Weighted combination     │
│  • ICP Fit: 30%                                          │
│  • Signal Score: 50%                                     │
│  • Engagement Score: 20%                                 │
└─────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────┐
│  WARMTH TIER                    Instant                  │
│  • ICE_COLD: 0-15                                       │
│  • COLD: 16-40                                          │
│  • WARM: 41-65                                          │
│  • HOT: 66-85                                           │
│  • ON_FIRE: 86-100                                      │
└─────────────────────────────────────────────────────────────┘
```

### Content Generation — Every Channel

**Generated per lead (from research data + style profile):**

- [ ] Cold email (primary): personalized body, subject line, 2-3 A/B variants
- [ ] LinkedIn connection request: short, personalized, no-template-sound
- [ ] LinkedIn follow-up DM: after connection accepted
- [ ] LinkedIn outreach (no connection): InMail
- [ ] SMS: short (160 chars), TCPA-compliant, CTA
- [ ] Ringless voicemail script: 30 seconds, spoken format
- [ ] Cold call script: 60-second pitch, objection handling notes
- [ ] Twitter/X DM: ultra-short (280 chars)
- [ ] Email sequence steps: Day 1, 3, 7, 14, 21 variants
- [ ] Subject line optimizer: 5 variants with character counts
- [ ] A/B test variants: 2-3 angles (social proof, urgency, curiosity)
- [ ] Style trainer: submit 3-5 examples → learns your voice

### Outreach Execution — Every Channel

**Email:**
- [ ] SMTP configuration (any provider: Resend, Postmark, SES, Mailgun)
- [ ] Multi-domain warmup manager (auto-ramp, 6-8 weeks)
- [ ] Multi-domain rotation (distribute volume safely)
- [ ] Per-domain daily limits (enforced automatically)
- [ ] Sequence builder (drag-and-drop, up to 10 steps)
- [ ] Day-of-week + time-of-day optimization
- [ ] Reply detection (webhook + polling)
- [ ] Open tracking (optional pixel)
- [ ] Click tracking (optional)
- [ ] Bounce handling + auto-suppression
- [ ] Unsubscribe handling (auto-suppression)
- [ ] CAN-SPAM footer (physical address auto-inserted)

**LinkedIn:**
- [ ] Multi-account support (3-5 accounts for scale)
- [ ] Account warmup tracking (starts at 5/day, ramps to 30/day)
- [ ] Connection request generator (personalized)
- [ ] Auto-accept + follow-up DM
- [ ] InMail for 2nd/3rd degree connections
- [ ] Daily limit enforcement (LinkedIn ToS compliant)
- [ ] Account rotation (switch accounts when limit approaches)
- [ ] Connection accepted detection

**SMS:**
- [ ] Twilio integration (user-configured)
- [ ] TCPA consent management (built-in compliant forms)
- [ ] Landline detection (don't text landlines)
- [ ] Opt-out handling (immediate STOP processing)
- [ ] Consent record storage (timestamp, IP, text version)
- [ ] A2P 10DLC registration support
- [ ] Personal + business number finding

**Ringless Voicemail:**
- [ ] CloudVox/JustCall integration
- [ ] Script generation (auto-generated from email content)
- [ ] Daily limit management

### Multi-Channel Sequence Builder

```
Campaign: [Your Campaign Name]
Target: [ICP Configuration]
Channels: [Email + LinkedIn + SMS]

Step 1 (Day 0): Email #1
  Subject: [Generated from research]
  Body: [Hyper-personalized from signals]
  ↓ Wait 3 days
Step 2 (Day 3): LinkedIn Connection Request
  Note: [Personalized reference to their activity]
  ↓ Wait until accepted (max 14 days)
Step 3 (Day 3-17): LinkedIn DM #1
  Message: [Follow-up referencing connection]
  ↓ Wait 3 days
Step 4 (Day 6): Email #2 (if no reply)
  Subject: [Different angle]
  Body: [Social proof, new value prop]
  ↓ Wait 4 days
Step 5 (Day 10): SMS (if phone found + consented)
  Message: [Short reminder, CTA]
  ↓ Wait 7 days
Step 6 (Day 14): Email #3 (if no reply)
  Subject: [Breakup email / urgency]
  Body: [Final attempt, clear off-ramp]
  ↓ Wait 7 days
Step 7 (Day 21): Ringless Voicemail (if no reply)
  Script: [30-second summary]
```

### Analytics & ROI Dashboard

**Metrics tracked per campaign, per signal type, per content variant:**

| Metric | Collection Method |
|---|---|
| Sent / Delivered / Bounced / Unsubscribed | SMTP events + webhooks |
| Opened / Clicked | Tracking pixel + link tracking |
| Replied | In-Reply-To header detection + webhook |
| Meeting Booked | Manual entry or Calendly webhook |
| Deal Closed | Manual entry with value |
| CPL (Cost Per Lead) | Spend / leads generated |
| CPR (Cost Per Reply) | Spend / replies received |
| CPM (Cost Per Meeting) | Spend / meetings booked |
| ROI | (Revenue - Spend) / Spend |

**Dashboards:**
- [ ] Campaign overview (funnel: sent → replied → booked → closed)
- [ ] Signal-to-conversion (which signals drive the most deals?)
- [ ] A/B variant performance (which email angle wins?)
- [ ] Warmth tier reply rates (HOT leads reply more?)
- [ ] Email deliverability (per domain, over time)
- [ ] Warmup progress (days active, daily volume, inbox rate)
- [ ] Lead source breakdown (which discovery channel brings best leads?)
- [ ] ICP health (are we targeting the right companies?)

### MCP Server — Conversational AI Interface

**Natural language prospecting** — talk to the system:

```
You: "Find me B2B SaaS companies in fintech that raised 
      funding in the last 90 days, aren't using [competitor],
      and have active GitHub repos. Score the top 50 by warmth,
      generate personalized emails for the top 20, and add them
      to a new campaign called 'Fintech Outreach'."

The app:
  1. Interprets the query (Claude)
  2. Decomposes into tasks (planner agent)
  3. Executes across multiple data sources (parallel workers)
  4. Scores leads (Groq + Claude)
  5. Generates emails (Claude)
  6. Creates campaign + adds leads (MCP)
  7. Reports: "Found 847 leads, top 50 scored HOT,
      20 emails generated, campaign created with 20 leads.
      Expected ~1-2 replies at a 5-8% reply rate."
```

**MCP Tools (expanded to 24 total):**

```
Company Discovery:
  discover_companies(query, channels, limit)
  scrape_directory(source, category, location)
  validate_no_website(domain)
  track_government_contracts(keywords, since)
  monitor_patent_filings(tech_class)

Signal Detection:
  scan_signals(company_domain, types)
  monitor_job_postings(keywords)
  monitor_reddit(keywords, subreddits)
  monitor_news(keywords, sources)
  detect_intent_signals(company_domain)

Enrichment:
  enrich_company(domain)
  enrich_contact(email_or_linkedin)
  find_decision_maker(company_domain)
  find_personal_email(name, company)
  verify_email(email)
  find_phone(name, company)

Lead Management:
  search_leads(filter)
  create_lead(data)
  score_lead(id)
  bulk_score_leads(ids)
  update_lead(id, data)

Content Generation:
  generate_email(lead_id, tone, variants)
  generate_linkedin(lead_id, type)
  generate_sms(lead_id)
  optimize_subject_lines(lead_id)
  train_content_style(samples)

Campaign Management:
  list_campaigns(status)
  create_campaign(config)
  add_leads_to_campaign(campaign_id, lead_ids)
  execute_campaign(campaign_id)
  pause_campaign(campaign_id)
  get_campaign_stats(campaign_id)

Analytics:
  get_reply_rates(campaign_id)
  get_signal_conversion(signal_type)
  get_top_signals(limit)
  calculate_roi(campaign_id)
  get_lead_sources()
```

---

## The Complete Workflow

### Full Pipeline (End to End)

```
USER QUERY
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  QUERY INTERPRETER (Claude)                             │
│  • Parses natural language query                        │
│  • Identifies: target type, filters, channels           │
│  • Asks clarifying questions if ICP unclear            │
│  • Outputs: structured search params                    │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  CHANNEL SELECTOR (Groq fast routing)                   │
│  • Routes to appropriate data sources                   │
│  • Determines: Google Maps? Crunchbase? Reddit? G2?    │
│  • Parallelizes execution across all relevant channels  │
└─────────────────────────────────────────────────────────┘
    │
    ├───┬────┬────┬────┬────┬────┬────┐
    ▼   ▼    ▼    ▼    ▼    ▼    ▼    ▼
 [Maps] [Crunch] [G2] [Reddit] [Jobs] [Gov] [Patents] [More]
    │   │     │     │      │     │      │
    ▼   ▼     ▼     ▼      ▼     ▼      ▼
┌─────────────────────────────────────────────────────────┐
│  DEDUP + NORMALIZE (Groq 8B)                           │
│  • Merge leads from multiple sources                    │
│  • Deduplicate by email, domain, phone                 │
│  • Normalize: names, titles, company names             │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  ENRICHMENT PIPELINE (parallel, Groq fast)              │
│  • Company: size, industry, funding, tech stack         │
│  • Contact: name, title, email (work + personal)        │
│  • Phone: mobile + landline detection                   │
│  • LinkedIn: profile URL + connection count             │
│  • Reviews: Google, Yelp, G2, Trustpilot ratings        │
│  • Social: Twitter, Facebook, Instagram                 │
│  • Signals: all applicable signal types detected         │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  SCORING ENGINE (Groq 70B — 100 leads in <1 second)     │
│  • ICP Fit Score (30%)                                 │
│  • Signal Score (50%)                                  │
│  • Engagement Score (20%)                              │
│  • Composite Score → Warmth Tier                        │
│  • If Composite > 85 → HOT lead alert                  │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  LEAD QUEUE                                             │
│  • HOT/ON_FIRE: immediately to content generation       │
│  • WARM: batched for content generation                 │
│  • COLD/ICE_COLD: stored, used for retargeting later    │
└─────────────────────────────────────────────────────────┘
    │
    ├─── HOT leads (immediate) ───┐
    │                               │
    ▼                               ▼
┌──────────────────┐    ┌──────────────────────────┐
│ DEEP RESEARCH     │    │ BATCH CONTENT GENERATION │
│ (Claude, <30s)    │    │ (Claude, parallel)       │
│ • Full company    │    │ • Personalized emails    │
│   dossier         │    │ • Subject lines          │
│ • Recent news     │    │ • A/B variants           │
│ • Reviews         │    │ • LinkedIn DMs            │
│ • Job postings    │    │ • SMS templates           │
│ • Glassdoor       │    │                          │
└──────────────────┘    └──────────────────────────┘
    │                               │
    ▼                               ▼
┌─────────────────────────────────────────────────────────┐
│  CONTENT GENERATION (Claude, per lead)                   │
│  • Email body: from research data + signals             │
│  • Subject line: personalized, <40 chars               │
│  • A/B variants: 2-3 angles (social proof, urgency,   │
│    curiosity)                                           │
│  • LinkedIn messages: connection request + DM           │
│  • SMS: short, compliant, CTA                           │
│  • Quality score: 0-100 (signal coverage + tone)        │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  HUMAN REVIEW QUEUE                                     │
│  • All generated content goes to review queue           │
│  • Edit inline if needed                                │
│  • Approve → moves to send queue                       │
│  • Reject → regenerate with feedback                    │
│  • Bulk approve for speed                              │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  OUTREACH EXECUTION                                     │
│  • Email: SMTP → rotated domains → warmup-managed        │
│  • LinkedIn: multi-account → connection requests        │
│  • SMS: Twilio → consent verified → sent                │
│  • Sequence: auto-progression based on day + status      │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  REPLY DETECTION + TRACKING                             │
│  • Email replies: In-Reply-To header match              │
│  • LinkedIn replies: notification webhook                │
│  • SMS replies: Twilio webhook                          │
│  • Auto-status: REPLIED → notified → your inbox         │
└─────────────────────────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│  ANALYTICS + LEARNING                                   │
│  • Reply rate by warmth tier                           │
│  • Reply rate by signal type                           │
│  • A/B variant performance                             │
│  • Signal-to-conversion mapping                         │
│  • Feedback → updated signal weights                    │
│  • ICP refinement recommendations                        │
└─────────────────────────────────────────────────────────┘
    │
    ▼
  CLOSED DEALS ← YOU respond to replies, book meetings, close
```

---

## Supported Use Cases (Every Scenario)

| What You Say | What the App Does |
|---|---|
| "Find SaaS companies that raised Series A" | Crunchbase + news search → score → generate emails |
| "Find plumbers without websites in Austin" | Google Maps + state DB → validate → enrich → email |
| "Find G2 reviews mentioning [competitor]" | G2 scraper → find reviewers → enrich → email |
| "Find Reddit posts asking about CRM tools" | Reddit API → parse posters → enrich → email |
| "Find federal contracts in IT awarded this month" | SAM.gov API → find contractors → enrich → email |
| "Find companies that filed patents in AI" | USPTO API → find filers → enrich → email |
| "Find unhappy Glassdoor reviewers at [competitor]" | Glassdoor scraper → find reviewers → email |
| "Find event attendees from [conference]" | Luma API → find attendees → enrich → email |
| "Find GitHub repos using [old_tech]" | GitHub API → find orgs → enrich → email |
| "Find newsletter sponsors in [niche]" | Substack scraper → find sponsors → enrich → email |
| "Find companies hiring VP of Sales" | LinkedIn + Indeed → find companies → enrich → email |
| "Find companies whose CTO just joined" | News API + LinkedIn → find companies → enrich → email |
| "Find me every lead in my CRM with no email" | CRM API → find gaps → enrich with AnyMail |
| "Find warm leads from last quarter's campaign" | Query database → re-score with new signals |
| "Give me a weekly digest of HOT leads" | Scheduled scan → alert generation → daily report |

**You can also chain them:**
- "Find plumbers without websites in Texas, then find the unhappy ones on G2, then find the ones that just got a government contract"

---

## Tech Stack (Final)

| Layer | Technology |
|---|---|
| **Language** | TypeScript (full-stack) |
| **Runtime** | Node.js 20+ |
| **AI (Quality)** | Claude API (`claude-opus-4-6`, `claude-sonnet-4-7-20251120`) |
| **AI (Speed)** | Groq API (`llama-3.3-70b-versatile`, `llama-3.1-8b-instant`) |
| **Web Framework** | Next.js 15 (App Router) |
| **Database** | SQLite (dev) → PostgreSQL (prod) via Prisma |
| **Scraping** | Crawlee (Apify's open-source SDK) + Playwright |
| **Email Sending** | SMTP (any provider) + built-in warmup manager |
| **SMS** | Twilio API |
| **LinkedIn** | PhantomBuster API / Sales Navigator API |
| **MCP** | `@modelcontextprotocol/sdk` |
| **ORM** | Prisma |
| **UI** | shadcn/ui + Tailwind CSS |
| **Auth** | NextAuth.js |
| **Rate Limiting** | Upstash Redis |
| **Queue** | BullMQ (for background jobs) |
| **Logging** | Pino |

---

## Implementation Phases

### Phase 0: Foundation (Week 1-2)
- Monorepo (pnpm workspaces)
- TypeScript project references
- Prisma schema (all entities)
- Next.js 15 + shadcn/ui scaffold
- Groq + Claude AI router
- Core types + storage layer
- Docker Compose

### Phase 1: Discovery Engine (Week 3-5)
- Crawlee setup + Playwright
- Google Maps scraper
- State license DB scrapers (CA, TX, FL)
- Website validation pipeline
- Apollo + Hunter API integration
- Multi-source deduplication

### Phase 2: Signal Engine + Scoring (Week 6-7)
- Signal detection (all 35+ signal types)
- Groq scoring pipeline (bulk lead scoring)
- Claude deep scoring (complex leads)
- Warmth tier classification
- HOT lead alerting

### Phase 3: Enrichment Pipeline (Week 6-8)
- Company enrichment (Apollo, Clearbit)
- Contact enrichment (Hunter, Lusha, RocketReach)
- Personal email finding (AnyMail, Findymail)
- Phone finding + landline detection
- Social profile discovery

### Phase 4: Content Generation (Week 8-9)
- Groq + Claude routing for generation
- Email generation (personalized, multi-variant)
- LinkedIn message generation
- SMS template generation
- Style trainer
- A/B variant generator

### Phase 5: Outreach Execution (Week 9-11)
- SMTP email sender
- Warmup manager (auto-ramp)
- Multi-domain rotation
- Sequence builder
- Reply detection
- LinkedIn outreach (PhantomBuster)
- SMS sender (Twilio + TCPA)

### Phase 6: MCP Server (Week 11-12)
- All 24 MCP tools
- Natural language query interpreter
- Conversational prospecting workflow
- MCP config documentation

### Phase 7: Analytics + Intelligence (Week 12-14)
- Full analytics dashboard
- ROI tracking
- Signal-to-conversion analysis
- A/B test performance
- ICP refinement (Claude)
- Weekly digest scheduler

### Phase 8: Open Source (Week 14+)
- Documentation
- GitHub release
- Community setup

---

## What Makes This the Ultimate Platform

| What | Why It's Here |
|---|---|
| **25+ discovery channels** | Not just B2B or SMB — everything |
| **35+ signal types** | Every buying signal covered |
| **Dual AI model (Groq + Claude)** | Fast AND smart — 95% Groq tokens, 5% Claude |
| **On-demand + continuous discovery** | You ask, or it watches 24/7 |
| **Every outreach channel** | Email + LinkedIn + SMS + Voicemail |
| **Built-in warmup manager** | No domain reputation death |
| **TCPA-compliant SMS** | Consent forms, landline check, opt-out |
| **MCP-native** | Talk to it in plain English |
| **ROI tracking** | Signal → reply → meeting → deal |
| **Learning feedback loop** | Outcomes update signal weights |
| **Style training** | 3-5 emails → your voice |
| **ICP refinement** | AI learns from your wins |
| **Open source** | No black box, community-improved |
| **$0.01 cost per lead** | Groq makes bulk processing cheap |

---

## Realistic Benchmarks

| Scenario | Leads Found | Emailed | Replies | Meetings | Deal ($3K avg) |
|---|---|---|---|---|---|
| SaaS companies raised Series A, last 60d | 847 | 200 | 10-16 (5-8%) | 3-5 | 1 @ $3K |
| Plumbers, Austin TX, no website | 2,000 | 500 | 20-40 (4-8%) | 5-10 | 1-2 @ $3K |
| G2 negative reviews, [competitor] | 300 | 150 | 15-30 (10-20%) | 4-8 | 1-2 @ $3K |
| Federal IT contracts, last 30d | 500 | 200 | 12-20 (6-10%) | 3-6 | 1-2 @ $5K |
| Reddit posts asking about [category] | 400 | 200 | 8-16 (4-8%) | 2-4 | 1 @ $3K |
| Hiring VP of Sales (any company) | 1,500 | 400 | 16-32 (4-8%) | 4-10 | 1-2 @ $3K |
| **Combined monthly** | **5,000+** | **1,500** | **75-150** | **20-40** | **5-10 = $15-30K** |

**Campaign cost estimate (monthly):**
- Groq API: ~$50 (bulk scoring, extraction)
- Claude API: ~$100 (content generation, deep research)
- Hunter.io: ~$50 (email finding)
- SMTP: ~$20 (Resend free tier or $10)
- Crawlee scraping: $0 (self-hosted)
- **Total: ~$220/month** for unlimited leads

---

## One Last Thing

The app asks YOU questions when needed:

```
The app: "I found 3,200 plumbers in Texas without websites.
         Before I enrich them all, a few questions:
         
         1. Do you want to focus on a specific city or all of Texas?
         2. Should I prioritize businesses with 5+ reviews?
         3. Are you targeting commercial or residential?
         4. What's your typical deal size for this segment?
         
         Answer any or all, and I'll refine the list and 
         start generating content for the HOT leads first."
```

This is the ultimate lead generator. Let's build it.
