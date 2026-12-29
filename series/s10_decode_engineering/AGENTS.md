# AGENTS.md — Decode Engineering: Executive Tech Fluency Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Decode Engineering: Executive Tech Fluency risk before writing code.

## Mandatory Pre-Flight Checklist

- [ ] **S10-01 (Why 'Simple Two-Day Changes' Take Engineering Three Weeks):** When scoping changes to live corporate systems, explicitly estimate all six layers (UI, API compatibility, zero-downtime DB migration + backfill, downstream integrations, auth/audit, and rollout/tests) before quoting a delivery date.
- [ ] **S10-02 (Buy vs. Build vs. AI Prototype: The Executive Decision Matrix):** Never recommend replacing commercial SaaS with custom AI-built software without comparing 3-year operational ownership cost, compliance burden, bus-factor owner, and whether a disposable AI prototype followed by SaaS purchase is higher ROI.
- [ ] **S10-03 (How to Read an Engineering RFC & PR Without Coding):** When reviewing or generating Engineering RFCs and PRs for non-technical stakeholders, always surface four plain-English sections up top: Scope & Non-Goals, Data Entities & State Changes, Failure/Rollback Behavior, and Plain-English Edge-Case Test Coverage.
