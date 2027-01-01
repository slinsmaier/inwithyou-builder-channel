# S15 Ep 03: Capstone Ch 03: The 1-Page PRD & Non-Functional Requirements Spec

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 1 · Discovery, Sizing & Architecture Blueprint)  
> **Mental Model:** Signed Building Permit Listing Exact Load Limits, Fire Exits & Inspection Tests  
> **Target Runtime:** ~7.0 min

---

## 1. The Workplace Incident

Vague feature wishlists cause AI coding agents and engineers alike to guess silently on error handling, file-size limits, backups, and timeouts. Clara and Sam draft Meridian Global's exact 1-Page PRD + Non-Functional Requirements (NFR) table locking latency, RPO/RTO, retention, and testable acceptance criteria.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Writing only happy-path user stories ('User uploads PDF and sees renewal date') with zero Non-Functional Requirements (file size caps, response budgets, backup RPO/RTO, audit retention, failure UX) so the AI guesses weak defaults everywhere.
- **Production Rule:** Pair every 1-page PRD with an explicit 6-row Non-Functional Requirements (NFR) table (Latency budgets, File/Input limits, Availability/RPO/RTO, Audit Retention, Regional Residency, and Accessibility) plus Given-When-Then acceptance criteria covering failure states.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before scaffolding Meridian Global's Spend Hub, complete our 1-Page PRD + NFR Spec: write 5 crisp Given-When-Then user journeys (including broken PDF upload, duplicate invoice retry, and unauthorized regional access), plus a 6-row NFR table locking p95 latency, 50MB PDF limit, RPO <= 5m / RTO <= 30m, 7-year financial audit retention, and explicit timeout banners.
```

### Architecture / InfoSec Review Question

> What happens when a user uploads a corrupted 80MB scanned contract or double-clicks 'Flag Invoice Dispute' on shaky airport Wi-Fi: is that exact failure behavior written in our spec before coding?

### Drop-In `AGENTS.md` Rule

- **S15-03:** Never hand an AI coding agent a happy-path wishlist alone; include explicit Non-Functional Requirements (latency, limits, RPO/RTO, 7-year retention) and failure-path Given-When-Then tests on page one.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Happy-Path Wishlists Make Coding Agents Invent Dangerous Defaults

**Clara:** Welcome to Chapter Three! Here is the golden rule of building software with AI coding agents. Anything left unwritten in your spec gets silently guessed by the model, and models usually pick lazy demo shortcuts! Write 'User uploads contract PDF,' and your agent accepts two-gigabyte files straight into container RAM with zero timeout handling!

**Sam:** Hold this mental model: A Signed Building Permit Specifying Exact Floor Load Limits, Fire Exits, And Passing Inspection Tests! Today we lock Meridian Global's One-Page PRD plus our Non-Functional Requirements table!

### Act 2: The 4 Core V1 User Journeys (Crisp Given-When-Then Format)

**Sam:** We keep Meridian's V1 features to FOUR razor-sharp journeys! Journey One: Procurement uploads a signed vendor PDF and gets an instant `202 Accepted` receipt. Our worker extracts renewal dates and rate cards into a draft awaiting one-click human confirmation! Journey Two: automated ninety, sixty, and thirty-day renewal alerts fire cleanly to the named contract owner!

**Clara:** Journey Three: nightly NetSuite invoice lines run through deterministic Python math comparing billed prices against confirmed rate cards. Any variance above one percent routes straight to Finance AP with the exact PDF page highlighted! Journey Four: Legal searches clauses with mandatory verbatim quotes and clean refusal when absent! We also specify failure journeys: broken PDFs enter manual review, double clicks deduplicate via `Idempotency-Key`, and cross-entity URLs return HTTP 403!

### Act 3: The 6-Row Non-Functional Requirements (NFR) Table That Wins ARB Reviews

**Clara:** Engineers call operational rules Non-Functional Requirements, or NFRs! Put six hard numbers right on page one of Meridian's spec! One: interactive dashboard loads under three hundred milliseconds p95, while PDF extraction runs asynchronously under forty-five seconds! Two: max upload fifty megabytes, PDF-only, virus-scanned! Three: Point-In-Time backup recovery RPO under five minutes and RTO under thirty minutes!

**Sam:** Four: seven-year immutable retention on all contracts, approvals, and invoice flags, zero hard deletes! Five: strict EU residency for German entities and US residency for North America! Six: business-hours ninety-nine-point-five percent availability with clear maintenance windows!

### Act 4: Explicit UI States For Every Critical Button (No Optimistic Green Lies)

**Sam:** Write the exact four screen states directly into our PRD for every money or approval button like 'Confirm Rate Card' or 'Flag Overcharge'! State One: clear idle button! State Two: disabled spinner in flight blocking double taps! State Three: verified green receipt badge showing the real database ID ONLY after HTTP `2xx` returns! State Four: calm amber retry banner on timeout or exact plain-English reason on `4xx`!

**Clara:** Specifying all four screen states up front prevents AI coding agents from faking optimistic green checkmarks or silently swallowing errors in empty `catch` blocks!

### Act 5: Converting Every Spec Line Into Automated Acceptance Tests

**Clara:** Every single line in our PRD converts directly into an automated test! 'Given a Frankfurt Finance user, When they request US Contract 4092, Then the API returns HTTP 403 with zero body leakage!' 'Given a 105-dollar invoice against a 100-dollar contracted rate, When nightly reconciliation runs, Then deterministic Python flags a five-dollar variance with zero LLM involvement!'

**Sam:** Procurement, Finance AP, Legal, and Security all read that exact single page in five minutes, sign off cleanly, and zero surprise scope debates derail our build!

### Act 6: Chapter 03 Locked: 1-Page PRD, 6 Hard NFRs & Testable Failure States

**Clara:** Chapter Three is locked! Our signed building permit covers every core journey, failure state, UI lock, and hard NFR so zero agents guess lazily! Next up in Chapter Four: Meridian Global's Data Classification Map and Threat Model: identifying our top five attack paths BEFORE we draw schemas!

**Sam:** Download Meridian Global's complete 1-Page PRD and NFR Spec inside the Chapter Three study guide! See you in Chapter Four!
