# S15 Ep 12: Capstone Ch 12: Meridian's dbt Bronze/Silver/Gold Marts & Certified Semantic Layer

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 2 · Core Data Vault, Security, Async Workers & dbt)  
> **Mental Model:** Municipal Water Treatment Plant Delivering One Metered Tap To Both Executive Dashboards And AI  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Phase Two wraps up! Never let CFO dashboards or BI queries hammer live production Postgres. Clara and Sam wire overnight ELT into Meridian's warehouse, build tested dbt Bronze/Silver/Gold models with SCD Type 2 pricing history, and publish one Certified Semantic Layer for both humans and AI.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Pointing executive dashboards and Text-to-SQL AI bots directly at live production Postgres tables, locking up Procurement screens and letting dashboards invent conflicting 'Total Savings' formulas.
- **Production Rule:** Sync Meridian Postgres tables nightly via CDC/ELT into an analytical warehouse, build Git-versioned `dbt` Bronze/Silver/Gold models with automated Write-Audit-Publish data tests and SCD Type 2 contract history, and expose ONE Certified Semantic Layer (`verified_spend_savings`) serving both CFO dashboards and AI Q&A.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold Meridian Global's `dbt/` analytics pipeline: define Bronze raw mirrors from Postgres, Silver cleaned models with `scd_type_2` vendor rate history and strict `not_null`/`unique`/`relationships` data contract tests, Gold `fct_verified_savings` mart, and a Semantic Layer definition for `verified_savings_cents` consumed by both Thin BI dashboards and our AI agent.
```

### Architecture / InfoSec Review Question

> Does our CFO executive dashboard query live production Postgres directly, and what stops Finance and Procurement from reporting two conflicting 'Verified Savings' numbers at the board meeting?

### Drop-In `AGENTS.md` Rule

- **S15-12:** Separate analytical reporting from production Postgres via ELT into tested `dbt` Bronze/Silver/Gold marts, preserve historical price changes with SCD Type 2, and serve both BI dashboards and AI copilots from one Certified Semantic Layer.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Never Point CFO Dashboards Or AI Bots At Live Production Postgres!

**Clara:** Welcome to Chapter Twelve, closing out Phase Two of our Meridian Global Capstone! Remember our CFO's Pilot Gate from Chapter One: prove 250,000 dollars in verified spend savings! Watch the trap teams hit right here: they point Looker or a Text-to-SQL bot straight at live production Postgres! One giant five-year rollup query slows Procurement's upload screen to a crawl AND invents its own private savings formula!

**Sam:** Hold Series Thirteen's mental model: A Municipal Water Treatment Plant Filtering Raw River Data Into One Metered Tap Serving BOTH Executive Dashboards AND AI Agents! Live Postgres stays fast for transactions; our warehouse handles analytics cleanly!

### Act 2: Meridian's Clean dbt Bronze -> Silver -> Gold Pipeline

**Sam:** Inside Meridian's `dbt/` repo folder, data moves through three disciplined stages! Stage One, Bronze: raw nightly Change-Data-Capture mirrors from Postgres and NetSuite, untouched so you can always replay history. Stage Two, Silver: standardized currencies, stripped test records, and deduplicated vendor IDs!

**Clara:** Before a single row reaches Stage Three Gold marts, `dbt test` runs automated Write-Audit-Publish checks! Zero null subsidiary IDs, zero duplicate invoice keys, zero broken vendor foreign keys, and exact cent-for-cent row-total reconciliation against Postgres! If one upstream NetSuite column shifts, the pipeline halts and alerts engineering BEFORE corrupting the CFO's morning chart!

### Act 3: SCD Type 2 History: Why Last Quarter's Rate Card Never Rewrites Today

**Clara:** Watch how Slowly Changing Dimension Type Two saves our audit credibility! Suppose Acme Logistics renegotiates a pallet rate from fifty dollars up to fifty-five dollars in July. If you simply overwrite fifty with fifty-five, re-running Q1 reports suddenly makes March look wrong! Our Silver `dim_rate_cards` table stamps `valid_from` and `valid_to` dates on every version so historical Q1 numbers NEVER shift!

**Sam:** Now when FP&A asks 'Did our July renegotiation actually save money versus last year's rate card?' one clean SQL query answers truthfully in two seconds!

### Act 4: One Certified Semantic Layer + Dynamic PII Masking In The Warehouse

**Sam:** Next, we define Meridian's core business metrics ONCE inside our Git-reviewed Semantic Layer, NEVER duplicated inside three different BI dashboards! `verified_savings_cents` counts ONLY cancelled auto-renewals confirmed by Procurement plus overcharge credits formally confirmed by Finance AP, never speculative AI guesses!

**Clara:** And we apply dynamic PII masking plus warehouse RBAC matching our Postgres boundaries! Analysts can trend total European vendor spend cleanly while Restricted supplier bank IBANs stay masked (`****8821`) and raw German subsidiary names stay scoped strictly to authorized roles!

### Act 5: Thin BI Executive View & Zero Warehouse FinOps Surprises

**Clara:** Our CFO executive view stays strictly Thin BI: charts render pre-computed Gold marts cleanly with zero secret business logic buried inside chart scripts! And on warehouse FinOps, we enable sixty-second auto-suspend, partition tables by invoice date, and cap monthly analytical compute well inside our pilot budget!

**Sam:** Look at what we just finished in Phase Two! Even BEFORE wiring a single AI agent, Meridian Global already has a rock-solid, secure, audited, multi-subsidiary Spend Platform delivering real value! Every single AI capability we add next sits cleanly on top of rock-solid security and exact financial truth!

### Act 6: Phase 2 Complete! Next Up: Phase 3, Guarded RAG, Verifiers, Blind Panels & Evals

**Clara:** Phase Two of our Meridian Global Capstone is complete! Normalized Postgres ledger, `FORCE RLS` walls, Okta SSO, async PDF mailroom, deterministic variance engine, and `dbt` Gold marts form an unbreakable foundation! Next up in Chapter Thirteen, kicking off Phase Three: wiring Meridian's Thin Regional ZDR AI Gateway, Permissioned RAG, Deterministic Claim Verifiers, Blind Legal Panels, and 5-Tier Eval CI!

**Sam:** Download Meridian's `dbt` Gold mart definitions and Semantic Layer YAML inside the Chapter Twelve study guide! See you in Phase Three!
