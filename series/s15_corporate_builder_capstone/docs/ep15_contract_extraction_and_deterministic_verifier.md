# S15 Ep 15: Capstone Ch 15: Structured PDF Rate Extraction & Post-Generation Claim Verifier

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 3 · Guarded AI Layer, Verified RAG, Blind Panels & Evals)  
> **Mental Model:** Junior Analyst Typing Draft Numbers Followed By A Senior CPA Checking Every Column Against Original Ink  
> **Target Runtime:** ~5.7 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Even when retrieval finds the exact right rate-card page, LLMs regularly pick the wrong fiscal year column, swap EUR for USD, or miscalculate volume tiers. Clara and Sam wire Meridian's structured extraction proposer behind a deterministic Post-Generation Verifier and side-by-side human confirmation UI.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Extracting renewal dates and unit prices from a 40-page supplier PDF with one LLM call and writing the JSON directly into Meridian's active `rate_card_items` database table.
- **Production Rule:** Run structured extraction strictly into a `draft` status, pass every extracted date, currency, and price through a deterministic Post-Generation Verifier (`financial_claim_verifier` pattern from `Shubhamsaboo/awesome-llm-apps`) checking raw page text, currency symbols, and date order, then require one-click Procurement review side-by-side with highlighted PDF ink before activating.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build Meridian Global's Contract Extraction & Post-Generation Verifier pipeline (`agents/rate_extractor.py`) modeled on `financial_claim_verifier` in `Shubhamsaboo/awesome-llm-apps`: extract renewal dates, notice windows, and unit rates into a typed Pydantic `ContractDraft` strictly in `draft` state, run deterministic checks verifying every extracted number and currency exists verbatim on its cited page plus valid date order, and flag low-confidence fields for human review.
```

### Architecture / InfoSec Review Question

> If an LLM reads the right PDF page but accidentally grabs Year-1 pricing instead of Year-2 pricing or converts EUR into USD, how does our architecture stop that bad number from reaching live invoice checks?

### Drop-In `AGENTS.md` Rule

- **S15-15:** Treat LLM PDF extraction strictly as an unverified draft proposer; run a deterministic Post-Generation Claim Verifier checking raw numbers, currencies, units, and date logic before requiring human side-by-side activation.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [financial_claim_verifier](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/financial_claim_verifier) — Post-generation deterministic numeric and tabular claim verification preventing wrong-column and currency-swap errors

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Scariest Enterprise AI Bug: Right Page Retrieved, Wrong Column Extracted!

**Clara:** Welcome to Chapter Fifteen! Here is a painful lesson proved inside Shubham Saboo's `financial_claim_verifier` project in `awesome-llm-apps`! Your RAG pipeline can retrieve the EXACT right page of a supplier rate table. Yet frontier LLMs STILL grab the Year-One column instead of Year-Two, drop a decimal, or turn Euros into Dollars!

**Sam:** Hold this mental model: A Junior Analyst Typing Up Draft Numbers Followed By A Senior CPA Checking Every Single Digit Against The Signed PDF Before Approving! The LLM proposes fast; deterministic code and human eyes verify every cent!

### Act 2: Stage 1: Typed Draft Extraction With Mandatory Page Coordinates

**Sam:** When our async PDF worker finishes OCR on a new vendor MSA, it calls our `flash` tier via `gateway. py` requesting a strict Pydantic `ContractDraft` JSON object! Every extracted renewal date, notice window, and unit price MUST include its exact `source_page` number and raw table snippet! And the worker is physically restricted to saving rows with `status = 'draft'`, NEVER `'confirmed'`!

**Clara:** Before extraction even starts, deterministic code strips Restricted bank IBANs completely. It wraps raw PDF pages inside isolated XML data tags so vendor prose stays inert input data, NEVER system instructions!

### Act 3: Stage 2: Meridian's 4-Rule Deterministic Post-Generation Verifier

**Clara:** Now our deterministic Python Post-Generation Verifier inspects the AI draft in ten milliseconds! Check One: does the exact extracted numeric value (`48. 50`) physically appear on the cited PDF page? Check Two: does the currency (`EUR` vs `USD`) match the currency symbol printed on that page AND the subsidiary's contract currency? Check Three: is `renewal_date` strictly after `effective_date`, with `notice_days` between fifteen and one hundred eighty? Check Four: does Python recompute every multi-tier subtotal cleanly?

**Sam:** Any field failing one of those four checks receives a bright amber `VERIFY_REQUIRED` warning chip! Instead of hiding uncertainty, our verifier points Procurement's eyes straight at the exact ambiguous line!

### Act 4: Stage 3: Side-By-Side Human Confirmation UI (Zero Blind Auto-Activate!)

**Sam:** Look at how fast and delightful our Procurement confirmation screen feels! On the left sits the scanned contract opened straight to page twelve with the rate table highlighted. On the right sits the verified draft showing green checkmarks on matched figures and amber flags on tricky tiers! One buyer reviews and confirms an entire forty-page MSA in thirty seconds flat!

**Clara:** The moment Procurement clicks 'Confirm Rate Card,' FastAPI flips status from `draft` to `confirmed`! It stamps the buyer's Okta ID into `audit_events` and activates that rate card for tonight's deterministic NetSuite invoice checks!

### Act 5: Cutting Error Rates From 8% Down To <0.2% While Keeping 95% Time Savings

**Clara:** Remember our CFO's Kill Gate from Chapter One: abort the pilot if math error rates exceed two percent! Auto-writing raw LLM JSON hits roughly eight percent silent column or currency bugs, killing the project instantly! Pairing our deterministic verifier with thirty-second human sign-off slashes error rates below zero point two percent while STILL saving Procurement ninety-five percent of manual typing!

**Sam:** Our offline CI tests feed tricky multi-column EUR/USD tables and swapped dates straight into our verifier to guarantee every single trap gets flagged automatically!

### Act 6: Chapter 15 Locked: Draft Proposers, Deterministic Verifier & Side-By-Side Ink

**Clara:** Chapter Fifteen is locked! Every extracted rate card digit and renewal date now passes deterministic Python verification plus thirty-second side-by-side human sign-off before touching active invoice math! Next up in Chapter Sixteen: building Meridian's Blind 3-Model Legal Review Panel to catch sneaky contract traps with zero single-model blind spots!

**Sam:** Download our 4-rule Post-Generation Verifier code and golden test fixtures inside the Chapter Fifteen study guide! See you in Chapter Sixteen!
