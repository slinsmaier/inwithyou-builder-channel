# S07 Ep 18: Prompt Versioning & Avoiding Silent Regressions

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 3 · Cost, Observability, Privacy & Launch Gates)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An ops lead edits a live prompt inside a web UI on Thursday without Git history, while a floating 'latest' model alias updates overnight; Friday morning JSON parsing crashes across 800 records with no way to roll back.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders edit live prompts inside unversioned CMS text boxes or point production API calls at floating model aliases like 'latest', breaking JSON parsers and refusal thresholds silently overnight.
- **Production Rule:** Treat every prompt template, tool schema, and model ID strictly as Git-versioned source code: pin exact dated model snapshot IDs in config, log prompt_version and model_id on every trace, gate every edit through PR review plus Golden Evals, and roll out changes via 10% canary flags.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Refactor all prompts and model references out of ad-hoc strings into Git-versioned prompt files with semantic version IDs, pin exact dated model snapshot versions in config (zero floating 'latest' aliases in production), stamp prompt_version and model_id on every log event, and add a feature-flag canary switch for safe 10-second rollback.
```

### Architecture / InfoSec Review Question

> If an AI workflow breaks Friday morning, can you identify the exact prompt version and model snapshot that produced yesterday's good outputs and roll back cleanly in under a minute?

### Drop-In `AGENTS.md` Rule

- **S07-18:** Treat prompts and tool schemas strictly as Git-versioned production code: pin exact dated model snapshots, prohibit live unreviewed prompt edits, stamp prompt_version and model_id on every trace, and ship edits behind Golden Evals plus canary flags.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [self-improving-agent-skills](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/self-improving-agent-skills) — Iterating on instructions only with explicit versioned changelogs and scored eval diffs
- [agent_skills/evals](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/evals) — Gating every instruction edit in CI before merging to main

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Unversioned Thursday Edit That Broke Friday Morning

**Sam:** Early AI teams love putting system prompts inside an admin text box so anyone can tweak wording live! One Thursday afternoon, an ops lead rewrote two lines in that text box to make summaries friendlier. Overnight, the model provider ALSO updated its floating 'latest' model alias. Friday morning, JSON parsing crashed across eight hundred invoices, and nobody had a copy of Wednesday's working prompt!

**Clara:** On our analyst floor, nobody rewrites the compliance playbook in pencil without keeping last month's stamped edition! Prompts, tool schemas, YAML policies, and model IDs ARE production code. Any team treating prompts like casual blog posts WILL ship silent regressions!

**Sam:** Walk me through the exact four versioning habits that eliminate mystery Friday AI breakages!

### Act 2: Git-Tracked Prompts & Pinned Dated Model Snapshots

**Clara:** Habit One: store every prompt template inside your Git repository alongside code, with a clear semantic ID like invoice-extract-v2-4! Every edit goes through a Pull Request showing a line-by-line diff, just like the versioned changelogs inside Shubham Saboo's Self-Improving Agent Skills workflow! Habit Two: pin EXACT dated model snapshot IDs in production config. NEVER point production at a floating alias like latest or preview!

**Sam:** When a vendor silently rotates a floating alias overnight, tone, refusal strictness, or JSON formatting can shift at 3 AM without a single commit on your team! Pinning a dated snapshot means YOU choose the Tuesday afternoon you test a new model against your fifty golden cases!

**Clara:** Version your tool schemas and JSON output definitions inside the exact same Git commit as your prompt! Splitting them across two separate admin consoles guarantees silent parsing crashes whenever someone renames a field.

### Act 3: Trace Stamping, Canary Flags & 10-Second Rollbacks

**Clara:** Habit Three: stamp both prompt_version and model_id onto EVERY single production log and database output row! If Finance asks why Tuesday's report differed from Monday's, you see in two seconds whether it was version 2. 3 or 2. 4. Habit Four: roll major prompt or model updates through a 10 percent feature-flag canary first!

**Sam:** If verifier catch rates tick up by even two percent during that 10 percent canary window, Ops flips the feature flag straight back to version 2. 3 in ten seconds flat! Zero emergency rewrites and zero broken weekends.

**Sam:** For high-stakes legal or billing apps, run Shadow Mode for twenty-four hours before even a ten percent canary! Replay live anonymized requests through the new prompt silently in the background and compare diffs with zero user exposure.

### Act 4: AI Default Trap vs. Code-Disciplined Prompt Releases

**Sam:** Wait, does putting prompts in Git lock non-technical PMs out of improving wording? Not at all! Any PM can edit a clean Markdown prompt file directly in GitHub's browser UI, open a Pull Request. Watch the fifty Golden Evals turn green in ninety seconds, and ship safely with full history!

**Clara:** Add one recurring calendar reminder sixty days before any pinned model snapshot retires, run your Golden Suite against the successor snapshot. Upgrade calmly on your own schedule! Add a mandatory code-owner approval rule on your prompts folder so nobody sneaks an untested wording tweak into Production on Friday afternoon.

### Act 5: Every Prompt Change Earns A Diff, A Golden Pass, And A Tag

**Sam:** Keep prompts in Git, pin dated model snapshots, stamp every trace with exact version IDs, and canary every change so you can revert in ten seconds.

**Clara:** Next in Episode Nineteen: AI Observability! What exact fields belong inside every PII-scrubbed AI trace so you diagnose any weird hallucination in sixty seconds!
