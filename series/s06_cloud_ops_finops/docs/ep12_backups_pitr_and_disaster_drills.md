# S06 Ep 12: Backups, Point-in-Time Recovery & Disaster Drills

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 2 · Fearless Releases, Monitoring & Recovery)  
> **Mental Model:** The Airport Fire Drill & Time-Machine Rewind Dial  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

After a bad SQL update zeroes out 8,000 customer account balances at 2:14 PM, a team tries restoring their nightly backup for the very first time and discovers the backup cron script has been silently failing for four months.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders assume 'managed cloud means backups are handled' without turning on Point-in-Time Recovery (PITR), defining RPO/RTO targets, or ever actually testing a restore drill before an emergency hits.
- **Production Rule:** Turn on managed Postgres automated daily snapshots PLUS continuous Point-in-Time Recovery (WAL archiving) replicated to a separate backup region, document exact RPO and RTO targets in your runbook, and run a 15-minute restore drill into a fresh Staging DB every quarter.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Document and verify our database disaster recovery setup: confirm automated encrypted snapshots plus continuous Point-in-Time Recovery (PITR) are enabled on Production Postgres, write our exact RPO and RTO targets into RUNBOOK.md, and provide a step-by-step 15-minute quarterly restore drill restoring Production's backup into an isolated test instance.
```

### Architecture / InfoSec Review Question

> If an erroneous script deletes half your invoices table at 2:14 PM today, how many minutes of data do you lose (RPO), how fast are you back online (RTO), and when did you last test a real restore?

### Drop-In `AGENTS.md` Rule

- **S06-12:** Enable automated encrypted snapshots plus continuous Point-in-Time Recovery (PITR) on every Production database, document explicit RPO and RTO goals, and verify backup integrity with scheduled quarterly restore drills.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Backup Script That Had Silently Failed For Four Straight Months

**Sam:** At two-fourteen PM on a Wednesday, an operations script ran an UPDATE query missing its WHERE clause and accidentally zeroed out eight thousand customer account balances! Everyone exhaled saying 'Thank goodness we have nightly backups!' Then they opened the backup bucket and discovered the custom pg_dump script had failed with a password error four months earlier! Every single backup file was zero bytes!

**Clara:** Memorize the oldest law in Operations: an untested backup is NOT a backup, it is a wish! Picture an airport fire brigade that never actually connects its hoses to a hydrant until a jet catches fire. Every production corporate app needs two exact things: Point-in-Time Recovery AND quarterly restore drills.

### Act 2: RPO & RTO In 30 Seconds (The Only Two Numbers Executives Care About)

**Sam:** Every corporate InfoSec questionnaire and SOC2 auditor asks for TWO acronyms: RPO and RTO! Translate both in twenty seconds so builders never confuse them.

**Clara:** RPO, Recovery Point Objective, measures how much DATA you can afford to lose going backward in time! If you ONLY take midnight nightly backups and crash at two-fourteen PM, you lose FOURTEEN HOURS of Wednesday's orders! RTO, Recovery Time Objective, measures how long the app can stay OFFLINE while you restore! For example: RPO under five minutes, RTO under sixty minutes.

### Act 3: Point-In-Time Recovery (PITR): Rewinding Postgres To 2:13:55 PM

**Sam:** How do we get a five-minute RPO without paying a fortune for custom backup scripts? Turn on Managed Postgres Point-in-Time Recovery, or PITR, inside AWS RDS, Google Cloud SQL, or Neon!

**Clara:** PITR pairs automated encrypted daily snapshots with continuous Write-Ahead Log archiving every few seconds! When that bad UPDATE runs at two-fourteen-zero-zero PM. You spin up a brand-new clone of your database dialed straight to two-thirteen-fifty-five PM, literally five seconds BEFORE the bad query ran! Zero lost Wednesday morning orders, and your live database stays untouched while you verify the recovered rows!

### Act 4: The 15-Minute Quarterly Restore Drill (Plus Separate S3 Versioning)

**Sam:** Wait: do NOT forget your uploaded W-9 PDFs and expense receipts living in S3! Turning on S3 Bucket Versioning and Object Lock takes two clicks and protects uploaded documents from accidental deletion or ransomware right alongside Postgres PITR!

**Clara:** Put one recurring fifteen-minute calendar invite every quarter. Restore yesterday's Production PITR snapshot into a temporary isolated test instance, run three row-count queries proving data integrity. Record the exact restore minutes against your RTO goal, screenshot the log for SOC2 auditors. And delete the test clone cleanly!

**Sam:** Check one more checkbox inside AWS RDS or Cloud SQL: copy your encrypted automated backups to a SECOND geographic region! Even if an entire primary cloud region goes dark for six hours, your company's financial ledger sits safe across the country.

**Clara:** Cross-region encrypted backup replication costs a few dollars a month for most internal databases. And immediately satisfies Enterprise Business Continuity reviews without paying for expensive active-active servers!

**Sam:** Show your CFO and SOC2 auditor a clean dated log proving last month restore drill succeeded in eleven minutes. Disaster recovery turns from a scary question into your strongest credibility asset!

### Act 5: Phase Two Cleared: Fearless Releases & Rewindable Data

**Sam:** Turn on managed Postgres PITR plus S3 Versioning, write explicit RPO and RTO targets in your runbook, and prove restores work every single quarter!

**Clara:** That wraps Phase Two of Cloud Ops and FinOps! Next up in Phase Three, Episode Thirteen: decoding cloud billing anatomy and protecting your budget from surprise fifteen-thousand-dollar cloud and AI invoices!
