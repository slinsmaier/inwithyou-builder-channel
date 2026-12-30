# AGENTS.md — Build It Right: Corporate App Blueprints Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Build It Right: Corporate App Blueprints risk before writing code.

> **Open-Source Attribution:** Architectural patterns and canonical reference implementations credited to **Shubham Saboo** and [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps).

## Mandatory Pre-Flight Checklist

- [ ] **S08-01 (Blueprint 01: Multi-Tier Expense & Travel Approval Portal):** Architect financial approval portals data-first: BIGINT cents, normalized tables with ON DELETE RESTRICT, server-enforced spending caps, transactional SELECT FOR UPDATE plus UNIQUE Idempotency-Key, private S3 UUID uploads, and append-only audit logs.
- [ ] **S08-02 (Blueprint 02: Internal HR & Finance Policy RAG Copilot):** Never build corporate RAG on flat wildcard vector indexes; enforce curated document allowlists, ingestion PII scanning, Postgres hybrid search with SQL pre-search ACL and country filters, EU ZDR inference, mandatory citations with abstention, zero-PII query logs, and CI golden evals.
- [ ] **S08-03 (Blueprint 03: External Supplier & Vendor Onboarding Portal):** Treat every external supplier portal as Tier 3 multi-tenant: enforce Postgres FORCE RLS with NOBYPASSRLS and SET LOCAL, separate external invite-only auth from internal SSO, quarantine uploads in private S3 with malware scanning, verify webhook HMAC signatures, enforce maker-checker bank approvals, and gate CI on cross-tenant zero-leak tests.
- [ ] **S08-04 (Blueprint 04: Enterprise Sales Pricing & Deal-Desk Calculator):** Never compute binding sales discounts or totals solely in browser code or stale caches; enforce versioned Postgres price books, server-side approval matrices, live DB locks, async 202 PDF queues, and Outbox CRM syncs.
- [ ] **S08-05 (Blueprint 05: Legal Contract & MSA Redline Triage Reviewer):** Treat legal contract AI strictly as Tier 3 confidential triage: enforce Enterprise ZDR with zero training, verify every extracted clause quote verbatim against source document text in deterministic code, restrict redline suggestions to Legal's approved Playbook, and require human attorney approval before export.
- [ ] **S08-06 (Blueprint 06: Always-On Corporate Release Radar & Briefing Agent):** Build always-on monitoring and briefing agents on the Dual-Surface pattern: keep cron 100% deterministic with zero LLM spend, isolate read-only chat from delivery credentials, gate live sends behind dry_run=false plus server credentials and constant-time X-Trigger-Key, and prove no_false_delivery offline.
