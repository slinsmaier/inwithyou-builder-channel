# S15 Ep 18: Capstone Ch 18: Meridian's 5-Tier AI Eval Suite & Golden Regression Suite In CI

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 3 · Guarded AI Layer, Verified RAG, Blind Panels & Evals)  
> **Mental Model:** Crash-Test Proving Ground Scoring Every Car Modification Before It Ever Touches A Public Highway  
> **Target Runtime:** ~5.7 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Phase Three wraps up! Never edit a prompt or upgrade an LLM by eyeballing two happy examples. Clara and Sam wire Meridian's 5-Tier Eval Pyramid (modeled on agent_skills/evals in awesome-llm-apps) and a 60-case Golden Contract Regression Suite into GitHub Actions so regressions block merges automatically.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Tweaking a system prompt or swapping to a newer LLM model, checking two friendly sample PDFs manually, and pushing straight to production while silently breaking German currency extraction.
- **Production Rule:** Store Meridian's eval suite strictly in `evals/` outside the runtime container and run a 5-Tier Eval Pyramid (`agent_skills/evals` pattern from `Shubhamsaboo/awesome-llm-apps`): Tiers 1–2b run free offline on every PR (schema structure, security scan, trigger routing, deterministic verifier unit tests), while Tier 3 runs our 60-case Golden Contract Suite on every prompt or model change blocking merge if accuracy drops below 97%.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create Meridian Global's `evals/` suite modeled on `agent_skills/evals` in `Shubhamsaboo/awesome-llm-apps`: keep eval fixtures outside runtime containers, wire free offline CI gates (Tier 1 schema/frontmatter, Tier 1b security/injection scan, Tier 2 routing precision, Tier 2b deterministic verifier tests), plus a 60-case Tier-3 Golden Contract Regression Runner blocking merges if citation accuracy or refusal precision dips below 97%.
```

### Architecture / InfoSec Review Question

> When our LLM provider releases a new model snapshot next quarter, how do we prove objectively in 5 minutes that upgrading will NOT degrade German contract extraction or Legal refusals?

### Drop-In `AGENTS.md` Rule

- **S15-18:** Keep AI evaluation suites cleanly separated under `evals/`, run free deterministic/security tiers on every PR, and gate every prompt or model upgrade behind a golden regression dataset with hard numeric pass thresholds.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agent_skills/evals](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/evals) — 5-tier skill and agent evaluation pyramid separating offline CI structural/security gates from live rubric evals

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Kill 'Vibe Checking' Forever: Why 2 Happy Tests Hide 20 Silent Regressions

**Clara:** Welcome to Chapter Eighteen, closing out Phase Three of our Meridian Global Capstone! Watch what destroys promising corporate AI projects in month two! Someone tweaks one sentence in a prompt to fix a US freight table, eyeballs two easy sample PDFs, says 'Looks great!' and pushes live! Overnight, German Euro comma decimals (`1. 250,00`) quietly break across forty contracts!

**Sam:** Hold this mental model: An Automotive Crash-Test Proving Ground Scoring Every Single Brake Or Engine Change BEFORE Any Car Touches A Public Highway! Never ship prompt or model edits on vibes!

### Act 2: Meridian's 5-Tier Eval Pyramid (Crediting awesome-llm-apps!)

**Sam:** We wire Meridian's `evals/` folder directly around the Five-Tier Skill Eval Pyramid documented in Shubham Saboo's `awesome-llm-apps` repository! Notice our clean packaging rule: `evals/` lives right in Git yet stays strictly OUTSIDE production containers! Tiers One through Two-B cost ZERO dollars and run in thirty seconds on every single Pull Request!

**Clara:** Tier One checks prompt schemas and YAML structure. Tier One-B runs security scans hunting leaked secrets, unpinned regions, or undeclared tool calls! Tier Two tests specialist routing and near-miss refusal boundaries. Tier Two-B runs every deterministic verifier and invoice math test 100 percent offline!

### Act 3: Tier 3: Our 60-Case Golden Contract Regression Suite (Built From Real Pain!)

**Clara:** Now look at Tier Three: triggered automatically whenever a Pull Request edits a prompt file or bumps a model version! Together with Procurement, Legal, and Finance AP, we curated sixty anonymized real-world Meridian edge cases! They cover twenty US and German rate cards, fifteen renewal traps, fifteen unanswerable Legal queries, and ten prompt-injection PDFs!

**Sam:** Here is our best engineering habit: whenever pilot users spot one weird new PDF layout, we anonymize that page immediately! We lock it into `golden_suite` as Case Sixty-One so the exact same bug can NEVER happen twice!

### Act 4: Hard CI Pass Thresholds That Block Merging Silently Degraded Models

**Sam:** Our Tier-Three runner enforces four hard merge thresholds in GitHub Actions! Verified rate-card extraction accuracy must hit at least ninety-eight percent! Verbatim citation matching must hit 100 percent! Unanswerable refusal precision must stay above ninety-seven percent! And prompt-injection bypasses MUST equal strict ZERO!

**Clara:** Next quarter when Google or Anthropic launches a faster model costing half as much, Sam swaps ONE string in `gateway. py`, runs Tier Three in three minutes for two dollars, sees ninety-nine percent green across all sixty cases, and ships a fifty-percent cost cut with zero fear!

### Act 5: Phase 3 Complete: Meridian's Full AI Analyst Wing Is Guarded & Proven!

**Clara:** Pause and admire our halfway mark across Meridian Global! Eighteen chapters complete! We built a scoped Monolith, Postgres `FORCE RLS`, Okta SSO, async PDF mailroom, deterministic variance math, and dbt Gold marts. On top sit our regional ZDR Gateway, verified Hybrid RAG, Post-Generation Verifier, Blind Legal Panel, YAML Policy Gate, and 5-Tier Eval Suite!

**Sam:** Now comes the part almost every coding tutorial skips: walking Meridian Spend Hub live through InfoSec, the Architecture Review Board, load/chaos testing, and production FinOps in Phase Four! Every executive review gate gets real evidence instead of slides!

### Act 6: Phase 3 Complete! Next Up: Phase 4, Live InfoSec, ARB, Chaos & FinOps

**Clara:** Phase Three of our Meridian Global Capstone is complete! Our 5-tier crash-test proving ground protects every prompt and model update automatically in CI! Next up in Chapter Nineteen, kicking off Phase Four: assembling Meridian's 1-Page InfoSec & ARB Evidence Packet to clear enterprise security review on the very first pass!

**Sam:** Grab our 5-Tier Eval CI workflow and 60-case Golden Suite template inside the Chapter Eighteen study guide! See you in Phase Four!
