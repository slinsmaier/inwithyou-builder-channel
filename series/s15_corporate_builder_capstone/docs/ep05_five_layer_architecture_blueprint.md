# S15 Ep 05: Capstone Ch 05: Meridian Global's Complete 5-Layer Architecture Blueprint

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 1 · Discovery, Sizing & Architecture Blueprint)  
> **Mental Model:** Five-Floor Central Bank Cutaway Showing Exact Doors, Dumbwaiters & Forbidden Crossings  
> **Target Runtime:** ~7.0 min

---

## 1. The Workplace Incident

Before a single file is created, Clara and Sam draw Meridian Global's complete 5-Layer Architecture Diagram: locking exact responsibilities and strict 'Forbidden Lists' across Frontend Lobby, API Window, Stateless Backend, Postgres + Storage Vault, and Async/AI Mailroom.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Dumping UI components, SQL queries, LLM API keys, PDF parsing loops, and authorization checks into one tangled Next.js folder where every boundary blurs together.
- **Production Rule:** Draw and commit Meridian's explicit 5-Layer Architecture Map (`docs/ARCHITECTURE.md`) stating BOTH what each layer owns AND what it is strictly forbidden from doing: Browser Lobby (UI only), API Window (typed contracts + rate limits + SSO cookies), Stateless Backend (deterministic auth, variance math, transactions), Vault (Postgres RLS + `pgvector` + S3 PDFs), and Async/AI Wing (Redis workers + ZDR AI Gateway behind policy gates).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Generate Meridian Global's `docs/ARCHITECTURE.md` mapping all 5 layers (Frontend Lobby, API Window, Stateless Backend, Durable Vault, Async/AI Analyst Wing): for every single layer list (1) owned responsibilities, (2) exact technology, (3) strict FORBIDDEN actions, and (4) the exact request trace for uploading a PDF and auditing an invoice.
```

### Architecture / InfoSec Review Question

> Can a new engineer or external auditor look at one diagram and verify instantly that browser code holds zero secrets, HTTP handlers never block on slow PDF parsing, and LLMs never touch Postgres directly?

### Drop-In `AGENTS.md` Rule

- **S15-05:** Commit a crisp 5-Layer Architecture Map (`docs/ARCHITECTURE.md`) with explicit 'Forbidden' rules per layer before creating application code, enforcing strict separation across Browser, API, Backend, Vault, and Async/AI.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Bringing Series 01's 5-Room Central Bank To Life On Meridian Global

**Clara:** Welcome to Chapter Five! Remember Module Zero of Series One: our Five-Room Private Central Bank? Today we draw that exact Five-Layer Architecture Diagram for Meridian Global's Spend Hub! The secret trick of senior architects: for every layer, write BOTH what it owns AND what it is strictly FORBIDDEN from doing!

**Sam:** When we commit this diagram into `docs/ARCHITECTURE. md` and point our AI coding agent at it, the agent stops sneaking database calls into React files or parsing giant PDFs inside live web requests!

### Act 2: Layers 1 & 2: The Browser Lobby & The Typed API Teller Window

**Clara:** Layer One is the Browser Lobby: Next.js static assets served fast via CDN! Owns clean dashboards, PDF page viewers, and disabled-button UX! Strictly FORBIDDEN: zero API keys, zero `localStorage` auth tokens, zero trusted dollar calculations or role enforcement! Layer Two is our Typed API Window! Owns HTTPS termination, `HttpOnly Secure SameSite` SSO cookies, strict `Cache-Control: private, no-store`, typed request validation, per-user rate limits, and a fast `/health` endpoint!

**Sam:** Every Layer-Two route returns real HTTP `4xx`/`5xx` status codes and explicitly allowlisted JSON fields, never raw database rows leaking hidden internal metadata!

### Act 3: Layers 3 & 4: Stateless Back Office & Durable Postgres + S3 Vault

**Sam:** Layer Three is our Stateless Back Office! Zero sessions or temp PDFs saved on local container disk! Owns verified RBAC ownership checks, deterministic invoice variance math in integer cents, atomic ACID database transactions, and `Idempotency-Key` enforcement! Kill any running container mid-shift and zero users notice!

**Clara:** Layer Four is the Durable Vault! Managed PostgreSQL enforces `FORCE ROW LEVEL SECURITY` via a `NOBYPASSRLS` app role, strict foreign keys, `ON DELETE RESTRICT` soft deletes, and `pgvector` embeddings! Binary contract PDFs live strictly in KMS-encrypted Object Storage with only object keys stored in SQL, while overnight ELT feeds our dbt Gold Spend Marts!

### Act 4: Layer 5: The Async Mailroom & Supervised AI Analyst Wing

**Clara:** Layer Five is our Async Mailroom and Supervised AI Analyst Wing! Anything slower than five hundred milliseconds: PDF OCR, contract clause extraction, NetSuite syncs, renewal emails: runs asynchronously via Redis workers with exponential backoff and a Dead-Letter Queue! Inside the AI Wing, models act strictly as untrusted PROPOSERS routed through our regional ZDR AI Gateway! Strictly FORBIDDEN: zero direct SQL writes, zero unverified payout actions!

**Sam:** Trace one click cleanly across all five layers! Procurement drops a PDF in Layer One, and Layer Two validates file size and SSO cookies. Layer Three streams bytes straight to S3, writes a `pending` Postgres row, and returns `202 Accepted` in 180 milliseconds! Then a Layer Five worker extracts clauses via ZDR AI and saves a `draft` awaiting human confirmation!

### Act 5: Why This Single Diagram Cuts ARB Review Time By 80%

**Sam:** Watch what happens when you hand InfoSec, Data Engineering, and Core Engineering this single crisp five-layer diagram BEFORE writing code! Every reviewer sees immediately where data lives, where auth checks fire, and where AI stops! Feedback arrives on day five instead of blocking launch on week six!

**Clara:** Keep `docs/ARCHITECTURE. md` living right inside Git: whenever a Pull Request adds a new external vendor or queue, updating the diagram is part of the same PR!

### Act 6: Chapter 05 Locked: All 5 Layers Drawn, Traced & Hard-Walled

**Clara:** Chapter Five is locked! All five layers of Meridian Global's architecture are cleanly bounded, traced end-to-end, and armed with explicit Forbidden lists! Next up in Chapter Six: completing Phase One: initializing our Git repo, dropping our Master `AGENTS. md` rules, and wiring automated CI gates before writing a single feature!

**Sam:** Download Meridian Global's complete `docs/ARCHITECTURE. md` Mermaid diagram inside the Chapter Five study guide! See you in Chapter Six!
