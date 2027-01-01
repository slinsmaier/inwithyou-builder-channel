# S12 Ep 11: Blueprint 27: Autonomous Enterprise Account Dossier & Deep Research Canvas

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Deep Research & Shared-State Canvases)  
> **Mental Model:** War-Room Research Desk Pinning Verified Evidence Cards Onto One Shared Glass Wall  
> **Target Runtime:** ~7.4 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Account executives spend six hours before every major enterprise pitch piecing together 10-K filings, executive interviews, tech-stack signals, and past CRM notes into a messy slide deck. Inspired by Shubham Saboo's awesome-llm-apps (`ai-deep-research-agent` and `ai_vc_due_diligence_agent_team`), Clara and Sam build a shared-state Deep Research Canvas with tiered specialist models, live step streaming, and strict citation pinning.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Blocking an HTTP endpoint for 90 seconds while one giant prompt browses the web, dumping an uncited wall of markdown into a chat bubble with broken links and empty placeholder sections.
- **Production Rule:** Stream typed research state deltas onto a shared AG-UI / CopilotKit canvas so sellers watch and steer live steps, run parallel role-specialized workers (fast Flash models for extraction, stronger Pro model for executive synthesis) with hard URL-bound citations, hide unresolved panels cleanly, and require human review before exporting to CRM or Google Slides.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Architect our Enterprise Account Dossier Canvas based on `ai-deep-research-agent` and `ai_vc_due_diligence_agent_team` from Shubhamsaboo/awesome-llm-apps: (1) Next.js + AG-UI shared state holding plan steps, source cards, and editable sections, (2) parallel fan-out workers using fast extraction models for SEC/news/CRM reads and a strong synthesis model for final insights, (3) strict URL + quote provenance rejecting uncited claims, and (4) hide empty sections cleanly instead of fabricating filler.
```

### Architecture / InfoSec Review Question

> When our research agent combines public 10-K filings with private Salesforce opportunity notes, how do we verify the rep's CRM territory permissions and guarantee private deal notes never leak into external web search queries?

### Drop-In `AGENTS.md` Rule

- **S12-11:** Structure deep-research apps around a live co-edited shared-state canvas, separate internal CRM reads from external web search queries to prevent data leakage, tier fast extraction vs. strong synthesis models, and hide unresolved panels rather than inventing filler.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai-deep-research-agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-deep-research-agent) — Shared-state AG-UI / CopilotKit deep-research canvas streaming live plan steps, verified source cards, and co-editable report sections
- [ai_vc_due_diligence_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_vc_due_diligence_agent_team) — Role-specialized sequential/parallel pipeline pairing fast extraction models with stronger synthesis models and typed handoff contracts

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Killing 6-Hour Pre-Call Research Fire Drills

**Clara:** Welcome to Episode Eleven of Build It Right Season Two! Today we build Blueprint Twenty-Seven: an Autonomous Enterprise Account Dossier and Deep Research Canvas! This blueprint combines `ai-deep-research-agent` and `ai_vc_due_diligence_agent_team` from Shubham Saboo's `awesome-llm-apps` repository.

**Sam:** Before a million-dollar renewal or new logo pitch, account teams burn six hours digging through SEC 10-K filings, earnings transcripts, hiring trends, and internal Salesforce notes! When they paste the company name into a plain chatbot, they wait ninety seconds staring at a spinning wheel and get a wall of unverified fluff with hallucinated revenue numbers!

**Clara:** Picture our mental model: A War-Room Research Desk Pinning Verified Evidence Cards Onto One Shared Glass Wall! The executive watches each evidence card snap onto the board in real time, deletes irrelevant angles mid-run, and sees the exact source URL stapled to every single claim!

### Act 2: Shared-State Research Canvas Over AG-UI / CopilotKit

**Clara:** Borrow the shared-state architecture from `ai-deep-research-agent`! Instead of a blocking HTTP call, our Python backend streams typed AG-UI state deltas to a Next.js canvas! Within two seconds, the seller sees four proposed research tracks: Financials, Strategic Priorities, Leadership Changes, and Past Internal History! The seller can uncheck a track or add a custom question BEFORE the heavy run finishes!

**Sam:** Both the rep and the agent co-edit the exact same structured dossier object! If the rep edits a bullet in the Executive Summary, the backend receives that delta silently and preserves the human wording when refreshing financial charts!

### Act 3: Role-Specialized Fan-Out + Smart Model Tiering

**Sam:** Now apply the multi-agent model tiering from `ai_vc_due_diligence_agent_team`! Never burn an expensive Pro reasoning model just scraping raw SEC tables and news articles! Fan out cheap, fast Flash extraction workers in parallel with strict JSON schemas! Then pass ONLY the compact verified facts to a single strong Pro Synthesizer to connect the strategic dots!

**Clara:** Cap each worker with a strict five-page and fifteen-second tool budget! Total wall-clock time drops from four minutes to twenty-five seconds, and cost per account dossier drops under twelve cents!

### Act 4: The Data-Leak Wall: Never Put Private CRM Notes In Web Queries

**Clara:** Stop and catch a sneaky security leak that fails InfoSec reviews instantly! Suppose one mega-agent reads confidential Salesforce notes saying 'CFO exploring divestiture' and runs a public Google search on that phrase. You just leaked private deal intelligence to an external search engine!

**Sam:** Fix it structurally! Keep the Public Web Worker physically separate from the Internal CRM Worker! The Public Worker receives ONLY the public company name and ticker! The CRM Worker runs with the logged-in rep's exact Salesforce territory permissions! The two streams merge strictly INSIDE your private backend at synthesis time!

### Act 5: Quote-Pinned Citations & Hiding Unresolved Panels

**Sam:** What happens when the target account is a private family-owned manufacturer with zero SEC filings? Bad research apps render an empty 'Financial Highlights' card filled with made-up estimates! Follow our golden invariant: if a worker returns `insufficient_evidence`, HIDE that panel cleanly instead of displaying empty chrome or speculative filler!

**Clara:** Every surviving insight card must carry a verified `source_url` and exact quoted passage checked against the fetched source dictionary! Any bullet missing verified provenance gets stripped automatically before hitting the screen!

### Act 6: Human Draft Gate Before Exporting To CRM Or Slides

**Clara:** When the rep loves the board on screen, one click exports a clean Google Doc or Slides draft into their own folder! The agent NEVER emails a prospect, NEVER overwrites CRM forecast fields, and keeps every source footnote intact inside speaker notes!

**Sam:** In CI, we test the whole pipeline against saved JSON filing fixtures with zero live web calls. Every test proves missing metrics hide cleanly and zero CRM fields reach web search!

### Act 7: Takeaway: Live Co-Edited Evidence Beats Wall-Of-Text Chat

**Clara:** Lock in Blueprint Twenty-Seven! Stream live steps to a co-edited canvas, split public web searches from internal CRM reads, pair Flash extractors with a Pro synthesizer, and hide unresolved panels cleanly! Next up: Blueprint Twenty-Eight, building a Local-First Private HR Recruiting Team with zero external PII egress!

**Sam:** All `ai-deep-research-agent` and `ai_vc_due_diligence_agent_team` links plus the prompt blueprint are waiting in the Episode Eleven study guide!
