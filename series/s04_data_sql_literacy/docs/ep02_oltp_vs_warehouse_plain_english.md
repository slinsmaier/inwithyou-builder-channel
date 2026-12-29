# S04 Ep 02: Operational Databases (OLTP) vs. Data Warehouses (OLAP)

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 1 · Operational Tables vs. Analytical Archives)  
> **Mental Model:** Live Intake Counter vs. National Archive Reading Room  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A Strategy analyst connects Tableau straight to the live Postgres database powering an internal ordering portal and triggers a five-year revenue aggregation query. CPU spikes to 100 percent and freezes order entry for three hundred employees during peak afternoon hours.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders let BI dashboards (Tableau, Looker, Power BI) query the live operational Postgres database directly, locking rows and starving live app users whenever someone runs a multi-year report.
- **Production Rule:** Keep your live operational Postgres (OLTP) tuned for fast single-record reads and writes; route heavy multi-year analytics (OLAP) to a read replica or corporate data warehouse (Snowflake, BigQuery, Databricks) synced on a schedule.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Separate operational routes from analytical reporting in our architecture: verify which queries run on live Postgres, add read-only replica or scheduled CSV/warehouse export paths for heavy multi-year BI queries, and enforce query timeouts.
```

### Architecture / InfoSec Review Question

> If an executive connects Power BI to your app's data and runs a three-year trend report, what stops that query from slowing down live employee workflows?

### Drop-In `AGENTS.md` Rule

- **S04-02:** Never point BI tools or heavy multi-year aggregation scans directly at the primary operational OLTP database; isolate analytics on a read replica or synced data warehouse with strict statement timeouts.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The One Tableau Refresh That Froze Three Hundred Staff

**Sam:** Picture Tuesday at two PM. A Strategy analyst wants five-year regional order trends from your brand-new internal portal. She asks for your Postgres read password, connects Tableau directly to production, and hits Refresh.

**Sam:** Within ten seconds, database CPU spikes to 100 percent and the live ordering portal freezes solid for three hundred employees. Why did one innocent analytics chart knock over a healthy Postgres database?

**Clara:** Because she asked a fast shipping-intake counter to act like a multi-decade historical library. In corporate data architecture, those are two totally different buildings: OLTP and OLAP.

### Act 2: Live Intake Counter vs. National Archive Reading Room

**Clara:** OLTP stands for Online Transaction Processing. Think of a busy hospital intake counter or parcel clerk. It handles thousands of tiny, instant single-record updates every minute: insert one order, update one approval status, look up one employee by ID. Postgres shines brilliantly at OLTP.

**Sam:** And OLAP, Online Analytical Processing, is the National Archive reading room. Nobody edits individual live receipts there. Analysts scan five million historical rows across four years to calculate quarterly churn and margins.

**Clara:** When engineers mention Snowflake, BigQuery, Redshift, or Databricks, they are naming your company's OLAP Data Warehouse. Warehouses store data by columns instead of rows, letting them sum fifty million invoice amounts in two seconds without slowing a single live employee screen.

### Act 3: Row Storage vs. Column Storage in Ten Seconds

**Sam:** Wait: why is BigQuery or Snowflake ten times faster at summing five years of revenue than my live Postgres database?

**Clara:** Imagine one million paper order folders. Postgres stores every detail of Order 104 together in one folder so pulling up Order 104 takes one millisecond. A warehouse rips out every single 'Total Amount' strip and stacks them in one narrow column box. To sum five years of sales, it scans just that one strip without opening a single full folder.

**Sam:** And conversely, you would NEVER build a live checkout or approval app straight on Snowflake because updating one single row inside a column warehouse is slow and clunky.

### Act 4: The Three-Step Analytics Ladder for Internal App Builders

**Sam:** So if my team app only has ten thousand rows today, do I need to beg Data Engineering for a Snowflake pipeline on day one?

**Clara:** Never over-engineer early. Climb three clean rungs. Rung one: under a hundred thousand rows, simple indexed summary cards inside your Postgres app work fine, guarded by a five-second query timeout. Rung two: when BI tools like Looker or Power BI ask for direct SQL access, point them strictly to a Postgres Read Replica, NEVER the live primary. Rung three: when Finance wants your app joined with Salesforce and NetSuite, sync your tables nightly into the corporate Data Warehouse.

### Act 5: Design Your Operational Tables So Warehouse Sync Is Effortless

**Clara:** Want to become Data Engineering's favorite person in the company? Put three tiny columns on every single table from day one. Add a stable primary key ID, a UTC created_at timestamp, and a UTC updated_at timestamp that refreshes on every edit.

**Sam:** Because with an updated_at column, tools like Fivetran or Airflow only sync rows changed since the last hour instead of copying the entire database every night!

### Act 6: Your OLTP Protection Prompt

**Clara:** Add this guardrail before sharing database credentials with any reporting team. Verify every core Postgres table includes UTC created_at and updated_at timestamps for incremental sync. Enforce five-second timeouts on reporting endpoints, and isolate BI traffic on a read replica or warehouse.

**Sam:** Keep the intake counter separate from the archive reading room. Next in Episode Three, we unpack Table Grain, the single data-modeling concept that eliminates double-counted revenue forever.
