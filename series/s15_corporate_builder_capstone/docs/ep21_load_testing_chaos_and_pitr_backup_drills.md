# S15 Ep 21: Capstone Ch 21: 10x Load Tests, Container Chaos & Live PITR Backup Restore Drills

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 4 · InfoSec, ARB, Chaos Testing, Observability & FinOps)  
> **Mental Model:** Scheduled Hospital Backup-Generator Fire Drill Pulling The Main Breaker Before Patients Arrive  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Remember InfoSec's one launch condition from Chapter 19? An untested backup is NOT a backup! Clara and Sam run 3 live staging drills before Day-1 launch: a 10x quarter-end load burst, pulling the plug on a worker container mid-PDF, and restoring a wiped staging database via PITR under 30 minutes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Assuming 'AWS RDS automated backups are checked green' guarantees recovery during a ransomware event or bad migration, while never load-testing peak quarter-end uploads.
- **Production Rule:** Execute and record 3 pre-launch staging drills: (1) 10x quarter-end load test (`400` virtual users + `200` simultaneous PDF uploads) checking p95 < 300ms, (2) Chaos container kill mid-job proving zero lost uploads or logins, and (3) Timed Point-In-Time Recovery (PITR) restoring staging Postgres to 3 minutes prior and recording exact RPO/RTO timings.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create Meridian Global's Pre-Launch Resilience Drill runbook (`docs/RESILIENCE_DRILLS.md`) plus an automated `k6` load script simulating 400 concurrent quarter-end users and 200 PDF uploads, a container-termination verification check proving stateless session & queue recovery, and step-by-step Postgres PITR restore instructions recording actual RPO and RTO timestamps.
```

### Architecture / InfoSec Review Question

> When was the last date a human engineer actually restored Meridian's PostgreSQL backup onto a clean instance and verified row counts, and how many minutes did it take?

### Drop-In `AGENTS.md` Rule

- **S15-21:** Never launch a regulated corporate app without executing and documenting three staging resilience drills: 10x load verification, mid-flight container kill recovery, and a timed end-to-end PITR database restore.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Golden SRE Law: An Untested Backup Is A Wish, NEVER A Backup!

**Clara:** Welcome to Chapter Twenty-One! Remember Autopsy Fifteen from Series Eleven: a company paying for nightly cloud backups discovered DURING a real crisis that nobody held the decryption key! An untested backup is only a wish! Today we fulfill InfoSec's launch condition by running three live fire drills inside Meridian's staging environment!

**Sam:** Hold this mental model: A New Hospital Pulling Its Main Electrical Breaker On Purpose To Time Its Backup Generators BEFORE A Single Patient Moves In! Better to spot a jammed valve calmly on Wednesday afternoon than at three AM during quarter-end!

### Act 2: Drill 1: 10x Quarter-End Load Burst (400 Virtual Users + 200 PDFs)

**Sam:** Drill One: fire a fifteen-minute `k6` load script simulating ten-times expected peak traffic! Four hundred virtual Meridian users filter contracts, run clause searches, and upload two hundred sample PDFs simultaneously while nightly reconciliation runs in the background! Running ten-times realistic load inside staging exposes hidden bottlenecks cleanly before real buyers ever click a button!

**Clara:** Look why we ALWAYS load test before launch! On run one, our dashboard hit 118 milliseconds p95 with zero errors, EXCEPT our legal audit export query spiked to 1. 4 seconds! We spotted one missing composite index on `audit_events(subsidiary_id, created_at)`, added it cleanly, and watched p95 drop straight to 22 milliseconds!

### Act 3: Drill 2: Chaos Container Kill (Prove 100% Stateless Resilience Live!)

**Clara:** Drill Two: pure chaos! While Sam stays logged in reviewing an invoice variance and ten PDF extraction jobs sit mid-flight, we deliberately terminate BOTH running FastAPI containers and ONE background worker container!

**Sam:** Check the outcome! Because Okta sessions live in Redis, Sam stays logged in untouched! Because PDFs live in S3 and Redis requeues unacknowledged jobs automatically, all ten contracts complete cleanly within forty seconds on fresh replacement containers! Zero lost bytes! That live container-kill proof confirms Meridian stays 100 percent stateless under real quarter-end stress!

### Act 4: Drill 3: Live Timed PITR Postgres Restore (Beat Our 30-Minute RTO Budget!)

**Sam:** Drill Three: start a real stopwatch! Inside staging, we deliberately run a simulated mistake wiping five hundred test contracts at 2:14 PM! Following our written runbook step-by-step, we launch a Point-In-Time Recovery clone targeting 2:12 PM. We verify our KMS decryption key, confirm exact row counts plus `FORCE RLS` policies, and point staging traffic straight to the restored database!

**Clara:** Stopwatch stopped at ELEVEN minutes and forty seconds with ZERO lost committed rows! That beats our Chapter Three NFR budget (RPO under five minutes, RTO under thirty minutes) by more than two-to-one!

### Act 5: Bonus Drill: 45-Second AI Kill Switch & Quarterly Calendar Lock

**Clara:** We finish with a forty-five-second test flipping `AI_EXTRACTION_ENABLED` off and confirming core PDF uploads and nightly variance checks stay 100 percent green! Then we attach the signed timestamps straight to InfoSec's ticket AND put a recurring ninety-day restore drill permanently on Meridian's engineering calendar!

**Sam:** InfoSec marks our final pre-launch condition CLOSED! Now we wire observability so on-call sees any future hiccup in seconds! Every single resilience promise now carries timestamped proof rather than hopeful cloud console checkboxes!

### Act 6: Chapter 21 Locked: 10x Load, Stateless Chaos & 11-Min PITR Proven Live!

**Clara:** Chapter Twenty-One is locked! We pulled the breaker on purpose and proved our backup generators work under real load, container crashes, and an eleven-minute Postgres PITR restore! Next up in Chapter Twenty-Two: wiring zero-PII structured JSON logs, distributed `traceId` stitching, and low-noise on-call alerts!

**Sam:** Grab our `k6` load script and PITR Restore Runbook inside the Chapter Twenty-One study guide! See you in Chapter Twenty-Two!
