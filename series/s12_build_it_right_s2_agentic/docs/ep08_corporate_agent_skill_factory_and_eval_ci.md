# S12 Ep 08: Blueprint 24: Internal Agent Skill Factory, Plugin Hub & 5-Tier Eval CI

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Reusable Agent Skills, Plugins & 5-Tier Evals)  
> **Mental Model:** Aviation Flight Simulator Testing Every Autopilot Software Patch Before Fleet Rollout  
> **Target Runtime:** ~8.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Once 200 employees adopt Antigravity, Claude Code, Codex, and Cursor, every team starts pasting stale 400-line prompt docs into Slack with zero version control, zero security review, and zero testing. Inspired by Shubham Saboo's awesome-llm-apps (`agent_skills/evals`, `advisor-orchestrator-worker`, `self-improving-agent-skills`, and `plugins/open-capture`), Clara and Sam build a portable Corporate Skill Factory with a 5-Tier CI Eval Pyramid.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Sharing unreviewed giant prompt-only markdown files across Slack (causing skill trigger collisions, hidden shell lures, and brittle prose instead of deterministic scripts) while editing instructions blindly with zero evaluation suite.
- **Production Rule:** Ship one portable internal Plugin & Skill Registry (`plugin.json` + `skills/<name>/SKILL.md` + `scripts/` + `references/`), keep evals cleanly outside the install payload under `evals/<name>/`, gate every PR on the free 4-tier offline CI checks (Structural, Security scan, Trigger/Collision routing, Script unit tests) plus Tier-3 live rubric evals on release, use Advisor-Orchestrator-Worker tiering, and default plugins to local human drafts with two-pass privacy redaction.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold our Corporate Agent Skill Factory using `agent_skills/evals`, `advisor-orchestrator-worker`, `self-improving-agent-skills`, and `plugins/open-capture` from Shubhamsaboo/awesome-llm-apps: (1) lean `SKILL.md` + deterministic `scripts/` + cross-IDE `plugin.json`, (2) mirrored `evals/` directory outside runtime payloads running all 5 eval tiers in GitHub Actions (structural, security scan, positive vs. near-miss negative routing, offline script tests, live behavioral rubric), and (3) local-draft-first human approval + two-pass PII redaction.
```

### Architecture / InfoSec Review Question

> Before a team publishes an internal AI coding skill or plugin across Antigravity, Claude Code, and Cursor, what automated security scan catches undeclared network calls or credential reads, and what routing test prevents it from hijacking unrelated prompts?

### Drop-In `AGENTS.md` Rule

- **S12-08:** Treat corporate agent skills and plugins like production software: bundle deterministic `scripts/` inside lean cross-IDE `SKILL.md` packages, keep evals out of install payloads, gate merges on a 5-Tier Eval Pyramid (including security scans and negative-trigger tests), and default to local human drafts.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agent_skills/evals](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/evals) — 5-Tier Skill Eval Pyramid (Structural, Security, Trigger Routing, Deterministic Scripts, Live Behavioral) mirrored outside the runtime install payload
- [advisor-orchestrator-worker](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/advisor-orchestrator-worker) — Tiered multi-model routing: fast parallel workers on the hot path escalating hard plan reviews to a stronger advisor model
- [self-improving-agent-skills](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/self-improving-agent-skills) — 3-agent ADK optimization loop (Executor/Scorer -> Failure Diagnoser -> Patch Editor) gated on eval scores and changelogs
- [plugins/open-capture](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/plugins/open-capture) — Cross-IDE plugin packaging (plugin.json + mcp_config.json + skills/ + local CLI), 100% local human drafts, and two-pass privacy redaction

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Taming 80 Ad-Hoc Company Prompts Across 4 AI IDEs

**Clara:** Welcome to Episode Eight of Build It Right Season Two! Today we build Blueprint Twenty-Four: an Internal Corporate Agent Skill Factory, Cross-IDE Plugin Hub, and 5-Tier Eval CI Pipeline! This blueprint brings together four powerhouse patterns from Shubham Saboo's open-source `awesome-llm-apps`. `agent_skills/evals`, `advisor-orchestrator-worker`, `self-improving-agent-skills`, and `plugins/open-capture`.

**Sam:** Six months after rolling out Antigravity, Claude Code, Codex, and Cursor across two hundred builders, chaos strikes! Eighty different prompt snippets float around Slack and Notion! Half are outdated, two accidentally tell agents to read `. env` secrets, and when Finance publishes a new 'SQL Audit' skill, it hijacks every unrelated marketing prompt! Platform Engineering wants ONE governed Skill Factory that works across every IDE cleanly!

**Clara:** Picture our mental model: An Aviation Flight Simulator Testing Every Autopilot Software Patch Before It Ever Reaches the Fleet! Nobody ships a new autopilot rule by emailing PDF instructions to pilots! Every single skill enters a five-tier automated simulator BEFORE a single company laptop installs it!

### Act 2: Packaging Standard: Lean `SKILL.md` + Deterministic `scripts/` + Cross-IDE `plugin.json`

**Clara:** Adopt two golden packaging rules from `agentskills. io` and `plugins/open-capture`! Rule One: reject giant text-only prompt dumps! Keep `SKILL. md` razor-lean with crisp workflow steps, and put heavy deterministic checks (manifest parsing, git diff inspection, schema validation, claim math) into real executable Python scripts under `scripts/`! Rule Two: wrap the whole toolkit with `plugin. json` and `mcp_config. json` so Antigravity, Claude Code, Codex, and Cursor consume the EXACT same verified capability from one repo! And keep `evals/` mirrored OUTSIDE the runtime install folder so eval test fixtures never bloat user context windows!

**Sam:** Borrow two killer trust defaults straight from `plugins/open-capture` too! First: every plugin outputs a 100 percent LOCAL draft for human inspection before posting anything to GitHub, Jira, or Slack! Second: any screenshot or terminal capture tool runs automatic Two-Pass Privacy Redaction stripping tokens, emails, and internal hostnames before anything leaves the laptop!

### Act 3: The 5-Tier Skill Eval Pyramid Running on Every CI Pull Request

**Clara:** Now inspect the crown jewel from `agent_skills/evals`: the Five-Tier Skill Eval Pyramid! Tiers One through Two-B cost ZERO LLM tokens and run on EVERY single commit! Tier One (Structural) checks YAML frontmatter, verifies folder name matches skill name, bans placeholders, and rejects pure prose dumps! Tier One-B (Security) scans every script and markdown line for install lures, undeclared network calls, credential reads, or obfuscated base64 payloads!

**Sam:** Tier Two (Trigger Routing) tests positive prompts against sneaky near-miss negative prompts so your `sql-audit` skill ranks number one for SQL reviews while NEVER hijacking marketing copywriting! Tier Two-B runs offline `pytest` unit tests on every bundled script in `scripts/`! And Tier Three runs end-to-end live LLM rubric grading on release tags before publishing to the company registry!

### Act 4: Model Tiering Inside Skills: Advisor-Orchestrator-Worker

**Sam:** Look how `advisor-orchestrator-worker` solves the classic speed-versus-intelligence trade-off inside enterprise coding workflows! Running a slow expensive frontier model on every file read and grep wastes five minutes and ten times the budget! Yet running ONLY a tiny fast model misses subtle database locking or RLS flaws!

**Clara:** In the Advisor-Orchestrator-Worker pattern, the Orchestrator owns the main hot path, fans out fast repetitive reads and searches across cheap parallel Flash workers. Escalates ONLY high-stakes architecture plans, security diffs, and hard debugging blockers up to a Frontier Advisor model! Result: three X faster execution and sixty percent lower AI IDE spend!

### Act 5: Controlled Self-Improving Skills (Offline Optimization Loop + Human Merge)

**Clara:** Once your Five-Tier Eval Suite exists, you unlock the secret weapon from `self-improving-agent-skills`: a controlled three-agent offline optimization loop! An Executor/Scorer runs your skill against real failure scenarios. A Failure Diagnoser pinpoints the exact ambiguous line causing misses; and a Patch Editor proposes a tight diff plus changelog!

**Sam:** Crucial corporate lock: that optimization loop runs strictly inside a sandboxed offline branch and opens a standard Git Pull Request! A human Platform Engineer reviews the diff, confirms all five eval tiers rose with zero regressions, and merges cleanly!

### Act 6: Governance, Version Pinning & Instant Skill Kill Switch

**Sam:** Treat internal skills like versioned packages (`v1. 4. 2` SemVer), never floating mutable Notion links! If a new `v1. 5. 0` skill triggers a subtle regression on Monday morning, Platform Ops reverts the company registry pointer back to `v1. 4. 2` in thirty seconds!

**Clara:** Best part: Finance, Legal, and Ops domain owners write the plain-English positive and negative test cases inside `evals/` while engineers maintain the scripts and CI runners!

### Act 7: Slack Prompt Chaos vs. Governed Cross-IDE Skill Factory

**Sam:** Every time a senior architect solves one hard corporate pattern, they package it ONCE into a tested Skill with bundled deterministic scripts. All two hundred builders across four IDEs inherit that craft automatically!

**Clara:** Stop treating agent instructions like casual Slack notes. Package them, scan them, eval-test them, and ship them with the exact same rigor as production software.

### Act 8: Blueprint 24 Approved: Lean Skills, Bundled Scripts, 5-Tier CI

**Sam:** Package lean cross-IDE skills with deterministic `scripts/`, mirror evals outside runtime payloads. Gate every merge on the 5-Tier Eval Pyramid inspired by Shubham Saboo's `awesome-llm-apps`, and default to local redacted human drafts!

**Clara:** Eight vertical Agentic AI blueprints in Season Two complete! Grab our Blueprint Twenty-Four 5-Tier CI Starter and `awesome-llm-apps` credit links in the guide. Next in Episode Nine, we build an Agent-to-API Pay-Per-Call Research Desk powered by `x402` bounded spend caps!
