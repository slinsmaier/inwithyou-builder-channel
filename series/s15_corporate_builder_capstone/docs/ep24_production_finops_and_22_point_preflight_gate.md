# S15 Ep 24: Capstone Ch 24: Production FinOps Breakers & Our 22-Point Pre-Flight Launch Gate

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 4 · InfoSec, ARB, Chaos Testing, Observability & FinOps)  
> **Mental Model:** Commercial Pilot Reading Every Single Pre-Flight Switch Out Loud Before Requesting Runway Clearance  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Phase Four wraps up! Before Meridian's Spend Hub opens its doors to live Procurement, Finance, and Legal staff in Phase Five, Clara and Sam lock hard cloud + AI FinOps budget alerts and walk through our complete 22-Point Enterprise Pre-Flight Checklist with zero skipped boxes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Launching into production with uncapped cloud autoscaling, zero billing alerts, and informal verbal 'looks ready to me!' sign-offs that overlook one critical cookie flag or backup check.
- **Production Rule:** Tag every Meridian resource (`cost_center=spend_hub`, `env=prod`, `region=us|eu`), set hard cloud + AI billing alerts at 50%/80%/100% plus automated container max-instance caps, and complete a signed 22-Point Pre-Flight Go-Live Checklist spanning all 5 Bank Headquarters Wings before opening traffic.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit Meridian Global's Spend Hub against the full 22-Point Corporate System Architecture Pre-Flight Checklist (Wings 1–5) plus Cloud/AI FinOps controls: verify resource cost tags, max Cloud Run container caps, 50/80/100% billing alerts, Redis daily AI token breakers, and generate a signed `docs/GO_LIVE_CHECKLIST.md` readiness report.
```

### Architecture / InfoSec Review Question

> What is our exact worst-case monthly cloud plus AI bill if a runaway bug fires all weekend, and have all 22 pre-flight readiness checks been verified with links before takeoff?

### Drop-In `AGENTS.md` Rule

- **S15-24:** Lock FinOps cost tags, max autoscaling caps, 50/80/100% billing alerts, and a signed 22-Point Pre-Flight Readiness Checklist spanning all 5 architectural wings before opening production to users.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Zero Surprise $15K Cloud Bills: Meridian's 4-Layer FinOps Fence

**Clara:** Welcome to Chapter Twenty-Four, closing out Phase Four of our Meridian Global Capstone! Tomorrow we open Meridian Spend Hub to real pilot employees! First, lock down FinOps so a weekend traffic loop can NEVER hand our CFO a fifteen-thousand-dollar surprise invoice! We build a four-layer cost fence right inside Terraform!

**Sam:** Fence One: mandatory cost tags (`app=spend_hub`, `region=us|eu`) on every single database, bucket, and container so Finance sees exact unit cost automatically! Fence Two: hard Cloud Run `max_instances = 10` autoscaling ceiling! Fence Three: our twenty-five-dollar daily AI gateway breaker per subsidiary! Fence Four: automated cloud billing alerts at fifty, eighty, and one hundred percent of our monthly budget!

### Act 2: Our Final Pre-Flight Check: Wings 1 & 2 (Boundaries, Contracts, State & Locks)

**Sam:** Hold this mental model: A Commercial Airline Captain Reading Every Single Pre-Flight Switch Out Loud With Their Co-Pilot BEFORE Requesting Runway Takeoff Clearance! Even experienced pilots never rely on memory! Let us verify all five wings of our 22-Point Pre-Flight Checklist live!

**Clara:** Wing One, Core Foundations: five clean layers, server rules, typed `4xx`/`5xx` contracts, encrypted S3, four UI states, and our Monolith charter, ALL GREEN! Wing Two, Traffic and State: CDN hashed assets, `Cache-Control: private, no-store`, HTTPS plus `/health`, and stateless boxes! Add tenant-prefixed TTL Redis caches plus database `Idempotency-Key` locks, and Wing Two stands ALL GREEN!

### Act 3: Pre-Flight Check: Wings 3 & 4 (Postgres Integrity, SSO, FORCE RLS & Web Security)

**Clara:** Wing Three, Data Integrity: single managed Postgres with `BIGINT` cents, `CHECK` rules, and `ON DELETE RESTRICT` soft deletes! Pair that with 100x-tested composite indexes and single-transaction ACID variance writes, ALL GREEN! Wing Four, Identity and Security: 4-role RBAC on every route, Okta SSO with `HttpOnly` cookies, and 60-second SCIM revocation! Verify `FORCE RLS` via `NOBYPASSRLS`, zero client secrets, parameterized SQL, CSP headers, and per-user rate limits, ALL GREEN!

**Sam:** Every single security perimeter switch links directly to an automated green CI test, never a manual pinkie promise!

### Act 4: Pre-Flight Check: Wing 5 (Queues, Scaling, PITR, Migrations & Supervised AI)

**Sam:** Wing Five, Production Ops and AI Boundaries! Async PDF queues returning `202 Accepted` with exponential backoff and DLQ plus HMAC webhook verification, GREEN! Scaling headroom proved to 10x load with PgBouncer, GREEN! Zero-PII structured JSON logs with `trace_id`, 11-minute verified PITR backup restore, and Expand-And-Contract SQL linting, GREEN! Regional ZDR AI Gateway, verified Hybrid RAG, Post-Generation Verifier, Blind Legal Panel, YAML Policy Gate, and 5-Tier 60-case Eval Suite, ALL GREEN!

**Clara:** Sam, InfoSec, and Engineering commit their co-signed `docs/GO_LIVE_CHECKLIST. md` straight into Git! Twenty-two out of twenty-two switches verified green!

### Act 5: Runway Cleared! Ready For Live Pilot Users In Phase 5

**Clara:** Phase Four is 100 percent complete! Meridian Global's Spend Hub is officially cleared for takeoff across InfoSec, DPO, ARB, Chaos/PITR drills, Observability, Release Safety, and FinOps!

**Sam:** Now comes the moment of truth in Phase Five! We put real Procurement, Finance, and Legal staff into a friendly pilot and run a Red-Team Bash! Then we handle our first live incident cleanly and drive genuine global adoption!

### Act 6: Phase 4 Complete! Next Up: Phase 5, Friendly Pilot, Red-Team Bash & Handoff

**Clara:** Phase Four of our Meridian Global Capstone is complete! FinOps fences are armed and all twenty-two pre-flight switches stand green for takeoff! Next up in Chapter Twenty-Five, kicking off Phase Five: running Meridian's 2-Week Friendly Pilot with fifteen frontline buyers, Finance AP analysts, and Legal counsel!

**Sam:** Download our complete signed 22-Point `GO_LIVE_CHECKLIST. md` and FinOps Terraform caps inside the Chapter Twenty-Four study guide! See you in Phase Five!
