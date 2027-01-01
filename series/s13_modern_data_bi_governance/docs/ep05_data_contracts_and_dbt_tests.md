# S13 Ep 05: Data Contracts & Automated dbt Tests (Catch Bad Numbers Before The CFO)

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 2 · Transformation, Testing & Data Contracts)  
> **Mental Model:** Water Quality Lab Running Chemical Tests Before Opening The Main City Valve  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

A fan-out join bug quietly doubles every enterprise customer's ARR on Tuesday night, and the CFO spots the impossible jump during a live investor call. Clara and Sam show how 4 basic dbt tests and a simple 1-page Data Contract stop corrupt numbers from ever publishing.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Overwriting live executive Gold tables directly every morning with zero automated uniqueness, null, referential, or row-count checks. letting silent fan-out joins double revenue overnight.
- **Production Rule:** Enforce the 4 built-in dbt tests (`unique`, `not_null`, `accepted_values`, `relationships`) plus singular reconciliation tests (e.g., warehouse total revenue matches Stripe within $1) inside a Write-Audit-Publish gate backed by explicit producer-consumer Data Contracts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Add a complete data-quality safety net to our warehouse models: (1) dbt `schema.yml` enforcing `unique`, `not_null`, `accepted_values`, and `relationships` on every Silver/Gold key, (2) a singular reconciliation test verifying Gold ARR matches billing totals within 0.1 percent, and (3) a Write-Audit-Publish step that holds bad builds in staging instead of overwriting live BI tables.
```

### Architecture / InfoSec Review Question

> If an upstream bug creates duplicate invoice rows or drops 40 percent of yesterday's orders, does our pipeline halt and page Data Ops automatically. or silently publish broken board numbers?

### Drop-In `AGENTS.md` Rule

- **S13-05:** Never publish a Gold analytical table without passing automated `unique`, `not_null`, `accepted_values`, referential, and financial reconciliation tests inside a Write-Audit-Publish gate.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Fan-Out Join That Quietly Doubled Revenue Overnight

**Clara:** Welcome to Episode Five! Here is the most embarrassing data outage in corporate life. An analyst joins `invoices` to `account_owners`. Last week each account had one owner; today Enterprise accounts have TWO co-owners! That harmless-looking SQL join silently duplicates every single enterprise invoice. and suddenly Q4 revenue jumps forty percent overnight!

**Sam:** Think back to our Municipal Water Plant! Nobody opens the city water valve first and waits for citizens to notice cloudy tap water! A Water Quality Lab tests every batch BEFORE the valve opens! In analytics, those lab checks are automated dbt tests plus Data Contracts!

### Act 2: The 4 Built-In dbt Tests That Catch 90% Of Data Disasters

**Clara:** You do not need complex machine learning to catch ninety percent of analytics bugs! Four simple YAML tests in dbt do the heavy lifting! One: `unique` on `invoice_id`. catches that fan-out doubling bug in two seconds! Two: `not_null` on `amount_cents` and `customer_id`! Three: `accepted_values` catching surprise typos like `PAID_NEW`! Four: `relationships` verifying every invoice links to a real customer!

**Sam:** Add one fifth killer check Finance adores: a cross-system reconciliation test! Compare the grand total inside your Gold `mart_revenue` table against raw Stripe settlement totals every morning! If they drift by more than one dollar, halt the build and page the owner!

### Act 3: Write-Audit-Publish (WAP): Keep Yesterday's Good Numbers If Today Fails

**Clara:** Never overwrite a live Gold table directly and test it afterward! Use Write-Audit-Publish! Step One: write today's freshly computed rows into a temporary staging table! Step Two: run every dbt quality and reconciliation test against that staging table! Step Three: ONLY if 100 percent of tests pass green do you execute a one-millisecond atomic swap into production! If a test fails, executives still see clean yesterday data with a clear staleness banner while Data Ops fixes the bug!

**Sam:** Every CFO in the world prefers a dashboard saying 'Updating. showing yesterday's verified close' over a live chart loudly screaming fake doubled revenue!

### Act 4: Data Contracts: Ending Silent Breaking Changes From App Teams

**Sam:** Wait. dbt tests catch broken data AFTER an app engineer drops or renames a column! How do you stop silent breaking changes BEFORE they even merge? With a one-page Data Contract! Think of it as an API contract for critical database tables!

**Clara:** A practical Data Contract holds just four fields in Git: the table owner, the guaranteed column names and types, the freshness SLA, and a CI check inside the app repo! If an engineer tries renaming `subscription_status`, GitHub Actions flags the breaking contract right inside their Pull Request so both teams coordinate an expand-and-contract migration peacefully!

### Act 5: Alert Fatigue Killer: Severity Tiers For Data Tests

**Clara:** Watch out for one operational killer: alert fatigue! If a missing UTM campaign tag on two blog leads halts the entire morning finance refresh, teams get angry and turn off EVERY test! Split dbt checks cleanly into two tiers: `severity: warn` for soft marketing anomalies, and `severity: error` ONLY for hard revenue, billing, and key-integrity breaks!

**Sam:** Tag every dbt model with an `owner_channel` like `#revops-alerts` or `#finance-data`! Routing each failure directly to the person who owns the upstream CRM or billing rule fixes root causes in hours instead of weeks!

### Act 6: Takeaway: 4 Tests + WAP + 1-Page Contract = Trusted Board Data

**Clara:** Lock in Episode Five! Wire the four built-in dbt tests plus financial reconciliation behind a Write-Audit-Publish gate, and wrap critical source tables in lightweight Data Contracts! Next up in Episode Six: the Semantic Layer. defining Net Dollar Retention once so Tableau, Excel, and AI agents agree to the exact penny!

**Sam:** Grab our starter `schema. yml` test pack and 1-page Data Contract template inside the Episode Five study guide!
