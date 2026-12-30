# S07 Ep 11: Agent Skills, Plugins & The 5-Tier Eval Pyramid

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 2 · Governance, Voice, GenUI & Fleets)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A team pastes a 12-page Markdown prompt into every developer's coding agent with zero CI checks; one wording tweak silently breaks skill triggering and sneaks an unapproved shell download across fifty laptops.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders distribute massive text-only prompt files across coding agents with zero structural lint, zero security scanning, zero trigger-collision tests, and silent auto-posting to GitHub or Slack.
- **Production Rule:** Package workflows as lean agentskills.io folders (SKILL.md + references/ + executable scripts/), keep evals outside the install payload, gate every CI commit on the 5-Tier Eval Pyramid, ship cross-IDE plugins with 100% local human drafts plus two-pass privacy redaction, and use Advisor-Orchestrator-Worker model tiering.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Package our team workflow as a portable agentskills.io skill with deterministic scripts/ instead of prose dumps, keep evals mirrored under evals/, and add free CI checks for Tiers 1 through 2b: structural frontmatter lint, security scan for credential reads or undeclared URLs, trigger disambiguation against near-miss negatives, and offline script unit tests.
```

### Architecture / InfoSec Review Question

> How do you verify that an internal coding-agent skill contains zero undeclared network calls or credential reads, triggers accurately without colliding with other skills, and keeps drafts local before external posting?

### Drop-In `AGENTS.md` Rule

- **S07-11:** Ship coding-agent workflows as lean skills (SKILL.md + deterministic scripts/) or cross-IDE plugins with 100% local drafts and privacy redaction, mirror evals outside install payloads, and run Tiers 1 through 2b of the 5-Tier Eval Pyramid free on every commit.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agent_skills/evals (5-Tier Eval Pyramid)](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/evals) — Structural, security, trigger disambiguation, deterministic script unit tests, and live LLM rubric tiers
- [advisor-orchestrator-worker](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/advisor-orchestrator-worker) — Fast parallel worker fan-out paired with stronger advisor escalation on hard plan blockers
- [self-improving-agent-skills](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/self-improving-agent-skills) — 3-agent ADK autoresearch loop (Scorer -> Diagnoser -> Patch Editor) emitting versioned changelogs
- [plugins/open-capture](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/plugins/open-capture) — cross-IDE plugin.json packaging with 100% local drafts and two-pass privacy redaction

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 12-Page Prompt Dump That Silently Broke Fifty Laptops

**Sam:** Every smart team wants their coding agents like Antigravity, Claude Code, and Cursor to follow company playbooks automatically! So someone pastes a twelve-page prose prompt into fifty laptops with zero tests. Two weeks later, one tiny wording edit breaks skill triggering completely, and nobody catches an unapproved shell download hidden on page nine!

**Clara:** Shubham Saboo's Agent Skills and Plugins sections inside Awesome LLM Apps lay out the exact standard! Stop distributing bloated prompt dumps. Package reusable workflows cleanly under the agentskills. io structure: a lean SKILL. md, focused references, and deterministic executable scripts doing the heavy lifting!

**Sam:** And keep test suites OUT of the runtime install payload! Mirror every skill's tests in a separate evals directory so laptops stay light while CI runs ruthless checks on every pull request.

### Act 2: The 5-Tier Skill Eval Pyramid (Four Tiers Are Free In CI)

**Clara:** Look at the Five-Tier Eval Pyramid in Awesome LLM Apps: the first FOUR tiers cost zero LLM tokens and run on every single commit! Tier One checks structure: valid frontmatter, matching folder names, and rejects pure text prompt dumps. Tier One-B runs a security scan flagging install lures, undeclared network calls, credential reads, or obfuscated payloads!

**Sam:** Tier Two tests trigger routing so positive prompts beat near-miss negatives and two skills never fight over the same description! Tier Two-B runs offline unit tests on every bundled script. Only THEN does Tier Three run live LLM behavioral rubrics!

**Clara:** Tier Two trigger tests save teams from silent skill misfires! If you ship both a Finance SQL skill. A Sales Dashboard skill, near-miss negative prompts verify every query triggers the right skill number one with zero overlap.

### Act 3: Tiered Execution, Self-Improving Loops & Privacy-First Plugins

**Clara:** Two more standout skill patterns from Shubham Saboo's repo! First, Advisor-Orchestrator-Worker: keep a fast orchestrator on the hot path fanning subtasks to cheap parallel workers, and escalate hard plan reviews to a stronger advisor model. Second, his Self-Improving Agent Skills loop uses three ADK agents, Scorer, Failure Diagnoser, and Patch Editor, to tighten weak instructions with a clear changelog!

**Sam:** And when bundling tools across Antigravity, Claude Code, Codex, and Cursor at once, look at the Open-Capture plugin! One shared plugin. json and MCP config serves every coding IDE, produces a 100 percent LOCAL draft before posting anything to a Pull Request. Runs automatic two-pass privacy redaction on every screenshot!

**Clara:** Look closely at Open-Capture's two-pass redaction! Before any bug screenshot or demo recording leaves your laptop, pass one scrubs text secrets and emails, and pass two blurs sensitive visual regions automatically. Zero accidental customer data inside GitHub Pull Requests!

### Act 4: AI Default Trap vs. Eval-Gated Skills & Local-First Plugins

**Clara:** Corporate InfoSec teams are starting to audit internal AI skills just like software packages! Running automated Tier One-B security scans plus local-first draft review gets your team approved while peers stay stuck in security hold.

**Sam:** Any time a skill needs git archaeology, CSV parsing, or compliance math, move that logic into a tested script under scripts/ and let SKILL. md stay crisp and readable! Run Tiers One through Two-B on every pull request in under ten seconds so broken triggers or sneaky shell commands never reach a single teammate's laptop.

### Act 5: Move Heavy Work To Scripts And Gate Every Skill In CI

**Sam:** Build lean portable skills backed by tested scripts, run free CI security and trigger evals on every commit, and keep plugin drafts local and redacted.

**Clara:** Next in Episode Twelve: picking the right agent framework without social-media hype, per-call x402 agent economics, and the Twelve Universal Production Invariants!
