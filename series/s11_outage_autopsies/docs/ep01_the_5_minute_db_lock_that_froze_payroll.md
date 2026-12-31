# S11 Ep 01: The 5-Minute Database Migration Lock That Froze Global Payroll

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Database & Migration Meltdowns)  
> **Mental Model:** NTSB Black-Box Investigation of a Highway Bridge Closure at Rush Hour  
> **Target Runtime:** ~5.9 min

---

## 1. The Workplace Incident

At 9:04 AM on payday Friday, an engineer runs a harmless-looking 1-line database migration to add a new index and backfill a column on the 40-million-row `payroll_ledger` table. Within 90 seconds, every employee portal times out, the app servers crash out of memory, and direct-deposit batching stalls for two hours. Clara and Sam open the NTSB black box to trace the exact lock-queue chain reaction and show the 3-line Postgres rule that makes schema deploys invisible.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Running plain ORM migrations (`ALTER TABLE`, `CREATE INDEX`, or full-table backfills) directly against busy production tables without `CONCURRENTLY` or `lock_timeout` during peak business hours.
- **Production Rule:** Enforce `SET lock_timeout = '2s'` at the top of every migration so blocked DDL aborts safely instead of queuing live traffic, always use `CREATE INDEX CONCURRENTLY`, add columns nullable first, and backfill data in throttled 5,000-row batches.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit this database migration script as if the target table holds 40 million live rows under peak read/write traffic. Identify any `ACCESS EXCLUSIVE` lock or table rewrite risk, add `lock_timeout`, convert indexes to `CONCURRENTLY`, and split backfills into safe batches.
```

### Architecture / InfoSec Review Question

> Does our CI migration linter block plain `CREATE INDEX` and non-nullable backfills, and does every production migration enforce a short `lock_timeout` so it can never queue live requests?

### Drop-In `AGENTS.md` Rule

- **S11-01:** Never run unguarded DDL on busy production tables. Enforce `SET lock_timeout = '2s'`, use `CREATE INDEX CONCURRENTLY`, add new columns nullable first, and run data backfills in small throttled batches outside long locks.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box 09:04 AM: One Tiny Deploy Freezes Payday Friday

**Clara:** Welcome to Series Eleven of the InWithYou Builder Channel: Outage Autopsies! Every episode opens the black box on a real-world corporate software meltdown so you spot the exact dominoes before your own team ever triggers them.

**Sam:** Black-box timestamp: nine oh-four AM on Payday Friday. A product team ships a tiny reporting feature that adds one index and updates one status flag on the forty-million-row payroll ledger table. Staging had only four hundred rows, so the migration finished in twelve milliseconds and passed every test!

**Clara:** Ninety seconds after that deploy hits production, every single app screen spins forever. Payroll approvals freeze, HR dashboards return HTTP 504 timeouts, and all twelve app servers exhaust their database connection pools and restart in a panic!

### Act 2: The Mental Model: Closing an Eight-Lane Bridge Without a Detour

**Clara:** Think like an NTSB crash investigator inspecting a highway bridge! One maintenance truck pulls up at nine AM rush hour demanding to close ALL eight lanes to paint a new stripe. A single slow reporting query already crossing the bridge takes forty seconds to finish. While the paint truck waits for that one slow car, Postgres puts EVERY new incoming car BEHIND the paint truck!

**Sam:** Wait, read that lock queue twice! The migration had NOT even started rewriting the table yet! Simply WAITING in line for an Access Exclusive lock blocked two thousand ordinary payroll reads behind it, turning a two-second maintenance wait into a total bridge standstill!

### Act 3: Forensic Evidence: The Two Fatal Lines Inside One Migration

**Sam:** When responders opened the black box, they found two innocent-looking lines generated automatically by the team's ORM and coding assistant! Line One ran plain `CREATE INDEX`, which freezes EVERY write on the payroll table while scanning all forty million rows. Line Two ran one giant `UPDATE` touching every single row in one massive transaction!

**Clara:** Worst of all, rolling back the web app servers did NOTHING! The database lock stayed stuck inside Postgres until an SRE logged directly into the database console and canceled the stuck migration query manually!

### Act 4: Why Staging Tests and Code Reviews Completely Missed It

**Sam:** Notice why zero red flags went off before launch! In staging, four hundred rows rewrite in twelve milliseconds with zero concurrent users clicking buttons! An AI coding tool writing a migration has zero idea whether your production table holds four hundred rows or forty million!

**Clara:** Humans reading a pull request see one clean line of SQL and click Approve. Without an automated migration safety linter in CI, lock bombs slip straight into production every single month.

### Act 5: The 3-Rule Zero-Lock Fix That Makes Schema Changes Boring

**Clara:** Now look at the permanent three-part safety guardrail! Rule One: put `SET lock_timeout = '2s'` at the very top of every migration! If the paint truck cannot grab the bridge cleanly within two seconds, it politely steps aside and retries later instead of blocking two thousand payroll users!

**Sam:** Rule Two: always build production indexes using `CREATE INDEX CONCURRENTLY`, which paints one lane at a time while traffic keeps moving at full speed! Rule Three: never update forty million rows in one giant lock! Add the new column nullable first, then run a background worker that backfills five thousand rows per second with tiny pauses in between!

### Act 6: Plain ORM DDL vs. Lock-Timeout Zero-Downtime Discipline

**Sam:** Next time your team ships a change touching a big table before payday, ask one calm executive question. Does this migration enforce a two-second lock timeout and build indexes concurrently?

**Clara:** Drop a free migration linter like Squawk into GitHub CI! It blocks dangerous table locks automatically before a human ever has to catch them.

### Act 7: Autopsy Closed: Protect the Bridge Before Painting the Lane

**Sam:** Enforce a two-second `lock_timeout` so migrations abort instead of queuing customers, build every index `CONCURRENTLY`, and backfill big tables in tiny throttled batches!

**Clara:** Grab our Case 01 Migration Safety Checklist in the guide. Next in Autopsy Two, we open the black box on a single retried payment webhook that accidentally billed fourteen hundred enterprise accounts up to forty times!
