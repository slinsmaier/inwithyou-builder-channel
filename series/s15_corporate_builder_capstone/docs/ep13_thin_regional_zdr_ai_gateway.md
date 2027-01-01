# S15 Ep 13: Capstone Ch 13: Meridian's Thin Regional ZDR AI Gateway & Smart Model Routing

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 3 · Guarded AI Layer, Verified RAG, Blind Panels & Evals)  
> **Mental Model:** Central Diplomatic Mail Switchboard Routing EU Envelopes Strictly Inside Frankfurt With Zero Copies Kept  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Phase Three begins! Before calling a single LLM for Meridian Global, Clara and Sam build one thin internal AI Gateway enforcing Zero Data Retention contracts, Frankfurt EU-Central pinning, fast-vs-strong model routing, prompt caching, and hard daily spend breakers.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Scattering direct OpenAI or Anthropic SDK calls with hardcoded model names across 15 files, accidentally sending German contracts to US servers and paying flagship prices for trivial extraction tasks.
- **Production Rule:** Route every LLM call through one thin server-side `ai_gateway` module that pins EU subsidiaries strictly to Frankfurt ZDR endpoints, routes simple extraction to fast Flash-tier models and complex legal synthesis to Pro-tier models, enables prompt prefix caching, and enforces hard tenant spend caps.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Implement Meridian Global's thin `agents/gateway.py` proxy: wrap all model calls behind a single typed interface, pin `EU` subsidiaries strictly to Frankfurt ZDR Vertex AI with global fallback disabled, route bulk PDF extraction to `flash` and blind legal synthesis to `pro`, enable system-prompt caching, and enforce per-subsidiary daily token caps with offline mock tests.
```

### Architecture / InfoSec Review Question

> Can you prove in code that zero German subsidiary contract text ever routes to a US model server, even if Frankfurt experiences a temporary outage?

### Drop-In `AGENTS.md` Rule

- **S15-13:** Route all enterprise LLM traffic through one thin server-side AI Gateway enforcing ZDR endpoints, regional pinning with fail-closed fallback, Flash-vs-Pro tier routing, prompt caching, and hard daily spend caps.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Welcome To Phase 3: Never Scatter Raw LLM SDK Calls Across Your App

**Clara:** Welcome to Phase Three of our Meridian Global Capstone! Phase Two gave us an ironclad Postgres vault, Okta SSO, async PDF mailroom, deterministic variance engine, and dbt Gold marts. Now we wire Meridian's supervised AI Analyst Wing! Rule One: NEVER scatter raw model SDK calls across fifteen random backend files!

**Sam:** Hold this mental model: A Central Diplomatic Mail Switchboard Inspecting Every Envelope Before It Leaves The Building! German letters stay strictly inside Frankfurt with zero copies kept! Every single AI call inside Meridian passes through ONE thin internal file: `agents/gateway. py`!

### Act 2: Gate 1: Strict Regional Pinning & Zero Data Retention (Fail Closed!)

**Sam:** Watch out for a sneaky cloud trap! Many AI libraries silently fail over from Europe to US servers if a European region slows down for ten seconds! For Meridian GmbH in Frankfurt, that silent fallback violates our EU data residency commitment immediately!

**Clara:** Our gateway reads the verified `subsidiary. region` straight from Postgres, never from browser headers! US tenants route to US-East Zero Data Retention endpoints. EU tenants route strictly to Frankfurt `europe-west3` Zero Data Retention endpoints with global fallback explicitly disabled! If Frankfurt blips, the async PDF job simply retries cleanly in twenty-five seconds instead of breaking German residency!

### Act 3: Gate 2: Smart Flash-Vs-Pro Routing & Prompt Prefix Caching (Save 75% Cost!)

**Clara:** Remember our CFO's lean pilot budget! Instead of sending every routine PDF page to our priciest reasoning model, our gateway routes by task tiers! Fast, inexpensive `flash` models handle bulk contract metadata extraction and clause classification. Strong `pro` models run ONLY on complex indemnity comparisons inside our Legal review panel!

**Sam:** We also lock our static system instructions and schema definitions at the very top of every prompt so provider prefix caching kicks in automatically! That cuts repeated input token costs by another seventy-five percent while slashing latency in half! Every regional team sees fast interactive replies while our monthly invoice stays predictably flat!

### Act 4: Gate 3: Model Portability & Hard Daily Spend Circuit Breakers

**Sam:** Six months from now, a better or cheaper model will inevitably launch! Because every Meridian feature calls `gateway. extract_structured()` instead of raw vendor SDKs, swapping providers takes editing ONE configuration line and running our golden eval suite, never rewriting forty files!

**Clara:** Even better, every gateway call checks a fast Redis daily spend counter per subsidiary! If a bug spikes daily token spend past twenty-five dollars on one entity, the circuit breaker trips cleanly! Engineering gets an instant Slack alert, and runaway bills stop dead in their tracks!

### Act 5: Offline Deterministic Mock Mode & Zero-PII Token Telemetry

**Clara:** Every gateway call writes clean JSON telemetry: `trace_id`, subsidiary ID, model tier, token counts, latency, and estimated cents, with ZERO contract prose or PII ever printed to logs! And our offline pytest suite verifies EU endpoint pinning, spend-cap lockouts, and schema timeouts in one second using zero live API keys!

**Sam:** Now we know to the exact fraction of a cent what every uploaded vendor contract costs Meridian to process: roughly four cents per forty-page MSA! Having clean per-contract cost telemetry turns CFO budget reviews from nervous guesses into calm, transparent unit-economics spreadsheets!

### Act 6: Chapter 13 Locked: Regional ZDR Gateway, Tier Routing & Spend Breakers

**Clara:** Chapter Thirteen is locked! Meridian's central AI switchboard now enforces regional ZDR pinning, smart tier routing, prompt caching, and hard daily spend breakers on every single call! Next up in Chapter Fourteen: wiring Meridian's Permissioned Hybrid RAG with `pgvector`, `FORCE RLS`, mandatory verbatim citations, and clean fail-closed refusals!

**Sam:** Grab `agents/gateway. py` and our EU-pinning unit tests inside the Chapter Thirteen study guide! See you in Chapter Fourteen!
