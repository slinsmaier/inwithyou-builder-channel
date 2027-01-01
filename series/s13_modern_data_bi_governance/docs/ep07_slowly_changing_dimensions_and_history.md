# S13 Ep 07: Slowly Changing Dimensions (Why One CRM Edit Rewrites Last Year's Numbers)

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 3 · Time Travel, Events & Operational Analytics)  
> **Mental Model:** Dated Historical Ledger Pages Preserving Yesterday's Map Instead Of Erasing It  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

In January Sales reassigns Acme Corp from EMEA to North America, and suddenly last year's closed Q3 regional revenue shifts by $2M overnight. Clara and Sam explain Slowly Changing Dimensions (SCD Type 1 vs. Type 2) and dbt Snapshots in plain English.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Joining historical invoice tables directly against mutable current-state CRM tables (Type 1 overwrite), causing every territory, plan tier, or rep reassignment to retroactively distort closed financial quarters.
- **Production Rule:** Track mutable business attributes (territory, customer tier, account owner, pricing plan) with SCD Type 2 tables (`valid_from`, `valid_to`, `is_current`) built via automated dbt Snapshots, and join historical facts on transaction timestamp inside `[valid_from, valid_to)`.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our historical revenue and cohort queries for Type 1 overwrite bugs: identify mutable dimension columns (territory, plan tier, rep owner), configure dbt Snapshots producing SCD Type 2 `valid_from` / `valid_to` ranges, and update our Gold joins to support both 'As-Was Historical' and 'As-Is Current' reporting explicitly.
```

### Architecture / InfoSec Review Question

> When Finance closes Q4 and Sales reorganizes territories on January 2, does our warehouse freeze historical Q4 territory totals cleanly, or do audited numbers shift silently?

### Drop-In `AGENTS.md` Rule

- **S13-07:** Never join historical financial facts solely to mutable Type 1 tables; capture territory, plan, and owner changes via SCD Type 2 snapshots and label As-Was vs. As-Is views explicitly.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The January Reorg That Quietly Changed Last Year's Q3 Revenue

**Clara:** Welcome to Episode Seven! Picture January second at almost every SaaS company. Sales reorganizes territories and moves Acme Corp from EMEA to North America inside Salesforce! Ten minutes later, Finance refreshes last year's Q3 dashboard and gasps. Closed Q3 EMEA revenue just dropped by two million dollars!

**Sam:** Nobody touched a single Q3 invoice! Your dashboard simply joined historical invoices to the live `accounts` table where Salesforce overwrote `region = EMEA` with `North America`! In data engineering, that silent overwrite is called a Type One dimension!

### Act 2: Type 1 Overwrite vs. Type 2 History (`valid_from` & `valid_to`)

**Clara:** Hold this mental model: Dated Historical Ledger Pages! Type One erases yesterday's entry in pencil and writes over it. Great for fixing a typo in a street address, terrible for territories and plan tiers! Type Two NEVER erases history! When Acme Corp moves on January second, the warehouse closes row one with `valid_to = Jan 1` and inserts row two with `valid_from = Jan 2` and `is_current = true`!

**Sam:** Now when Finance calculates historical Q3 EMEA revenue, SQL joins each invoice date BETWEEN `valid_from` and `valid_to`! Acme's Q3 invoices stay glued to EMEA forever, while Q1 invoices count cleanly in North America! Even if a customer upgrades from Starter to Enterprise mid-year, every historical Q1 invoice stays tied cleanly to Starter while Q3 invoices count under Enterprise!

### Act 3: As-Was vs. As-Is: Why Executives Legitimately Need BOTH Views

**Sam:** Wait: sometimes the new VP of North America genuinely wants to compare this quarter against last year USING the new territory map! That is why top analytics teams expose BOTH labeled dimensions: `region_at_invoice_time` (As-Was) for Finance and commissions, and `region_current` (As-Is) for forward planning!

**Clara:** Best part: you do not hand-code complex history triggers! Inside dbt, a ten-line `snapshot` file automatically checks your raw accounts table every night, detects changed columns, and maintains `valid_from` and `valid_to` timestamps cleanly! Add one automated test verifying zero overlapping date windows for the same account ID!

### Act 4: Which Columns Actually Deserve Type 2 History?

**Clara:** Avoid snapshot bloat by tracking ONLY columns that affect board reporting and payouts! Track customer tier, sales territory, account owner, employee department, and product price plan! Ignore noisy fields like phone number typos or last-login timestamps so your history table stays razor-lean!

**Sam:** Tell your AI copilot which view is default too! Finance queries default to As-Was history, while Sales capacity models default to As-Is current territory!

### Act 5: Warehouse Time Travel Is Not A Substitute For SCD Type 2

**Sam:** One quick myth-buster! Snowflake and BigQuery brag about 'Time Travel' letting you query a table as it looked three days ago! That is an undo button for accidental table drops, expiring in seven to ninety days! It NEVER replaces permanent, BI-queryable SCD Type Two history tables!

**Clara:** Pair Type Two snapshots with a simple quarter-close lock test asserting that prior closed quarters NEVER drift by even one cent after a January reorg! Document that default directly inside your Semantic Layer so Finance never pulls As-Is territory totals by accident during an audit! That single guard saves hours of painful manual reconciliation every January!

### Act 6: Takeaway: Snapshot Mutable Dimensions Before Reorgs Erase History

**Clara:** Lock in Episode Seven! Snapshot territories, tiers, and owners with SCD Type Two so a January reorg never rewrites last year's closed books, and label As-Was versus As-Is clearly! Next up in Episode Eight: clean product event tracking and why `button_click_v2_final` ruins conversion funnels!

**Sam:** Grab our starter `dbt snapshot` config and As-Was join pattern inside the Episode Seven study guide!
