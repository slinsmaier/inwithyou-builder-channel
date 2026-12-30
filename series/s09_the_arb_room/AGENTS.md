# AGENTS.md — The ARB Room: Mock InfoSec & Architecture Reviews Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every The ARB Room: Mock InfoSec & Architecture Reviews risk before writing code.

> **Open-Source Attribution:** Architectural patterns and canonical reference implementations credited to **Shubham Saboo** and [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps).

## Mandatory Pre-Flight Checklist

- [ ] **S09-01 (Pitching an AI-Built Expense Portal to InfoSec):** Before scheduling any corporate ARB or InfoSec review, verify and document evidence for all six review pillars: SSO revocation, server-side RBAC + IDOR 403 tests, atomic idempotent writes, encrypted object storage, and immutable audit logs.
- [ ] **S09-02 (Defending an HR Policy RAG Bot at Privacy Review):** Never index wildcard corporate folders into flat vector tables; enforce pre-search document ACL filters, ingestion PII scanning, Enterprise ZDR with regional pinning, zero raw PII/health prompt logging, and mandatory citations with abstention.
- [ ] **S09-03 (When Two Suppliers Almost Saw Each Other's Bids):** Never rely on manual route-level WHERE filters for multi-tenant isolation; enforce Postgres ENABLE + FORCE ROW LEVEL SECURITY via a NOBYPASSRLS role with transaction-scoped SET LOCAL, tenant-prefixed Redis/S3 keys, and automated cross-tenant zero-leak CI tests.
- [ ] **S09-04 (Surviving Quarter-End Traffic & Cache Staleness at ARB):** Before launching high-burst corporate tools, verify write-path Redis invalidation plus live DB price locks, zero N+1 query loops, composite indexes tested via EXPLAIN ANALYZE at 100x scale, PgBouncer pooling, async 202 Accepted queues for >500ms exports, and 100% stateless servers with /health.
- [ ] **S09-05 (Asking Legal & Finance to Approve Autonomous AI Refunds):** Never hand an LLM direct unrestricted money-moving write tools; isolate untrusted text, enforce eligibility rules, per-transaction caps, idempotency keys, aggregate spend circuit breakers, and an instant kill switch strictly in deterministic backend code backed by adversarial CI evals.
- [ ] **S09-06 (Surviving a FinOps Audit Before Launching an AI App):** Never launch an AI or cloud app without explicit model-tier routing, prompt caching on repeated prefixes, hard per-user and monthly spend circuit breakers with 50/80/100% alerts, bounded input/retry limits, and right-sized non-prod auto-sleep.
- [ ] **S09-07 (Defending a Live Voice + Multi-MCP Agent at Architecture Review):** Never take a live Voice + MCP agent to ARB with browser API keys, an all-MCP mega-agent, un-deduped voice mutations, or prompt-only safety: require server-minted ephemeral tokens, least-privilege MCP routing, 6s tool dedup, YAML policy wrappers, deterministic claim verification, and offline refusal tests.
