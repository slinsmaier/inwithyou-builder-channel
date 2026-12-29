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
