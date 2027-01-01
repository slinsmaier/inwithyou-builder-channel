# S13 Ep 03: ELT Pipes, Change Data Capture & Surviving Schema Drift

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 1 · Metric Drift & Modern Data Foundations)  
> **Mental Model:** Sealed Intake Tank Receiving Raw Water Untouched Before Any Filtration Begins  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

A Salesforce admin renames one picklist field on Friday afternoon, and by Monday morning six executive revenue dashboards show zero pipeline. Clara and Sam demystify ETL vs. ELT, incremental Change Data Capture (CDC), and automated schema-drift alerts.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Writing fragile custom Python cron scripts that mutate business fields mid-flight before saving raw payloads, doing full-table daily wipes, and silently breaking whenever a SaaS vendor adds or renames a column.
- **Production Rule:** Use ELT (Extract-Load raw untouched into a `raw_*` landing schema, then Transform inside SQL/dbt), prefer incremental watermark or Change Data Capture (CDC) syncing over full-table reloads, preserve `_loaded_at` metadata, and wire automated schema-drift alerts before downstream charts silently break.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Review our data ingestion pipeline from Salesforce/Stripe/Postgres into our warehouse: verify we follow ELT (immutable raw landing tables), use incremental or CDC sync with idempotent merge keys rather than destructive daily truncates, record `_loaded_at` timestamps, and alert owners immediately on upstream schema drift.
```

### Architecture / InfoSec Review Question

> If a SaaS admin renames or deletes a column upstream. or a sync fails at 3 AM. how do we detect stale or broken ingestion automatically before executives make decisions on yesterday's numbers?

### Drop-In `AGENTS.md` Rule

- **S13-03:** Land external source data raw and immutable via incremental ELT or CDC with `_loaded_at` watermarks, never transform destructively in transit, and monitor freshness plus schema drift automatically.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Friday Picklist Rename That Blanked Out Monday's Forecast

**Clara:** Welcome to Episode Three! Picture a classic corporate horror story. On Friday at four PM, a RevOps admin renames one Salesforce field from `deal_stage` to `pipeline_stage`. Nobody tells the analytics team! Monday morning arrives, and the CEO's global forecast chart shows zero dollars!

**Sam:** With old-school ETL. Extract, Transform, Load. brittle scripts tried transforming business logic IN TRANSIT before saving anything! When one column name changed, the pipe crashed and the raw Friday snapshot vanished! Modern teams flipped two letters to ELT!

### Act 2: ETL vs. ELT: Why You Land Raw Water Untouched First

**Clara:** Picture our Municipal Water Plant! In modern ELT. Extract, Load, then Transform. pipes pump raw data from Stripe, Salesforce, and Workday straight into a sealed `raw` landing tank completely UNTOUCHED! Zero business math happens in transit! If a formula bug appears next Tuesday, you fix one SQL line inside your warehouse and replay the entire historical archive without ever re-scraping Salesforce!

**Sam:** And rule of thumb for corporate builders: NEVER hand-code custom Python scrapers for standard SaaS APIs like Salesforce, HubSpot, Stripe, or NetSuite! Managed ELT connectors like Fivetran, Airbyte, or Stitch handle pagination, API rate limits, and OAuth refresh automatically for a tiny fraction of an engineer's salary!

### Act 3: Full Reload vs. Incremental Watermarks vs. Change Data Capture (CDC)

**Sam:** How should pipes move rows out of your production app database? Avoid full-table nightly reloads on anything over a million rows. they hammer disk I/O! Incremental sync copies only rows where `updated_at` moved forward, though it misses hard deletes! Best gold standard for Postgres and MySQL: log-based Change Data Capture, or CDC! It quietly tails the database's internal Write-Ahead Log, capturing every insert, update, and delete with near-zero load on your app!

**Clara:** Stamp every landed row with `_loaded_at` and `_source_deleted` metadata! That lets you run automated freshness checks every morning proving Salesforce actually synced within the last sixty minutes!

### Act 4: Surviving Schema Drift & Stale Pipes Before Executives Notice

**Clara:** Lock two operational shields on every executive dashboard! First: configure your ELT tool to alert `#data-ops` in Slack the instant an upstream column disappears or changes type! Second: display a crisp `Data Fresh As Of: 7:02 AM` badge in the top corner of every executive dashboard. turning amber if stale! Honest timestamps build massive executive trust!

**Sam:** Grab a fast InfoSec win at the intake valve! Block `ssn`, `password_hash`, or raw credit notes inside your connector config BEFORE they ever land in the warehouse! Data you never ingest can never leak!

### Act 5: The Re-Ingestion Acid Test: Backfilling 2 Years Safely

**Sam:** Every corporate data team eventually needs a two-year historical backfill after discovering a missing Salesforce field! Use idempotent primary keys with SQL `MERGE` instead of blind `INSERT`. You can safely re-pull twenty-four months in monthly chunks without creating one duplicate row!

**Clara:** Always run large backfills overnight with strict API throttling! Burning through Salesforce's daily API quotas at ten AM stops live sales reps from saving customer deals! After the backfill finishes, run an automated row-count reconciliation against the source system so nobody discovers a missing quarter during board prep! Save every reconciliation pass log cleanly for your next SOC2 audit!

### Act 6: Takeaway: Land Raw, Sync Incrementally, Alert On Drift

**Clara:** Lock in Episode Three! Land raw source tables untouched via managed ELT or CDC, block unneeded PII at the intake valve, and watch freshness plus schema drift automatically! Next up in Episode Four: how dbt transforms that messy raw reservoir through Bronze, Silver, and Gold filtration layers!

**Sam:** Grab our Ingestion SLA & PII Blocklist template inside the Episode Three study guide!
