# AGENTS.md — Build It Right: Corporate App Blueprints Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Build It Right: Corporate App Blueprints risk before writing code.

## Mandatory Pre-Flight Checklist

- [ ] **S08-01 (Blueprint 01: Multi-Tier Expense & Travel Approval Portal):** Architect financial approval portals data-first: BIGINT cents, normalized tables with ON DELETE RESTRICT, server-enforced spending caps, transactional SELECT FOR UPDATE plus UNIQUE Idempotency-Key, private S3 UUID uploads, and append-only audit logs.
