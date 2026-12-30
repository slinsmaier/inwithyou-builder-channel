# S06 Ep 09: One-Click Rollbacks & Database Compatibility Rules

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 2 · Fearless Releases, Monitoring & Recovery)  
> **Mental Model:** The Pilot's Go-Around Maneuver On Approach  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A broken deploy crashes checkout, so Ops clicks Rollback to yesterday's container image; the rollback crashes too because the new release already ran DROP COLUMN on a column yesterday's code still reads.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI coding agents bundle destructive ALTER TABLE DROP COLUMN or RENAME COLUMN migrations directly inside feature deploys, making one-click application rollbacks impossible during an outage.
- **Production Rule:** Deploy immutable tagged container images so rolling back takes 60 seconds, AND enforce backward-compatible Expand-and-Contract database migrations (never dropping or renaming a live column in the same deploy that removes its readers).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our upcoming deployment and SQL migrations for instant rollback safety: verify container builds use immutable commit SHA tags, verify zero DROP COLUMN, RENAME COLUMN, or NOT NULL locks run alongside new app code, and split any breaking column change into three safe Expand-Migrate-Contract deploys.
```

### Architecture / InfoSec Review Question

> If this Friday's deployment introduces a bug ten minutes after launch, how many seconds does rolling back take, and will yesterday's app version still run cleanly against today's database schema?

### Drop-In `AGENTS.md` Rule

- **S06-09:** Keep every production release safely rollback-ready in under 60 seconds: deploy immutable image tags and enforce Expand-and-Contract backward-compatible SQL migrations so previous app versions never crash on today's schema.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Rollback That Crashed Too Because Someone Dropped A Column

**Sam:** Every modern cloud platform boasts a shiny 'One-Click Rollback' button! So when our Version 2.4 deploy started throwing HTTP 500s on checkout, Ops calmly clicked Rollback to Version 2.3. Instead of healing, Version 2.3 crashed HARDER! Why? Because Version 2.4's migration had ALREADY renamed a Postgres column that Version 2.3 still expected to read!

**Clara:** In commercial aviation, pilots rehearse the Go-Around Maneuver constantly. If anything feels off ten feet above the runway, push full throttle and climb safely back into clean air! In Cloud Ops, a sixty-second rollback ONLY works if TWO rules hold: immutable tagged builds AND backward-compatible database schemas.

### Act 2: Rule 1: Immutable Build Artifacts (Never Overwrite ':latest')

**Clara:** Rule one: tag every Docker container image with its exact Git commit SHA like app:9f2a4c, NEVER overwriting a single floating label called latest! When an outage hits, you do NOT wait twelve minutes for CI to rebuild code while users rage. You simply point Cloud Run or ECS right back at yesterday's already-built verified container app:7b1e0a and traffic restores in thirty seconds flat!

**Sam:** Even better: on Cloud Run and modern PaaS, the old container revision literally sits warm in history! Shifting one hundred percent of traffic back to Revision 41 takes literally ONE button click and zero rebuild risk!

### Act 3: Rule 2: Expand-And-Contract Migrations (Zero-Downtime Schema Changes)

**Sam:** Now solve the database puzzle! Suppose we truly need to rename a legacy column from cust_amt to amount_cents. How do we make sure Version 2.3 can STILL run cleanly if Version 2.4 rolls back?

**Clara:** Use the Expand-and-Contract pattern across separate tiny deploys! Deploy one, EXPAND: add the brand-new nullable column amount_cents alongside cust_amt without touching or removing cust_amt! Version 2.3 keeps humming happily because cust_amt still exists. Deploy two: write to BOTH columns, backfill historical rows safely in batches, and switch reads to amount_cents. Deploy three, CONTRACT, days later AFTER Version 2.4 is 100% stable: drop the unused old column cust_amt cleanly!

### Act 4: AI Default Trap vs. Go-Around Ready Releases

**Sam:** Remember our Series Ten PR inspection trick! Whenever your AI agent opens a Pull Request touching your migrations folder, scan for three red-flag SQL words. DROP COLUMN, RENAME COLUMN, or ADD COLUMN NOT NULL without a default! If you spot any of them bundled with feature code, ask the agent to split it into Expand first!

**Clara:** And practice your sixty-second rollback button ONCE on Staging before launch day! The middle of your very first live outage is a terrible time to discover where the Rollback menu hides.

**Sam:** Check your async background job payloads during Expand-and-Contract too! Never remove a required JSON field from queued jobs while old worker containers might still be draining yesterday's queue. Add new optional fields first, then clean up days later.

**Clara:** Catching backward compatibility on BOTH Postgres columns AND queued JSON payloads is the mark of a seasoned production architect. Rollbacks stay clean even during heavy midnight queue traffic!

**Sam:** Document the exact two-step rollback command right at the top of RUNBOOK.md so any teammate on call executes a calm thirty-second go-around without searching wiki pages!

### Act 5: Always Keep The Go-Around Runway Open

**Sam:** Never burn your bridge behind a deploy! Tag container images by Git SHA, keep every migration additive during feature launches, and drop obsolete columns days later.

**Clara:** You now know how to roll back in thirty seconds. How do you find out an engine is smoking BEFORE your VP calls you on Slack? Next in Episode Ten: Uptime Monitoring, Health Checks, and Alert Fatigue!
