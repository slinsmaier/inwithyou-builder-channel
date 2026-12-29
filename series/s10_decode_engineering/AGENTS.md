# AGENTS.md — Decode Engineering: Executive Tech Fluency Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Decode Engineering: Executive Tech Fluency risk before writing code.

## Mandatory Pre-Flight Checklist

- [ ] **S10-01 (Why 'Simple Two-Day Changes' Take Engineering Three Weeks):** When scoping changes to live corporate systems, explicitly estimate all six layers (UI, API compatibility, zero-downtime DB migration + backfill, downstream integrations, auth/audit, and rollout/tests) before quoting a delivery date.
