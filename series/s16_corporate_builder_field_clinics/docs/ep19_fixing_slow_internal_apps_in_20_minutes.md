# S16 Ep 19: Field Clinic 19: Diagnosing A Painfully Slow Internal App In 20 Minutes Flat

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 3 · Data, Integration & Legacy ERP Clinics)  
> **Mental Model:** Plumber Checking The 3 Exact Pipe Choke Points Before Ever Ripping Up The Whole Floor  
> **Target Runtime:** ~4.1 min

---

## 1. The Workplace Incident

Your app felt instant on localhost with 20 sample rows; two weeks after launch it takes 9 seconds to open a table! Before paying for giant servers, Clara and Sam check the 3 exact choke points causing 90% of slow internal apps.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Upgrading to an expensive 16-CPU cloud server when the real cause is 1 missing Postgres index, an ORM N+1 query loop, or sending 50,000 unpaginated rows to Chrome.
- **Production Rule:** Measure before guessing using Chrome DevTools Network tab + Postgres `EXPLAIN ANALYZE` across the Big 3 culprits: (1) Paginate responses (`LIMIT 50`) instead of dumping 20,000 JSON rows, (2) Replace ORM `for`-loop N+1 queries with one `JOIN` or `WHERE id IN (...)`, and (3) Add composite `CREATE INDEX CONCURRENTLY` on `WHERE`/`ORDER BY` columns.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Profile this slow endpoint (`/api/contracts`, taking 8.4s): inspect the SQL query count (checking for ORM N+1 loops), check returned JSON payload size (enforce cursor/page `LIMIT 50` and select only needed columns), and run `EXPLAIN ANALYZE` to recommend exact `CREATE INDEX CONCURRENTLY` indexes.
```

### Architecture / InfoSec Review Question

> Did we verify query plans (`EXPLAIN ANALYZE`) and response pagination at 100x pilot row volume rather than throwing larger cloud instances at inefficient queries?

### Drop-In `AGENTS.md` Rule

- **S16-19:** Diagnose slow endpoints by checking payload size/pagination, SQL query count (N+1 loops), and Postgres `EXPLAIN ANALYZE` sequential scans BEFORE ever paying for larger cloud hardware.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Don't Buy Bigger Servers! 90% Of Slow Apps Hide Strictly 3 Easy Bugs

**Clara:** Welcome to Clinic Nineteen! Your app felt lightning fast on your laptop with twenty test rows! Now two weeks into pilot with ten thousand rows, the main dashboard spins for NINE brutal seconds! Stop! Do NOT upgrade your cloud database to a two-thousand-dollar giant box yet!

**Sam:** Hold this mental model: A Smart Plumber Checking The Three Classic Pipe Choke Points With A Gauge BEFORE Ever Jackhammering Your Whole Floor! Ninety percent of slow internal apps come down to three exact twenty-minute fixes!

### Act 2: Culprit 1: Unpaginated Payload Bloat (Sending 25,000 Rows To Render 25!)

**Sam:** Open Chrome DevTools Network tab and reload the slow page! Look straight at the `Size` column! Classic AI coding trap: `SELECT * FROM contracts` with ZERO `LIMIT`! Your backend is shipping eighteen megabytes containing twenty-five thousand rows and huge text blobs just so React can display twenty-five rows on screen!

**Clara:** Fix One takes five minutes: add server-side pagination (`LIMIT 50`) and select ONLY the six summary columns rendered in the table, never full extracted PDF text! Watch payload size drop from eighteen megabytes to fourteen kilobytes!

### Act 3: Culprit 2: The Infamous ORM 'N+1 Query Storm' (501 Trips Instead Of 1!)

**Clara:** If payload size looks tiny yet the API still takes four seconds, check SQL query count per page load! AI agents constantly write a hidden N+1 Query Storm. One SQL query fetches fifty contracts, then a Python `for` loop fires FIFTY MORE separate database queries fetching each vendor's name one by one! Swap that loop for ONE single SQL `JOIN` or `WHERE id IN (... )` and watch fifty-one database trips collapse to ONE!

**Sam:** Just tell your coding agent: 'Log exact SQL query count for `GET /api/contracts`. If it runs more than three queries, eliminate every N+1 loop using eager `JOIN`s! '

### Act 4: Culprit 3: Missing Postgres Indexes (`Seq Scan` On 500K Rows!)

**Sam:** Finally, if ONE single SQL query still takes two seconds, run `EXPLAIN ANALYZE` in Postgres! Spot the red-flag words `Seq Scan`, meaning Postgres is reading every single page of the entire book cover-to-cover. Why? Because you never indexed your `WHERE` or `ORDER BY` filter columns!

**Clara:** Add one targeted composite index using `CREATE INDEX CONCURRENTLY` so zero live users pause while it builds! Watch that two-second scan drop straight down to four milliseconds! Watch out for the classic database index mistake builders make after reading `EXPLAIN ANALYZE`: running bare `CREATE INDEX` straight against a busy production table during business hours. A plain `CREATE INDEX` locks writes on that table until the scan finishes, freezing every user trying to save a form! Always write `CREATE INDEX CONCURRENTLY` inside your migration so Postgres builds the index smoothly in the background with zero downtime.

### Act 5: Bonus Culprit 4: Synchronous Slow Work Still Hiding Inside A Web Route!

**Clara:** Quick bonus check: if DevTools Waterfall shows a third-party Slack, ERP, or LLM call sitting inside a page load. Move it asynchronously to Redis or cache read-only reference lookups with a short TTL! Once you cut page load time from four seconds down to eighty milliseconds. Prevent regressions permanently by adding a tiny CI performance budget check on your top three API endpoints. Seed ten thousand realistic synthetic rows in staging and assert p95 response latency stays strictly under two hundred milliseconds. Fast software stays fast only when speed is measured automatically.

**Sam:** Next up in Clinic Twenty: why naive bulk CSV importers silently corrupt corporate databases halfway through row 412, and the clean Dry-Run Preview pattern that fixes them forever!

### Act 6: Clinic 19 Prescribed: Paginate, Kill N+1 Loops & Index Concurrently!

**Clara:** Clinic Nineteen prescription locked! Check all three pipe choke points before buying bigger cloud servers: paginate payloads, kill N+1 loops, and add concurrent composite indexes! See you in Clinic Twenty!

**Sam:** Grab our 20-Minute Slow-App Diagnostic Prompt inside the Clinic Nineteen study guide! See you in Clinic Twenty!
