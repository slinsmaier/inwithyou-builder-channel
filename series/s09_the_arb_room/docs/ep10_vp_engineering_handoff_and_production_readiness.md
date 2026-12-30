# S09 Ep 10: The VP of Engineering Production Readiness & Handoff Review

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Commercial Airline Airworthiness Certificate  
> **Target Runtime:** ~6.7 min

---

## 1. The Workplace Incident

Sam's AI-built Operations tool became a surprise hit with 30 pilot users, and executives now want to roll it out to 800 employees next Monday. Playing VP of Engineering, Clara walks Sam through a realistic Production Readiness Review uncovering six operational gaps (unprotected main branch, floating unpinned dependencies & mixed secrets, missing /health & p95 alerts, destructive ALTER TABLE migration, untested backup restore, and zero on-call runbook), issues a Hold, and approves a rock-solid Pass Two graduation.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders graduate a hit 30-user AI prototype straight to 800 company employees with direct pushes to main, unpinned packages, zero /health checks or p95 alerts, destructive database migrations, untested backups, and nobody assigned to on-call ownership.
- **Production Rule:** Clear a VP of Engineering Production Readiness Review (PRR) across six operational gates: GitHub branch protection + green CI checks, separate Dev/Staging/Prod secret vaults + pinned lockfiles, fast /health endpoint + PII-scrubbed structured JSON logs + p95/5xx alerts, expand-and-contract zero-downtime migrations, a timed PITR backup restore drill meeting RPO/RTO, and a 1-page On-Call Runbook with named ownership.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our internal app for a VP of Engineering Production Readiness Review before scaling from 30 pilot users to 800 employees across six gates: (1) main branch protection + automated CI lint/test gate, (2) pinned dependency lockfiles + strict env secret separation, (3) /health check + structured JSON logs with traceId + p95/5xx alerts, (4) expand-and-contract migration safety, (5) documented PITR restore drill, and (6) 1-page On-Call Runbook & rollback checklist.
```

### Architecture / InfoSec Review Question

> If this app goes down at 10 AM Tuesday when you are on vacation, who gets paged, how do they diagnose the failure in two minutes, and how recently did you test restoring the database from backup?

### Drop-In `AGENTS.md` Rule

- **S09-10:** Never graduate an internal pilot to company-wide production without passing all 6 Production Readiness gates: protected main + CI, isolated secrets + pinned lockfiles, /health + traceId logs + p95 alerts, expand-and-contract migrations, a tested PITR restore drill, and a named On-Call Runbook.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Opens: Scaling A Hit 30-User Pilot To 800 Employees

**Clara:** Welcome back to The ARB Room, Episode Ten! Earlier episodes tackled Security, Privacy, Multi-Tenancy, Scale, FinOps, and Integrations. Today we enter the final gate every breakout internal app faces: the VP of Engineering Production Readiness Review, or PRR! Sam is graduating a hit Ops tool from thirty pilot users to eight hundred employees; I am VP of Engineering.

**Sam:** Thanks Clara! Thirty regional ops managers used ShiftDesk every day for a month, cut scheduling delays in half. Now the COO wants all eight hundred staff onboarded next Monday! Security already blessed Okta SSO and Postgres RLS. Can Engineering bless our company-wide launch?

**Clara:** Love the business pull, Sam! Picture our mental model: A Commercial Airline Airworthiness Certificate. Proving an experimental glider flies smoothly on a sunny Saturday is awesome. Carrying eight hundred paying passengers through rainstorms requires flight recorders, tested emergency chutes, and a named flight crew! Let us inspect six operational gates.

### Act 2: Traps 1 & 2: Unprotected Main Branch & Unpinned Dependencies

**Clara:** Gates One and Two! First, your GitHub repo lets anyone push directly to main with zero automated CI tests! Second, your package. json uses loose caret ranges with no committed lockfile, AND Staging points at the same email and database credentials as Production!

**Sam:** Classic pilot leftovers! Fix One: lock GitHub branch protection on main requiring one Pull Request review plus green GitHub Actions running linter, typecheck, and pytest automatically! Fix Two: commit exact pinned lockfiles so every build is repeatable, and split Dev, Staging, and Production into three totally separate secret vaults and databases!

**Clara:** Enable GitHub Secret Scanning and Dependabot security alerts on the repository too! That takes thirty seconds and blocks accidental API keys or vulnerable packages before they ever merge.

### Act 3: Trap 3: Zero /health Endpoint, Unstructured Logs & Missing Alerts

**Clara:** Gate Three: suppose ShiftDesk stops responding at 9:05 AM Monday! Right now you have no /health endpoint for the load balancer, plain text console. log statements with no trace IDs, and zero automated alerts. How do you find out it is down?

**Sam:** Right now we find out when twelve managers DM me in Slack! Fix Three: expose a fast fifty-millisecond /health endpoint verifying DB reachability. Emit PII-scrubbed structured JSON logs carrying a unique traceId per request, and wire three crisp alerts. Uptime check fails twice, 5xx error rate crosses 1 percent, or p95 latency stays above two seconds for five minutes!

### Act 4: Trap 4: Destructive Schema Migrations Breaking Rolling Deploys

**Clara:** Gate Four! I checked your open feature branch for next week: it runs ALTER TABLE shifts RENAME COLUMN region TO site_code! During a rolling deployment, old containers are STILL querying region for thirty seconds after Postgres renames it. Every live user gets HTTP 500 crashes, and clicking Rollback STILL stays broken!

**Sam:** Huge save! Switch strictly to Expand-and-Contract migrations. Deploy One adds nullable site_code while writing both columns, backfills old rows cleanly, Deploy Two switches reads to site_code. ONLY Deploy Three drops region once zero running containers touch it! Every single deployment stays 100 percent rollback-safe!

**Clara:** Rehearse ONE live code rollback inside Staging this Thursday. Every engineer on the rotation knows the exact two-click command before eight hundred employees depend on ShiftDesk!

### Act 5: Traps 5 & 6: Untested Backups & Missing On-Call Ownership Runbook

**Clara:** Final two gates! Gate Five: you turned on managed Postgres backups. Have you ever actually restored a backup into a clean staging DB and timed it against your RPO and RTO? An untested backup is only a wish! Gate Six: when eight hundred staff rely on ShiftDesk. You are offline on vacation next month, WHO owns paging alerts and WHERE is the one-page rollback runbook?

**Sam:** Fix Five: run a real timed Point-In-Time Recovery restore drill into Staging this week, verify every shift row matches. Record exact recovery time (target RTO under thirty minutes, RPO five minutes)! Fix Six: pair with Platform Engineering to sign a crisp one-page RUNBOOK. md listing Primary Owner, Backup On-Call, dashboard URLs, 60-second deploy rollback steps, and our explicit Day-2 Support SLA!

**Clara:** Notice you do NOT need expensive 3 AM weekend paging if ShiftDesk only runs Monday through Friday 6 AM to 8 PM! Write exact business-hours SLOs right into RUNBOOK. md so nobody burns out over a non-urgent Sunday alert.

### Act 6: Pass One Verdict: Conditional Hold Until Airworthiness Checks Pass

**Clara:** Pass One verdict: CONDITIONAL HOLD! You proved massive business value in the pilot, Sam. Take four days to lock branch protection, split secrets, wire /health. P95 alerts, adopt expand-and-contract migrations, time one real PITR restore drill, and publish RUNBOOK. md with a named backup owner!

**Sam:** Four days well spent! We will run the live PITR drill Wednesday and bring every green screenshot to Pass Two!

### Act 7: Pass Two Return: Timed PITR Drill, Alerts & Runbook Live

**Sam:** Welcome to Pass Two, Clara! All six Production Readiness gates are green! Branch protection plus CI tests guard main. Lockfiles are pinned, and Dev, Staging, and Production sit on three isolated vaults. Our /health endpoint responds in twelve milliseconds, JSON logs stamp traceId with zero PII, and synthetic alerts fired cleanly into #ops-shiftdesk!

**Sam:** Our schema migration now runs clean Expand-and-Contract with zero breaking renames! Wednesday we restored a full Postgres snapshot to five minutes prior in fourteen minutes flat, beating our thirty-minute RTO! And RUNBOOK. md is signed by both Ops and Platform Engineering with a named secondary on-call rotation!

**Clara:** That is how you graduate a business-built AI app into real corporate infrastructure! Pass Two verdict: CLEARED FOR ALL 800 EMPLOYEES ON MONDAY!

### Act 8: Pass Two Approved: Commercial Airworthiness Certified

**Sam:** Protected main, split vaults, fast /health plus alerts, expand-and-contract migrations, a timed fourteen-minute PITR drill, and a vacation-proof runbook! Airworthiness certified with a real flight crew.

**Clara:** Ten ARB Room stress-tests complete! Grab our Episode Ten Production Readiness checklist and one-page RUNBOOK. md template before graduating your next pilot!
