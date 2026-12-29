# S04 Ep 10: Running Heavy Reports Without Crashing Your Live App

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 2 · Reading & Probing SQL Without Being an Analyst)  
> **Mental Model:** Glass Viewing Gallery Over the Vault Floor  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

An eager Finance analyst receives direct database credentials to test an ad-hoc query, accidentally omits a WHERE clause on a write-enabled connection, and triggers a full-table lock while running an unindexed five-way join during peak lunch traffic.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders hand analysts or BI tools their app's main read-write admin database password with zero row limits, zero query timeouts, and no materialized rollups, exposing live production to accidental edits and CPU meltdowns.
- **Production Rule:** Create a dedicated `SELECT`-only Postgres role (`analytics_reader`) pointed at a Read Replica (or curated views), enforce `statement_timeout = '5s'`, cap export row counts, and pre-compute heavy daily rollups overnight.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Set up safe analytics access for our app: define a dedicated read-only Postgres role scoped solely to curated reporting views (zero write privileges, zero PII columns), enforce a 5-second statement_timeout, and move heavy CSV exports to async background jobs.
```

### Architecture / InfoSec Review Question

> If an analyst connects a SQL client or BI dashboard to your app, what enforces read-only permissions, row-level masking, and maximum query duration?

### Drop-In `AGENTS.md` Rule

- **S04-10:** Never share primary read-write database credentials with analysts or BI tools; issue dedicated read-only roles restricted to non-PII reporting views with strict statement_timeout caps and replica isolation.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Shared Admin Password That Locked Production at Noon

**Sam:** Your internal app succeeds, so a Finance analyst asks, 'Hey, can I run a quick SQL query to pull Q3 numbers?' Trying to be helpful, the builder slacks over the app's main Postgres connection string.

**Sam:** Ten minutes later, a runaway five-way join with no WHERE clause locks up the live database for forty-two minutes during peak lunch traffic. Even scarier: that password had full DELETE and DROP privileges!

**Clara:** Think of a glass viewing gallery overlooking a busy factory floor. Visitors observe every production metric clearly through thick glass, yet nobody can lean over and hit the emergency stop button.

### Act 2: The Four Glass Walls of Safe Corporate Analytics

**Clara:** Build that glass viewing gallery in ten minutes using four standard Postgres guardrails. Wall one: create a dedicated read-only role, analytics_reader, granted ONLY SELECT permissions. Wall two: grant access strictly to curated SQL Views that hide sensitive raw columns like password hashes, tokens, and personal emails.

**Sam:** Wall three: set statement_timeout to five seconds directly on the analytics_reader role. If someone writes a monster accidental cross-join, Postgres politely cancels it at second five instead of melting your server for forty minutes!

**Clara:** And Wall four: point heavy BI connections strictly at a Read Replica or synced warehouse. Route huge user CSV downloads through an async background worker instead of blocking live web handlers.

### Act 3: Curated Reporting Views: Protect Analysts From Schema Changes

**Sam:** Wait: what exactly is a SQL View, and why do senior engineers prefer handing analysts views instead of raw app tables?

**Clara:** A SQL View is simply a saved, read-only SELECT query that looks like a neat virtual table. It solves two corporate headaches at once. First, it hides restricted columns like employee SSNs and session tokens automatically. Second, if you rename an internal app column next month, you update the View once and zero executive Tableau dashboards break!

### Act 4: Materialized Views: Instant Dashboards Without Heavy CPU

**Sam:** What if fifty executives all open my app's QBR overview page at nine AM Monday, and that page has to sum two million order rows?

**Clara:** Use a Materialized View! Unlike a regular View, a Materialized View saves the pre-computed summary table on disk and refreshes cleanly every fifteen minutes. All fifty executives get an eight-millisecond dashboard load with a crisp 'Updated 4 minutes ago' label, and your live database barely notices.

### Act 5: Never Let AI Text-to-SQL Run Unconstrained on Production

**Clara:** Bonus warning for AI builders: if you ever build a Chat With Your Database text-to-SQL feature, these exact four glass walls become mandatory InfoSec law. Run AI-generated queries EXCLUSIVELY under your read-only role, strictly against safe tenant-isolated views, with a five-second timeout and hard 1,000-row cap.

**Sam:** Even if someone tries a sneaky prompt injection telling the bot to DELETE all rows, Postgres physically rejects every write under the read-only role. Real safety lives inside the database engine, never inside fragile prompt instructions or hopeful wishes.

### Act 6: Your Read-Only Analytics Setup Prompt

**Clara:** Run this setup before granting any BI tool, analyst, or AI chat box SQL access. Create a dedicated read-only Postgres role scoped solely to curated non-PII reporting views. Enforce a five-second statement_timeout, add a materialized view for heavy rollups, and queue large CSV exports asynchronously.

**Sam:** Phase Two complete! You can now read, audit, and protect SQL like a seasoned owner. Up next in Phase Three, Episode Eleven: ETL, ELT, and why yesterday's corporate data warehouse is always slightly lagging behind your live app.
