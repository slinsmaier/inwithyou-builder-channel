# S13 Ep 04: dbt & Medallion Layers In Plain English (Bronze -> Silver -> Gold)

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 2 · Transformation, Testing & Data Contracts)  
> **Mental Model:** Three-Stage Water Filtration Plant (Coarse Screen -> Sand Filter -> Certified Bottling)  
> **Target Runtime:** ~6.7 min

---

## 1. The Workplace Incident

Every modern job posting mentions dbt and Bronze-Silver-Gold medallion layers, yet non-engineers rarely hear what dbt actually does without jargon. Clara and Sam explain how dbt brings Git version control, dependency graphs, and clean 3-stage filtration to corporate SQL.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Piling 400-line nested SQL spaghetti directly inside BI tool custom queries with zero version control, zero lineage, and no separation between raw cleanup and executive reporting.
- **Production Rule:** Structure all warehouse SQL inside dbt across three explicit layers. Staging (`stg_` / Bronze cleanup), Core (`int_` / Silver joined business entities), and Marts (`mart_` / Gold executive tables). versioned in Git with automatic DAG dependency execution.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Refactor our messy 300-line reporting SQL query into clean dbt medallion layers: (1) `stg_` staging models renaming columns, casting UTC timestamps, and stripping test accounts, (2) `int_` / core entity tables joining CRM + billing cleanly at explicit grain, and (3) `mart_` Gold tables ready for BI and AI agents with documented YAML descriptions.
```

### Architecture / InfoSec Review Question

> When someone changes how we classify refunded subscriptions, can we trace every downstream dashboard impacted via a lineage graph and review that SQL diff in a Git Pull Request before it hits production?

### Drop-In `AGENTS.md` Rule

- **S13-04:** Organize all analytical SQL into version-controlled dbt Staging, Core, and Mart layers so every cleanup, join, and executive metric has explicit grain, Git code review, and end-to-end lineage.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: What On Earth Is dbt? (Software Engineering Discipline For SQL)

**Clara:** Welcome to Episode Four! If you sit near any data team, you hear three letters nonstop: d-b-t, short for data build tool! Strip away the hype. dbt does NOT move data between clouds and does NOT replace your warehouse! dbt simply lets teams write modular SQL transformations inside Git, test them automatically, and run them in the exact right order inside your warehouse!

**Sam:** Think back to our Municipal Water Plant! Raw ingestion fills the intake reservoir. dbt IS the three-stage filtration plant turning cloudy raw SaaS exports into crystal-clear certified tables! You will hear data teams call those three stages Bronze, Silver, and Gold. or in dbt vocabulary, Staging, Core, and Marts!

### Act 2: Stage 1. Bronze / Staging (`stg_`): Coarse Screening & Naming Hygiene

**Clara:** Stage One is Staging. your coarse intake screen! Each raw table gets ONE clean `stg_` model! No heavy joins happen here! Staging renames ugly vendor fields like `sf_acct_amt_c` into clean `amount_cents` and converts every timestamp to UTC. It casts text prices to numbers and strips demo test accounts!

**Sam:** Watch the shield effect! Remember Episode Three's Friday Salesforce rename? Fix the new column name in ONE `stg_salesforce_deals. sql` file, and every single downstream Silver and Gold table keeps running without touching twenty dashboards!

### Act 3: Stage 2 & 3. Silver (Core Entities) & Gold (Executive Marts)

**Sam:** Stage Two is Silver. your Core Business Entities! Here you cleanly join Salesforce accounts with Stripe subscriptions and product usage into canonical company nouns: `dim_customers`, `fct_invoices`, and `fct_support_tickets`! Every table declares ONE crystal-clear grain, like 'exactly one row per invoice line item'!

**Clara:** Stage Three is Gold. your Certified Executive Marts! Pre-aggregated, lightning-fast tables like `mart_monthly_arr` and `mart_sales_funnel` designed specifically for BI dashboards and AI copilots! Lock warehouse permissions so Looker, Tableau, and AI agents can ONLY read Gold Marts. never raw or half-filtered tables!

### Act 4: The Secret Superpower: Automatic Lineage DAG & Git Code Reviews

**Clara:** Because dbt models link together using `ref('fct_invoices')` instead of hardcoded table names, dbt builds a live visual Lineage Graph automatically! Before an analyst edits how refunds get counted, one click shows all fourteen downstream dashboards affected! And because every edit goes through a Git Pull Request, Finance signs off on the exact SQL diff BEFORE production changes!

**Sam:** Better yet, dbt auto-generates a searchable data dictionary website straight from your YAML descriptions. so new PMs and analysts stop DMing ten people asking what `col_4b` means!

### Act 5: Views vs. Tables vs. Incremental Models (Keeping Warehouse Bills Tiny)

**Sam:** Inside dbt, one tiny config line controls your warehouse bill: materialization! Keep light Staging models as SQL Views. zero storage, instant run! Materialize Gold executive marts as physical Tables so Looker loads in one second! And for massive event tables over ten million rows, flip to Incremental mode so dbt only processes yesterday's new rows!

**Clara:** That single incremental flip routinely slashes corporate Snowflake and BigQuery bills by seventy percent overnight while cutting morning refresh times from forty minutes to ninety seconds! Document each model grain right at the top of its YAML file so every analyst knows instantly whether one row equals an order, an invoice, or a customer!

### Act 6: Takeaway: Clean Once In Staging, Join In Silver, Serve From Gold

**Clara:** Lock in Episode Four! Clean messy vendor quirks once in Staging, build shared business nouns in Silver, and restrict every dashboard and AI copilot strictly to certified Gold Marts! Next up in Episode Five: Data Contracts and automated dbt tests that catch bad data BEFORE the CFO opens Looker!

**Sam:** Grab our Staging-Silver-Gold folder blueprint and AI refactoring prompt inside the Episode Four study guide!
