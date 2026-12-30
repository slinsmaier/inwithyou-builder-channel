# AGENTS.md — Decode Engineering: Executive Tech Fluency Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every Decode Engineering: Executive Tech Fluency risk before writing code.

> **Open-Source Attribution:** Architectural patterns and canonical reference implementations credited to **Shubham Saboo** and [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps).

## Mandatory Pre-Flight Checklist

- [ ] **S10-01 (Why 'Simple Two-Day Changes' Take Engineering Three Weeks):** When scoping changes to live corporate systems, explicitly estimate all six layers (UI, API compatibility, zero-downtime DB migration + backfill, downstream integrations, auth/audit, and rollout/tests) before quoting a delivery date.
- [ ] **S10-02 (Buy vs. Build vs. AI Prototype: The Executive Decision Matrix):** Never recommend replacing commercial SaaS with custom AI-built software without comparing 3-year operational ownership cost, compliance burden, bus-factor owner, and whether a disposable AI prototype followed by SaaS purchase is higher ROI.
- [ ] **S10-03 (How to Read an Engineering RFC & PR Without Coding):** When reviewing or generating Engineering RFCs and PRs for non-technical stakeholders, always surface four plain-English sections up top: Scope & Non-Goals, Data Entities & State Changes, Failure/Rollback Behavior, and Plain-English Edge-Case Test Coverage.
- [ ] **S10-04 (SLAs, SLOs, 99.9% Uptime & Error Budgets in Plain English):** Never demand '100% uptime' or multi-region active-active redundancy by default; define explicit SLIs, right-sized SLOs matched to real business hours and revenue impact, and an Error Budget policy.
- [ ] **S10-05 (Handing Off an AI Prototype to Engineering Without Friction):** Never hand off an AI prototype to Engineering as '90% production-ready'; deliver a 5-file Handoff Kit (SPEC.md, walkthrough clip, Throwaway vs. Harden intent, business edge-case matrix, and synthetic-only repo) so Engineering owns production architecture cleanly.
- [ ] **S10-06 (Picking AI Agent Frameworks Without Hype (ADK, OpenAI SDK, LangGraph, PydanticAI or Zero)):** Never pick an AI agent framework from social-media hype: choose the narrowest workload fit (including Zero-Framework stdlib for thin cron/MCP/WebRTC services), keep business logic in plain framework-free modules, and evaluate every stack against offline testability and the 12 production invariants.
