# S06 Ep 18: The Go-Live Runbook Every Non-Technical Owner Needs (S06 Capstone)

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 3 · FinOps, Ownership & Go-Live Runbooks)  
> **Mental Model:** The Captain's Pre-Flight Go/No-Go Binder  
> **Target Runtime:** ~5.2 min

---

## 1. The Workplace Incident

An app launches smoothly, then suffers its first glitch three months later while the original builder is on vacation in Italy, and nobody on the team knows where logs live, how to roll back, or who owns the cloud budget.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ship internal apps with tribal operational knowledge trapped solely in one person's laptop and head, leaving zero RUNBOOK.md, zero rollback command, zero budget caps, and zero backup owner.
- **Production Rule:** Commit a crisp 1-page RUNBOOK.md inside the repo root before launch locking down all four flight checks: Runways & CI/CD, Fearless Releases & Rollbacks, Observability & PITR Backups, and FinOps Caps & Shared Ownership.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Generate a 1-page production RUNBOOK.md for our repository covering all 18 Series 06 rules across four quadrants: (1) protected Git/CI/CD pipeline, separate Dev/Staging/Prod + Secrets Manager, official subdomain + auto-TLS; (2) SSO preview URLs, feature flags/kill switches, SHA-tagged 30s rollback + Expand-and-Contract; (3) /healthz + /readyz probes, 4 Golden Signal alerts, PII-scrubbed JSON trace_id logs, PITR + quarterly restore drill; and (4) max_instances, hard AI key caps, 50/80/100% alerts, resource tags, and backup owner.
```

### Architecture / InfoSec Review Question

> If you are offline on vacation next month and a critical alert fires at 2 PM, can a teammate open RUNBOOK.md and diagnose, roll back, or pause the app in five minutes?

### Drop-In `AGENTS.md` Rule

- **S06-18:** Never launch a corporate app without committing a 1-page RUNBOOK.md in the repo root covering CI/CD gates, isolated environments, 60-second rollback commands, Golden Signal dashboards, PII-safe trace logs, PITR restore steps, hard FinOps caps, and a backup owner.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Vacation Test: Can Your Teammate Land The Plane Without You?

**Clara:** Welcome to Episode Eighteen, the Capstone of Series Six: Cloud Ops, Git, CI/CD, Deployments, and FinOps! Across seventeen episodes we built your entire Commercial Airport Operations system from protected Git runways and isolated environments all the way through Preview URLs. Feature Flags, thirty-second Rollbacks, Golden Signals, PITR backups, and FinOps caps!

**Sam:** Run the ultimate Vacation Test right before you launch any internal tool! Suppose you are offline hiking in Italy next month and an alert rings at two PM. Can your backup teammate open ONE file called RUNBOOK.md in your Git repo and diagnose, roll back, or pause the app calmly in five minutes flat?

### Act 2: Quadrants 1 & 2: Runways, CI/CD & Fearless Rollbacks Locked

**Clara:** Quadrant one covers Runways and Pre-Flight Gates: branch-protected main with five fast CI gates under three minutes, three walled-off Dev, Staging. And Prod databases with synthetic seeds, zero secrets in Git, right-sized Managed Containers, and your official company subdomain with auto-renewing TLS!

**Sam:** Quadrant two covers Fearless Releases. SSO-locked Preview URLs on every PR, server-side Feature Flags with instant two-second kill switches on risky AI or billing paths. SHA-tagged container images with the exact thirty-second rollback link pinned at the top of RUNBOOK.md, and Expand-and-Contract additive migrations!

### Act 3: Quadrants 3 & 4: Observability, Backups, FinOps Caps & Shared Ownership

**Clara:** Quadrant three locks down Observability and Recovery. Separate slash healthz and slash readyz routes, external sixty-second probes, strictly four actionable Golden Signal alerts, PII-scrubbed structured JSON logs carrying trace_id. And managed Postgres PITR plus S3 Versioning proven by quarterly restore drills! Quadrant four locks down FinOps and Team Ownership. Max_instances caps, hard AI gateway spend ceilings, hourly Redis breakers, co-located regions with free storage endpoints, full resource cost tags, our Blameless Postmortem link. And TWO named owners plus a shared team alias!

**Sam:** And just like Series One through Five, grab our drop-in eighteen-rule Series Six AGENTS.md Guardrails Pack from the repo root so your AI coding agent checks every single CI, environment, migration, and FinOps guardrail automatically before you merge!

### Act 4: Walk Into Go-Live Review With Your Captain's Binder Ready

**Sam:** In great operations, launch day is supposed to feel wonderfully boring! No midnight firefights, no mystery fifteen-thousand-dollar bills, no blaming juniors, and no panic if you take two weeks off in August!

**Clara:** Look at what you now command across Series One through Six. System Architecture, AI Context Engineering, Corporate InfoSec, SQL and Analytics, Enterprise Integrations, and Cloud Ops plus FinOps! You speak the exact production language of senior engineers, CISOs, and CFOs.

**Sam:** Before taking your next vacation, sit with your backup owner for fifteen minutes and let THEM drive RUNBOOK.md on Staging! Watch them open the log dashboard, trigger a Staging rollback, and inspect the monthly spend cap. Any unclear step gets fixed immediately while the runway is calm!

**Clara:** A fifteen-minute runbook rehearsal with your backup owner proves your app truly belongs to the company, never trapped inside one person's memory.

### Act 5: Series 06 Complete: Next Stop: Production AI & Agentic Systems Deep Dive

**Sam:** Eighteen episodes complete! Your Commercial Airport Operations and Air Traffic Control tower are open for business. Commit RUNBOOK.md today and pass the Vacation Test before launching to staff!

**Clara:** Now for our flagship twenty-two-episode deep dive into the defining frontier of corporate building! Next up in Series Seven: Production AI and Agentic Systems, stepping onto the Supervised Junior Analyst Floor covering RAG, MCP, tool sandboxing, evals, and deterministic policy gates. See you on the floor!
