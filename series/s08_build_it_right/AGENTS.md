# AGENTS.md — Build It Right: Corporate App Blueprints Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Build It Right: Corporate App Blueprints risk before writing code.

## Mandatory Pre-Flight Checklist

- [ ] **S08-01 (Blueprint 01: Multi-Tier Expense & Travel Approval Portal):** Architect financial approval portals data-first: BIGINT cents, normalized tables with ON DELETE RESTRICT, server-enforced spending caps, transactional SELECT FOR UPDATE plus UNIQUE Idempotency-Key, private S3 UUID uploads, and append-only audit logs.
- [ ] **S08-02 (Blueprint 02: Internal HR & Finance Policy RAG Copilot):** Never build corporate RAG on flat wildcard vector indexes; enforce curated document allowlists, ingestion PII scanning, Postgres hybrid search with SQL pre-search ACL and country filters, EU ZDR inference, mandatory citations with abstention, zero-PII query logs, and CI golden evals.
- [ ] **S08-03 (Blueprint 03: External Supplier & Vendor Onboarding Portal):** Treat every external supplier portal as Tier 3 multi-tenant: enforce Postgres FORCE RLS with NOBYPASSRLS and SET LOCAL, separate external invite-only auth from internal SSO, quarantine uploads in private S3 with malware scanning, verify webhook HMAC signatures, enforce maker-checker bank approvals, and gate CI on cross-tenant zero-leak tests.
