# AGENTS.md — AI-Assisted Building & Context Engineering Guardrails Pack

Drop these rules into your project's `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` so your coding agent probes you on every AI-Assisted Building & Context Engineering risk before writing code.

## Mandatory Pre-Flight Checklist

- [ ] **S02-01 (Why Vibe-Coding Breaks Inside Real Companies):** Never scaffold application code from a vague feature prompt; list all unspecified auth, data, and error-handling assumptions and require builder sign-off first.
- [ ] **S02-02 (The One-Page Spec Before Prompt One):** Read SPEC.md before every build task and refuse to invent undocumented roles, tables, or out-of-scope features without updating SPEC.md first.
- [ ] **S02-03 (Context Windows, Compaction & Agent Amnesia):** Start a clean conversation thread per vertical slice, anchor every turn to repo-stored SPEC.md and AGENTS.md, and run automated regression checks after each edit.
- [ ] **S02-04 (Writing AGENTS.md Standing Orders That Stick):** Keep AGENTS.md under two pages of concrete, testable rules covering stack defaults, forbidden shortcuts, mandatory verification commands, and human approval stops.
- [ ] **S02-05 (Thin Vertical Slices vs. Big-Bang Scaffolding):** Build and verify one thin vertical slice end-to-end (UI, API, database, and test) per commit; never scaffold unrequested screens or mock placeholder data.
- [ ] **S02-06 (Plan Mode: Make the AI Interview You First):** Start every feature or bug fix in read-only Plan Mode; list exact target files, assumptions, and test checks, and wait for explicit builder approval before editing.
- [ ] **S02-07 (Data Model First, Pretty Screens Second):** Define and obtain builder sign-off on the normalized database schema, foreign keys, and status enum transitions before generating frontend UI components.
- [ ] **S02-08 (How to Read an AI Code Diff Without Knowing Syntax):** After every code edit, present a concise plain-English diff summary listing touched files, deleted checks, new packages, and test results before requesting acceptance.
- [ ] **S02-09 (Stopping Silent Scope Creep & Hallucinated Libraries):** Never install new packages or refactor unrelated files without explicit builder approval; default to existing dependencies and native standard libraries.
- [ ] **S02-10 (Connecting MCP Tools Without Handing Over Master Keys):** Connect MCP and CLI integrations using read-only or sandbox credentials by default; gate all external writes, deletes, and messages behind explicit human approval.
- [ ] **S02-11 (Writing Acceptance Tests in Plain English):** Write and run automated Given-When-Then acceptance tests covering both allowed actions and 403/400 rejection cases before declaring any slice complete.
- [ ] **S02-12 (Seed Data & Edge Cases That Expose AI Lies):** Never test against 5 pristine sample rows or copied production PII; maintain a synthetic seed script with >= 1,000 messy, international, boundary-case records.
- [ ] **S02-13 (Escaping Infinite AI Bug-Fix Loops):** Never apply more than two blind fix attempts to the same bug; stop editing, write a minimal failing reproduction test or inspect raw error traces, confirm root cause, and only then apply one clean fix.
- [ ] **S02-14 (Making Your AI Red-Team Its Own Code):** Before any staging deploy or PR, run a separate read-only adversarial security audit checking IDOR ownership, server-side cap enforcement, zero client secrets, parameterized SQL, and rate limits.
- [ ] **S02-15 (Git Commits as Safe Jobsite Checkpoints):** Verify git status is clean before starting any risky refactor, commit after every passing vertical slice with a clear message, and never run destructive history rewrites on shared branches.
- [ ] **S02-16 (When to Throw a Prototype Away vs. Harden It):** Explicitly classify every repo as DISCOVERY PROTOTYPE or PRODUCTION APP in README.md; never promote a discovery prototype directly to production without passing the full architecture and security gate.
- [ ] **S02-17 (Parallel Agents Without Merge Chaos):** Never run concurrent edits against overlapping files in one workspace; assign strictly disjoint file ownership zones on separate branches and run the full test suite on every merge.
- [ ] **S02-18 (Controlling Token Burn & Model Tier Selection):** Route complex planning and security reviews to frontier models, route routine boilerplate and formatting to fast models, keep threads short, and enforce per-user token/rate caps in every AI-powered app.
- [ ] **S02-19 (Handing an AI Prototype to Engineering Cleanly):** Before handing off any repository to engineering, generate HANDOFF.md with local setup steps, schema/auth map, verified test results, .env.example, and an explicit Known Shortcuts section.
- [ ] **S02-20 (The 30-Minute Pre-Launch Builder Audit):** Before every production release, execute the Four-Gate Production Readiness Audit and block launch on any red security, durability, or cost-cap finding.
