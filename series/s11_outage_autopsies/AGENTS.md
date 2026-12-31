# AGENTS.md — Outage Autopsies: Corporate Software & AI Meltdowns Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Outage Autopsies: Corporate Software & AI Meltdowns risk before writing code.

> **Open-Source Attribution:** Architectural patterns and canonical reference implementations credited to **Shubham Saboo** and [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps).

## Mandatory Pre-Flight Checklist

- [ ] **S11-01 (The 5-Minute Database Migration Lock That Froze Global Payroll):** Never run unguarded DDL on busy production tables. Enforce `SET lock_timeout = '2s'`, use `CREATE INDEX CONCURRENTLY`, add new columns nullable first, and run data backfills in small throttled batches outside long locks.
- [ ] **S11-02 (The Retried Webhook That Double-Charged 1,400 Enterprise Accounts):** Never execute slow external work synchronously inside a webhook handler. Verify the raw signature, deduplicate `provider_event_id` via a Postgres `UNIQUE` constraint, enqueue a background job, and return `202 Accepted` in under 200ms.
- [ ] **S11-03 (The Single CDN Cache Header That Exposed Executive Salaries to Every Employee):** Never edge-cache authenticated user data. Serve only immutable hashed static assets on the CDN, enforce `Cache-Control: private, no-store` globally on every logged-in route, and assert that header in automated CI tests.
- [ ] **S11-04 (The AI Support Bot That Invented a 90-Day Refund Policy ($180K Legal Bill)):** Never ship a customer-facing policy bot without typed citation validation, effective-dated source indexing, deterministic fail-closed refusals below relevance thresholds, and post-generation verification of all numbers and commitments.
- [ ] **S11-05 (The Runaway Multi-Agent Loop That Burned $48,000 Over a Holiday Weekend):** Never run an agent loop without hard deterministic bounds: enforce `max_steps`, `max_tool_calls`, duplicate-error circuit breakers, truncated tool outputs, declarative YAML per-session budgets, and provider-level hard monthly spend caps.
- [ ] **S11-06 (The ON DELETE CASCADE Click That Vaporized 5 Years of SOX Audit History):** Never put `ON DELETE CASCADE` on financial, approval, customer, or audit tables. Enforce `ON DELETE RESTRICT`, deactivate users via `archived_at` soft deletes, revoke `DELETE` on `audit_logs`, and drill Point-in-Time Recovery restores quarterly.
