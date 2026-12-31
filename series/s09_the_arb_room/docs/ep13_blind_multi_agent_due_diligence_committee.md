# S09 Ep 13: Defending a Multi-Agent M&A Due Diligence Team at Legal & Investment Review

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** Three Blind Auditors Locking Independent Reports In Separate Envelopes  
> **Target Runtime:** ~6.1 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Sam pitches DiligenceAI, a multi-agent virtual data-room analyzer for $50M acquisitions. Playing General Counsel and VP of Corporate Development, Clara challenges six high-stakes flaws grounded in Shubham Saboo's awesome-llm-apps (anchored sequential reviewer bias, unverified financial table math, missing verbatim chunk citations, 80 idle deal-room VMs burning compute, external cloud inference on unannounced M&A crown jewels, and autonomous deal-verdict wording), issues a Hold, and approves Pass Two.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders chain two LLMs sequentially (creating anchoring bias), skip post-generation financial math verification, leave 80 deal-room agent VMs running idle, send unannounced M&A secrets to external APIs, and let AI print 'Recommended Buy' verdicts.
- **Production Rule:** Architect M&A AI around six institutional safeguards: 3-vendor Blind Panel + anonymized Round-2 debate (UPHOLD/REJECT/CONCEDE/MISSED), Pydantic verbatim chunk_id refusal + Stage-8 deterministic financial verifier, Elastic Snapshot Actor Fleet for idle rooms, private VPC or local Ollama + strict per-deal RLS isolation, and human Investment Committee final decision authority.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Harden our Multi-Agent M&A Due Diligence system using patterns from Shubhamsaboo/awesome-llm-apps: (1) parallel 3-model blind Round 1 + anonymized Round 2 debate, (2) typed verbatim chunk_id citations + deterministic insufficient_evidence refusal, (3) Stage-8 Python financial_claim_verifier auditing every margin and fiscal period, (4) elastic pause/resume snapshots for idle deal agents, (5) deal-scoped Postgres FORCE RLS + private VPC/ZDR inference, and (6) human-only final recommendation gates.
```

### Architecture / InfoSec Review Question

> How do you prevent Deal A's unannounced acquisition documents from ever bleeding into Deal B's retrieval index, stop two AI reviewers from rubber-stamping the same missed indemnity cap, and prove every EBITDA margin was verified in Python?

### Drop-In `AGENTS.md` Rule

- **S09-13:** For high-stakes M&A or investment multi-agent systems, eliminate anchoring bias via blind parallel review + anonymized debate, enforce typed verbatim citations plus deterministic financial post-verification, isolate deal rooms with FORCE RLS + private VPC inference, snapshot idle agents elastically, and keep final go/no-go verdicts strictly human.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [llm_panel_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/llm_panel_agent_team) — Parallel 3-vendor blind Round 1 + anonymized Round 2 debate defeating reviewer anchoring bias
- [financial_claim_verifier](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/financial_claim_verifier) — Deterministic post-generation numeric verification auditing margins and fiscal columns
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Pydantic @model_validator enforcing verbatim citations and deterministic refusal
- [agent_substrate_fleet](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_substrate_fleet) — Elastic actor snapshot fleet multiplexing idle stateful deal agents onto shared workers
- [ai_legal_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_legal_agent_team) — Human decision gate + private/local Ollama option for Tier 3 crown-jewel legal data rooms

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Opens: Pitching DiligenceAI For $50M Acquisitions

**Clara:** Welcome back to The ARB Room, Episode Thirteen! Today the stakes climb to fifty million dollars! Sam is pitching DiligenceAI, a multi-agent virtual data-room analyzer for corporate acquisitions. Every multi-agent safeguard we test comes straight from Shubham Saboo's Awesome LLM Apps repo on GitHub. I am sitting across the boardroom as General Counsel and VP of Corporate Development.

**Sam:** Thanks Clara! When we evaluate a fifty-million-dollar target, bankers drop four thousand contracts, tax filings. Financial statements into a virtual data room with a fourteen-day exclusivity clock! DiligenceAI deploys a Writer Agent to draft our red-flag memo, a Reviewer Agent to double-check it. Outputs a crisp Buy or Pass recommendation!

**Clara:** Cutting diligence lag is worth millions, Sam! Yet picture our mental model: Three Independent Auditors Sealing Blind Reports Inside Separate Envelopes Before Comparing Notes! One missed change-of-control clause or one wrong EBITDA column costs our board ten million dollars. Let us test six Pass-One flaws!

### Act 2: Trap 1: Sequential Reviewer Anchoring Bias

**Clara:** Blocker One! Your Reviewer Agent reads the Writer Agent's finished memo first and asks 'anything to add? ' That triggers massive anchoring bias. The second model politely rubber-stamps the first model's blind spots and misses the exact same hidden customer termination clause!

**Sam:** Fix One straight from Shubham Saboo's LLM Panel Agent Team! Round One sends the exact same contract pack in parallel to three distinct model families with ZERO cross-visibility! Round Two strips all vendor identities and forces every model to explicitly mark conflicting claims UPHOLD, REJECT, CONCEDE, or MISSED! Only defects surviving real cross-examination reach our deal memo!

### Act 3: Traps 2 & 3: Missing Verbatim Citations & Unverified EBITDA Math

**Clara:** Blockers Two and Three! First, if a target company never uploaded its cybersecurity insurance policy, your agent happily extrapolates vague comfort prose instead of refusing! Second, even when RAG opens the exact right Audited Financials page. LLMs routinely grab FY24 adjusted EBITDA instead of FY25 GAAP EBITDA and miscalculate valuation multiples!

**Sam:** Fix Two from Typed RAG PydanticAI. Enforce a strict model validator requiring verbatim quoted spans. Retrieved chunk IDs whenever answered equals true, failing closed to MISSING DOCUMENT when evidence is absent! Fix Three from Financial Claim Verifier. Deterministic Python parses every financial table cell, checks fiscal period headers, and recomputes every EBITDA margin and multiple BEFORE any partner reads the memo!

### Act 4: Traps 4 & 5: 80 Idle Deal-Room VMs & Unannounced M&A Crown Jewels

**Clara:** Blockers Four and Five! Unannounced acquisitions are Material Non-Public Information under SEC rules! You put all active deals inside ONE shared vector database without deal-scoped RLS AND sent target financials over a public multi-tenant endpoint! Plus, keeping eighty long-running deal agent sandboxes warm across three months burns twenty thousand dollars in idle cloud compute!

**Sam:** Fix Four straight from AI Legal Agent Team. Isolate EVERY deal room with strict Postgres FORCE RLS plus dedicated KMS keys. Run inference strictly inside our private cloud VPC (or local Ollama enclave) with zero external data retention! Fix Five from Agent Substrate Fleet. Snapshot idle deal agents' state to encrypted storage on pause and multiplex eighty rooms onto fifteen shared workers so compute scales strictly with active concurrency!

**Clara:** And because every deal sits inside its own isolated KMS prefix. RLS deal_id, if we pass on an acquisition, clicking Certified Deal Purge deletes 100 percent of seller docs, chunks. Snapshots in sixty seconds to satisfy the NDA!

### Act 5: Trap 6: Autonomous 'Buy / Pass' Verdict Liability

**Clara:** Blocker Six: NEVER print an AI 'Recommended Buy' or 'Fair Price' stamp inside an M and A memo! Board fiduciary duty belongs 100 percent to human executives and licensed outside counsel. DiligenceAI must surface strictly quote-anchored risks, verified numeric tables, and missing-document gaps!

**Sam:** Done! DiligenceAI outputs an Evidence and Risk Triage Packet only, hiding unresolved panels cleanly instead of inventing filler commentary. Hands full Buy or Pass judgment to the Investment Committee!

### Act 6: Pass One Verdict: Conditional Hold Across All Six Deal Walls

**Clara:** Pass One verdict: CONDITIONAL HOLD! Return next week with three-vendor blind debate, Pydantic verbatim citation refusals, Python EBITDA verification. Private VPC deal-scoped FORCE RLS, elastic actor snapshots, and human-only verdict packets!

**Sam:** Building an institutional-grade deal engine! Give us one week to wire every guard and test cross-deal isolation cleanly!

### Act 7: Pass Two Return: Blind Debate, Verified Math & Zero Cross-Deal Leaks

**Sam:** Welcome to Pass Two, Clara! We back-tested DiligenceAI on two historical acquisitions! Our three-vendor blind panel caught two subtle change-of-control clauses our old sequential reviewer missed! Pydantic validators forced 100 percent verbatim page citations and flagged every missing insurance certificate honestly, while Python audited every EBITDA margin against raw spreadsheets!

**Sam:** Automated RLS tests verified Deal A users receive ZERO chunks or vectors from Deal B! Private VPC inference kept all MNPI strictly inside our boundary, elastic snapshots cut idle compute bills by eighty percent. All Buy or Pass wording is gone!

**Clara:** Independent blind auditors, verified Python math, airtight deal walls, and clear human fiduciary authority! Pass Two verdict: APPROVED FOR LIVE DEAL ROOMS!

### Act 8: Pass Two Approved: Institutional M&A Multi-Agent Architecture

**Sam:** Blind independent envelopes, anonymized cross-examination, verbatim citations, Python math verification, deal-scoped private VPC isolation, and human verdicts! Huge thanks again to Shubham Saboo and Awesome LLM Apps.

**Clara:** Next up is our grand Season One Finale of The ARB Room, Episode Fourteen: The Final ARB Gauntlet! Six tough reviewers in ONE room, and Sam goes for a clean Pass-One unanimous approval!
