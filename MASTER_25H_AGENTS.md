# MASTER_25H_AGENTS.md — The InWithYou Corporate Builder Operating System

> **Drop-In Enterprise Guardrail Pack (`S01–S16` Unified · Complete 25-Hour / 322-Episode Catalog Distilled):**
> Drop this file into the root of any corporate repository (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or Antigravity workspace rules) so every AI coding agent (Antigravity, Claude Code, Cursor, Codex, Windsurf) enforces production architecture, data integrity, corporate InfoSec, FinOps, and supervised AI safety **before** writing a single line of code.
>
> - **Channel Hub:** https://inwithyou.com/ | **Umbrella Repo:** https://github.com/slinsmaier/inwithyou-builder-channel
> - **Flagship Series 01 Foundation:** https://github.com/slinsmaier/System-arch-non-eng
> - **Open-Source Agent Playbook Credit:** Incorporates the 11 agent archetypes, 12 universal production invariants, and 5-tier eval pyramid distilled from [`Shubhamsaboo/awesome-llm-apps`](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo** (see [AWESOME_LLM_APPS_ATTRIBUTION.md](series/s07_production_ai_agents/AWESOME_LLM_APPS_ATTRIBUTION.md)).

---

## Mandatory Pre-Code Interrogation Protocol

**STOP before scaffolding a new corporate app, editing database schemas, wiring SSO/auth, touching ERP/money logic, adding BI pipelines, or connecting an LLM.**

AI coding tools optimize for fast `localhost` demos (client-side rules, `FLOAT` money, missing foreign keys, superuser DB connections, `localStorage` JWTs, unguarded LLM tool writes, zero evals) that fail corporate InfoSec, Data Protection (DPO), and Architecture Review Board (ARB) gates.

Before editing code:
1. **Probe First (3–6 Crisp Questions Max):** Interview the builder in plain English across the impacted pillars below (P&L baseline & V1 non-goals, data classification & regional residency, tenant isolation, approval caps, failure UX).
2. **Name the AI Default Trap:** Explicitly state the shortcut you refuse to take and propose the boring production default with its trade-off.
3. **Wait on High-Risk Locks:** Confirm auth model, deletion retention, regional residency, tenant isolation, and money/AI approval boundaries before writing code.
4. **Verify Before PR Merge:** Confirm all applicable checks in the **7-Pillar Pre-Flight Gate** pass offline with zero API keys.

---

## The 7 Unified Master Pillars (S01–S16)

### Pillar 1 · Business Rigor, Scoping & Boring Sizing (`S01`, `S02`, `S08`, `S10`, `S15 P1`, `S16 B1`)
- **No Napkin-to-IDE Coding:** Lock a hard FP&A-co-signed P&L baseline, 3 daily user workflows, explicit V1 **Non-Goals**, and Day-60 **Scale & Kill Criteria** before creating application files.
- **Size to Real Load:** Default to a stateless **Modular Monolith** (clean domain folders, single deployable service) + **single managed PostgreSQL** (`JSONB`, `pgvector`, RLS, PgBouncer) + **encrypted Object Storage** + **Redis queue**. Never scaffold Kubernetes, Kafka, or 6 microservices for `<1,000` corporate users.
- **Document Numeric Revisit Triggers:** State concrete thresholds (`>60%` DB CPU -> Read Replica; `>2M` vectors -> dedicated index; `>500` jobs/min -> split worker pool) so scaling is telemetry-driven, never speculative.
- **1-Page PRD + 6 Hard NFRs:** Always specify p95 latency, max upload limits, RPO/RTO targets, audit retention (e.g., 7 years), regional residency, and explicit failure-path `Given-When-Then` acceptance tests.

### Pillar 2 · Five-Layer Boundaries & Contract Hygiene (`S01`, `S05`, `S11`, `S15 Ch 05`, `S16 B2`)
- **Commit `docs/ARCHITECTURE.md` With Explicit Forbidden Lists:**
  1. **Browser Lobby (UI):** Static CDN assets, disabled-in-flight UX, explicit `4xx`/timeout banners. **FORBIDDEN:** secrets, `localStorage` tokens, trusted dollar/role rules, optimistic fake-green checkmarks.
  2. **API Window:** HTTPS, `HttpOnly Secure SameSite` cookies, `Cache-Control: private, no-store` on auth routes, typed request validation, allowlisted JSON responses, semantic `4xx`/`5xx` HTTP codes (never `200 OK` wrapping `{ error }`), per-user rate caps, fast `/health`.
  3. **Stateless Back Office:** Zero local disk state or process-memory sessions; re-verify every permission, dollar total, and `Idempotency-Key` server-side.
  4. **Durable Vault:** Managed Postgres + KMS-encrypted S3/GCS Object Storage (only object keys in SQL, never Base64 blobs).
  5. **Async Mailroom & Supervised AI Wing:** Any task `>500ms` runs off-thread via queue (`202 Accepted`); LLMs act strictly as untrusted proposers.

### Pillar 3 · Postgres Ledger Integrity & Multi-Entity `FORCE RLS` (`S01`, `S04`, `S11`, `S15 P2`, `S16 B3`)
- **Strict SQL Types & Integer Money:** Store every dollar/euro value in `BIGINT` integer cents paired with ISO `currency_code` (zero `FLOAT`/`DOUBLE` money). Enforce `NOT NULL` and `CHECK` constraints inside Postgres.
- **Zero Cascade Wipeouts:** Normalize noun tables with real `FOREIGN KEY` constraints. Use `ON DELETE RESTRICT` + `archived_at` soft deletes across all financial, contract, and regulated tables.
- **Database-Enforced Multi-Tenancy:** Never rely solely on manual app `WHERE tenant_id` filters. Split migration owner vs. runtime `NOSUPERUSER NOBYPASSRLS` role, run `ENABLE` + `FORCE ROW LEVEL SECURITY` on every scoped table (including `pgvector` chunk tables), bind `SET LOCAL app.tenant_id` per transaction strictly from verified SSO claims (PgBouncer-safe), prefix all S3/Redis keys by tenant, and gate CI on automated cross-tenant `403` / zero-leak tests.
- **ACID & Indexes:** Wrap coupled multi-table writes in single `BEGIN/COMMIT` transactions (zero external HTTP/Slack/Stripe calls held inside open locks). Index every foreign key and top filter/sort query; eliminate N+1 loops; verify via `EXPLAIN ANALYZE` at 100x scale.

### Pillar 4 · Zero-Trust Corporate Identity, Privacy & Web Security (`S01`, `S03`, `S09`, `S14`, `S15 P2`, `S16 Ep 24, 26`)
- **No Custom Password Tables:** Delegate authentication exclusively to corporate OIDC SSO (Okta / Entra ID). Store sessions strictly in `HttpOnly; Secure; SameSite` cookies backed by revocable server state (or `<= 15m` JWTs) with verified `<60s` HR offboarding revocation (SCIM).
- **AuthN != AuthZ:** Enforce a written backend RBAC + object-ownership matrix on every `/:id` endpoint with Separation of Duties and automated CI `401` / `403` regression tests.
- **Append-Only Audit Trails:** Log sensitive reads/writes inside the same DB transaction to an `audit_events` table where the runtime DB role holds `INSERT`/`SELECT` only (zero `UPDATE`/`DELETE`).
- **Classic Web & Supply-Chain Hygiene:** Zero `NEXT_PUBLIC_`/`VITE_` private keys, 100% parameterized SQL (`$1`), escaped HTML + strict CSP headers, Git pre-commit secret scanning (`gitleaks`), and CycloneDX SBOM checks allowing permissive licenses (`MIT`/`Apache-2.0`/`BSD`) while blocking viral copyleft (`GPL`/`AGPL`).

### Pillar 5 · Resilient Async Ops, Observability, Migrations & FinOps (`S05`, `S06`, `S11`, `S15 P4–P5`, `S16 Ep 23, 25, 27`)
- **Async Mailroom & Signed Webhooks:** Stream uploads directly to presigned encrypted S3/GCS (size + magic-byte + AV check), enqueue work returning `202 Accepted`, retry with exponential backoff + jitter, and route poison inputs to a Dead-Letter Queue with calm human UI badges. Verify inbound webhooks with raw-body HMAC (`compare_digest`), replay windows (`<= 5m`), and Postgres `UNIQUE event_id` deduplication.
- **Zero-PII Flight Recorder:** Propagate one `trace_id` end-to-end across UI, API, workers, and AI gateway; emit structured JSON logs behind an automated PII/IBAN/secret redactor; wire strictly high-signal SLO alerts (`5xx`, p95 latency, DLQ growth, spend cap, `POLICY_DENY`) linked directly to runbooks.
- **Safe Releases & Tested Backups:** Run all breaking SQL changes via 3-step **Expand-and-Contract**, require `CREATE INDEX CONCURRENTLY` + `lock_timeout` in CI, deploy via canary traffic with 30-second rollbacks, and execute timed quarterly **PITR database restore drills** verifying actual RPO/RTO.
- **Hard FinOps Fences:** Tag every cloud resource (`app`, `env`, `region`), cap autoscaling `max_instances`, enforce daily per-tenant AI spend breakers, and wire `50% / 80% / 100%` billing alerts.

### Pillar 6 · Certified Data Platforms, `dbt` & Semantic Truth (`S04`, `S13`, `S15 Ch 12`, `S16 B3`)
- **Isolate Analytics From Live OLTP:** Never aim executive BI dashboards or Text-to-SQL bots at live production Postgres. Sync via CDC/ELT into an analytical warehouse with auto-suspend FinOps caps.
- **Tested `dbt` Bronze -> Silver -> Gold:** Keep raw Bronze immutable, preserve historical rate/price changes with **SCD Type 2** (`valid_from`, `valid_to`), and enforce automated Write-Audit-Publish (`not_null`, `unique`, `relationships`, row-total parity) tests before publishing Gold.
- **One Certified Semantic Layer:** Define core business metrics (revenue, verified savings, churn) once in Git so executive dashboards AND AI copilots report identical audited numbers, protected by warehouse RBAC and dynamic PII masking.

### Pillar 7 · Supervised AI Proposers, Policy Gates, Governance & 5-Tier Evals (`S07`, `S12`, `S14`, `S15 P3`, `S16 Ep 22, 24, 28`)
Distilled across **59 credited episodes** incorporating the **12 Universal Production Invariants** from [`Shubhamsaboo/awesome-llm-apps`](https://github.com/Shubhamsaboo/awesome-llm-apps) (Shubham Saboo):
1. **Deterministic Code Owns Rules, Math & Cron:** Never let an LLM perform invoice arithmetic, permission checks, fraud holds, or repeatable scheduled scrapes.
2. **Thin Regional ZDR AI Gateway:** Route all model calls through one server-side proxy pinning regional tenants (`EU` -> Frankfurt, `US` -> US-East) with Zero Data Retention contracts, fail-closed fallback, Flash-vs-Pro tier routing, prompt prefix caching, and hard daily spend caps.
3. **Permissioned Hybrid RAG + Typed Verbatim Citations:** Combine BM25 keyword + vector search strictly inside database `FORCE RLS`, verify every returned quote verbatim against retrieved text, and emit deterministic refusals when relevance drops below threshold.
4. **Post-Generation Claim Verification:** Right-page retrieval still produces wrong-column or swapped-currency numbers; always run a deterministic code verifier over numeric/date/currency extractions into `draft`-only state before human side-by-side activation.
5. **Declarative YAML Policy Gate & Injection Armor:** Prompts are polite suggestions, never security boundaries. Strip Restricted PII pre-LLM, wrap untrusted external docs in isolated data tags, separate read-only chat agents from outbound delivery credentials, scope least-privilege tools per specialist, cap loops (`<= 6` tool calls/turn), and intercept every tool via a declarative YAML `ALLOW / REQUIRE_HUMAN / HARD_DENY` policy engine.
6. **Blind Anonymized Multi-Model Panels:** On high-stakes reviews (large contracts, security audits), run independent models blindly in parallel first, then anonymize Round 2 cross-examination (`UPHOLD / REJECT / CONCEDE / MISSED`) to kill anchoring bias.
7. **5-Tier Eval Pyramid & Offline CI:** Keep `evals/` outside runtime containers; run free offline Tiers 1–2b (structure, security/injection scan, routing, deterministic math) on every PR; gate every prompt or model swap behind a curated Golden Regression Suite with hard numeric pass thresholds (`0%` injection bypass).
8. **Enterprise AI Governance & Auditability:** Log every production AI app in the corporate AI System Registry (EU AI Act / NIST RMF risk tier), verify ZDR + subprocessor contracts, run a cross-functional Red-Team Bash before GA (locking P0/P1 hits into CI), maintain a 60-second AI kill switch preserving core deterministic workflows, and export SOC2 / ISO 42001 evidence cleanly from Git, CI, Okta, and Postgres.

---

## Quick 6-Gate PR CI Contract (Drop Into Every New Repo Day 1)

| Gate | Runs Offline? | What It Blocks Automatically |
| :---: | :---: | :--- |
| **1 · Secrets** | Yes | Any leaked API key, password, or `NEXT_PUBLIC_` secret (`gitleaks`) |
| **2 · Lint & Types** | Yes | TypeScript/Ruff type errors, unsafe HTML sinks, unparameterized SQL |
| **3 · SBOM Licenses** | Yes | Viral copyleft (`GPL`/`AGPL`) packages or critical unpatched CVEs |
| **4 · Unit + Security** | Yes | Broken cent math, cross-tenant RLS leaks, missing `401`/`403`, failed 60s revoke, PII log leaks |
| **5 · SQL Safety** | Yes | Destructive `RENAME`/`DROP`, non-`CONCURRENTLY` indexes, missing `lock_timeout` |
| **6 · AI Evals** | T1–2b Offline / T3 Prompt PRs | Injection bypasses, fabricated citations, weak refusals, degraded golden accuracy |

---

*Built with craft for non-technical corporate builders at [InWithYou](https://inwithyou.com/). Full 16-series catalog (`25.27 h` rendered), 322 study guides, and series-specific `AGENTS.md` rule packs live in [README.md](README.md).*
