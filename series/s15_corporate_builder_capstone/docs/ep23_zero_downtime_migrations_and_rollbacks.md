# S15 Ep 23: Capstone Ch 23: Zero-Downtime Expand-And-Contract Migrations & One-Click Rollbacks

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 4 · InfoSec, ARB, Chaos Testing, Observability & FinOps)  
> **Mental Model:** Building A New Highway Bridge Lane Beside Traffic Before Closing The Old Asphalt  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Day-1 launch is easy; Day-14 updates are where naive teams accidentally lock tables for 10 minutes or crash live containers by renaming a column! Clara and Sam lock Meridian's safe release pipeline: Expand-and-Contract SQL migrations, CI lock linters, canary rollouts, and instant rollbacks.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Generating destructive `ALTER TABLE RENAME COLUMN` or `DROP COLUMN` migrations that immediately crash currently running containers during rolling deploys and make rolling back code impossible.
- **Production Rule:** Enforce the 3-step Expand-and-Contract pattern for every breaking Postgres schema edit (add nullable new column + dual-write -> backfill + switch reads -> drop old column in a later release), block locking DDL statements in CI Gate Five, and use versioned Cloud Run revisions with 10% canary traffic and instant 30-second rollbacks.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Configure Meridian Global's zero-downtime deployment guardrails: add a Postgres migration linter in CI Gate Five rejecting destructive `RENAME`/`DROP` or non-`CONCURRENTLY` index builds, document our 3-PR Expand-and-Contract workflow with a concrete example, and configure immutable container revisions with 10% canary rollout and 30-second rollback triggers.
```

### Architecture / InfoSec Review Question

> If we deploy a broken feature release on Tuesday morning at 10 AM, can we revert to the previous healthy version in under 60 seconds without corrupting database columns?

### Drop-In `AGENTS.md` Rule

- **S15-23:** Run all breaking schema changes via 3-step Expand-and-Contract migrations, use `CREATE INDEX CONCURRENTLY`, lint against locking DDL in CI, and keep container revisions instantly rollback-safe.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Naive 'ALTER TABLE RENAME' Crashes Live Production Mid-Deploy

**Clara:** Welcome to Chapter Twenty-Three! Launching Version One is clean because the database starts empty. Watch what breaks teams two weeks AFTER launch! Suppose Procurement asks to rename `notice_days` to `cancellation_window_days`. An AI coding tool writes `ALTER TABLE contracts RENAME COLUMN`! During a rolling deploy, live containers running Version One still query `notice_days` and instantly spray HTTP `500` errors across every screen!

**Sam:** Hold this mental model: Building A New Highway Bridge Lane Right Next To Live Traffic, Shifting Cars Smoothly Over, And ONLY Demolishing The Old Asphalt Weeks Later! Engineers call this Expand-And-Contract!

### Act 2: The 3-Step Expand-And-Contract Playbook (Zero Downtime, 100% Rollback-Safe)

**Sam:** Watch how calm and safe Expand-And-Contract works! Release One, Expand: add the new nullable `cancellation_window_days` column alongside the old column and dual-write both values! Every running container stays 100 percent happy, and rolling back breaks nothing!

**Clara:** Next, run a throttled background backfill populating historical rows without locking the table! Release Two switches app reads cleanly over to the new column while verifying dashboards stay green for forty-eight hours! ONLY in Release Three, Contract: drop the unused old column safely once zero live code references it!

### Act 3: CI Gate Five Linter: Automatically Catch Locking Table Changes Pre-Merge

**Clara:** Remember Autopsy One from Series Eleven, where one regular `CREATE INDEX` froze an entire enterprise database for five brutal minutes? We wire an automated SQL linter straight into CI Gate Five! It rejects any bare `CREATE INDEX` missing `CONCURRENTLY`, blocks unsafe `RENAME` or `DROP` statements, and forces `SET lock_timeout = '3s'` so migrations fail safely instead of queuing every live buyer!

**Sam:** Every single migration also runs rehearsed against our staging database first before touching US or Frankfurt production! Catching locking SQL migrations automatically in CI protects live buyers from five-minute table freezes forever! No risky Friday schema surprises ever slip past Gate Five!

### Act 4: 10% Canary Rollouts & One-Click 30-Second Revision Rollbacks

**Sam:** Now protect application code releases the exact same way! Never slam 100 percent of Meridian users onto a brand-new container image instantly. Our deploy script routes ten percent canary traffic first and watches all five SLO alerts for ten minutes!

**Clara:** If `5xx` errors tick up even half a percent, ONE command shifts 100 percent of traffic right back to the previous immutable container revision in thirty seconds flat! Because our database follows Expand-And-Contract, the old container runs flawlessly against the database immediately!

### Act 5: Feature Flags Decouple Shipping Code From Exposing Features To Staff

**Clara:** Combine canary deploys with clean tenant feature flags! Engineering merges small safe Pull Requests into production every day behind flags turned OFF! Then Procurement enables a new feature for five friendly pilot buyers on Tuesday morning, with an instant zero-deploy off switch if anything feels clunky!

**Sam:** Releasing updates stops feeling like defusing a bomb and becomes calm, boring, repeatable routine! Small daily merges behind clean flags cut release risk down to near zero while speeding up real user feedback! Every migration also runs cleanly forward and backward inside staging first!

### Act 6: Chapter 23 Locked: Expand-And-Contract SQL, Lock Linting & 30s Rollbacks

**Clara:** Chapter Twenty-Three is locked! Our parallel highway bridge pattern, CI lock linter, canary splits, and thirty-second rollbacks keep production calm long after launch day! Next up in Chapter Twenty-Four, closing Phase Four: wiring Meridian's Production FinOps Breakers and passing our final 22-Point Pre-Flight Launch Gate! You ship improvements every single week without ever taking Meridian offline for a maintenance window!

**Sam:** Grab our CI SQL lock linter and Expand-And-Contract checklist inside the Chapter Twenty-Three study guide! See you in Chapter Twenty-Four!
