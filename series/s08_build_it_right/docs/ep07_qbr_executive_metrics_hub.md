# S08 Ep 07: Blueprint 07: Executive QBR Metrics Hub & Single Source of Truth

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Finance & Operations Blueprints)  
> **Mental Model:** The Airport Master Departure Board Fed By One Official Tower  
> **Target Runtime:** ~7.2 min

---

## 1. The Workplace Incident

Every Quarterly Business Review stalls for 25 minutes because Sales reports $14.2M ARR from Salesforce, Finance reports $13.6M from NetSuite, and Customer Success shows $13.9M in a slide deck. Clara and Sam architect a rock-solid Executive QBR Metrics Hub: read-only warehouse queries, one Git-versioned semantic metric contract, grain-safe fanout protection, daily freshness banners, BU-scoped row access, and automated reconciliation tests.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders point a new executive dashboard directly at the live production OLTP database, let each chart write its own ad-hoc SQL join (triggering fanout double-counting), and display stale data with zero freshness timestamps.
- **Production Rule:** Isolate the QBR Hub strictly onto a read-only analytics warehouse or replica, define every headline KPI (ARR, NRR, Churn, Pipeline) once inside Git-versioned SQL views with explicit grain assertions, surface live 'As Of' freshness badges per source, scope Business Unit visibility via server SSO roles, and run nightly reconciliation checks against Finance close totals.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Architect our Executive QBR Metrics Hub cleanly: connect strictly via a read-only warehouse role (zero queries against prod OLTP), create versioned canonical SQL metric views with explicit table grain and fanout unit tests, store currency in BIGINT cents and dates in UTC/fiscal calendar tables, enforce BU-level RBAC from SSO, and render a live freshness banner plus nightly Finance reconciliation alerts.
```

### Architecture / InfoSec Review Question

> Prove that an executive filtering a three-year QBR trend cannot slow down our live customer database, two charts cannot compute different ARR numbers, and regional managers only see their authorized Business Unit.

### Drop-In `AGENTS.md` Rule

- **S08-07:** Never point executive reporting dashboards at production OLTP or scatter duplicate KPI SQL across UI charts: query a read-only warehouse via one Git-versioned metric layer with explicit grain checks, freshness stamps, SSO BU scoping, and nightly Finance reconciliation.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Stopping The 25-Minute QBR Number Fight

**Clara:** Welcome to Episode Seven of Build It Right! Today we design one of the most politically visible apps inside any mid-size or enterprise company. An Executive QBR Metrics Hub that ends disagreeing dashboards for good.

**Sam:** Every single quarter our executive QBR loses twenty-five minutes on slide two! Sales pulls fourteen point two million ARR from Salesforce. Finance shows thirteen point six million from NetSuite. Customer Success pastes thirteen point nine million from a spreadsheet. The CEO finally asked RevOps to build ONE clean internal QBR web hub before next quarter!

**Clara:** Picture our mental model: The Airport Master Departure Board Fed By One Official Control Tower. You NEVER let every gate agent guess flight times on a whiteboard! Every screen across Terminal A, Terminal B, and the mobile app reads ONE official tower feed with a live 'Last Updated' timestamp!

### Act 2: Layer 1: V1 Scope Fence & Read-Only Warehouse Isolation

**Sam:** If I prompt an AI coding tool to build a QBR dashboard fast, it immediately connects straight to our live production Postgres database. Runs heavy three-year GROUP BY queries! What blows up first?

**Clara:** One VP clicking 'Compare 36 Months By Region' locks disk I/O and slows down real paying customers! Rule One of Blueprint Seven: the QBR Hub connects EXCLUSIVELY through a read-only analytics warehouse or dedicated read replica with strict statement timeouts of fifteen seconds!

**Sam:** And let us lock our V1 Scope Fence right in SPEC. md! In scope: eight executive KPIs across Revenue, Retention, Pipeline, and Margin, filterable by quarter and Business Unit, with CSV export and freshness stamps. Strictly OUT of scope for V1: freeform natural-language SQL generation, inline write-backs to Salesforce, or live second-by-second stock-ticker refreshes!

### Act 3: Layer 2: The Canonical Metric Layer & Grain-Safe SQL

**Clara:** Why did three smart teams report three different ARR numbers? Because the formula lived in three separate spreadsheets! Sales counted signed contracts before billing started. CS included one-time onboarding fees. Finance counted recognized recurring invoices only! Before writing one line of React, get the CFO and CRO to sign ONE two-page Metric Dictionary!

**Sam:** Then encode every single KPI ONCE inside Git-versioned warehouse tables or views like mart_qbr_monthly_arr! Every single tile, chart, and PDF export in the QBR Hub queries that ONE canonical view. Zero React components ever calculate ARR or Net Revenue Retention on the fly!

**Clara:** And guard every table's grain! If an accounts table has one row per customer and an invoices table has twelve rows per customer, a careless join inflates annual revenue by twelve times! Pre-aggregate each fact table to one clean grain (account plus fiscal month) BEFORE joining, store dollars as integer BIGINT cents. Map every date to ONE official company fiscal calendar table in UTC!

### Act 4: Layer 3: Freshness Stamps, Pre-Computed Snapshots & Speed

**Sam:** Nothing scares executives more than looking at numbers without knowing how old they are! Put an unmistakable Freshness Badge right in the top bar: 'Salesforce synced 06:00 UTC · NetSuite closed Q3 Final · Status Green. '

**Clara:** If the overnight Salesforce pipeline fails at 2 AM, NEVER silently display two-day-old numbers as if everything is fine! Flip that top banner to AMBER showing 'Salesforce sync delayed 14 hours, RevOps alerted' and page the data on-call channel immediately!

**Sam:** Pre-compute materialized summary tables right after the nightly sync completes! That way every executive filter tap loads in under two hundred milliseconds with zero live warehouse query storms. Even when forty VPs open the hub five minutes before the board call!

**Clara:** Lock closed fiscal quarters explicitly inside a period_close table! Once the CFO closes Q2 on July fifth, Q2 numbers freeze forever! Any retroactive adjustment posts cleanly into Q3 instead of silently rewriting last quarter's board deck!

### Act 5: Layer 4: Business Unit Row Scoping & Zero PII Exposure

**Clara:** Now inspect InfoSec and Privacy! Wire corporate Okta OIDC SSO with short-lived HttpOnly cookies. Derive each leader's authorized Business Units strictly on the backend from verified SSO groups, NEVER from a dropdown query string like ? bu=GLOBAL that anyone can edit in the URL bar!

**Sam:** And keep personal customer emails, phone numbers, and individual employee salary rows completely OUT of the QBR reporting tables! Executives need account names, contract tiers, and aggregated margins. Zero PII in the mart means zero accidental PII exports when someone downloads a QBR CSV!

**Clara:** When a VP exports a QBR CSV for an offline slide, stamp the top row with exact data freshness timestamp, Business Unit scope, and metric version ID! Even printed tables stay traceable back to the official tower.

### Act 6: Layer 5: Automated Reconciliation & Data Quality Contracts

**Clara:** How do we guarantee the QBR Hub NEVER drifts away from Finance's audited books? Four automated nightly data contracts! Test One asserts strict grain uniqueness on account_id plus month. Test Two blocks NULL currencies or negative recurring quantities. Test Three reconciles total QBR recognized revenue against NetSuite's General Ledger close table within one dollar! Test Four alerts if any upstream sync is older than twenty-four hours!

**Sam:** Build fresh nightly tables into a staging schema, run all four contract tests, and publish via ONE atomic swap! If Test Three catches a broken join, the swap aborts cleanly and executives keep seeing yesterday's verified numbers with an amber status notice!

**Sam:** Add a quiet Info icon next to every KPI tile! Clicking Net Revenue Retention pops open the exact plain-English formula, owner name, and SQL view name. Zero mystery calculations during live board questions!

### Act 7: AI Default Trap vs. Single-Source QBR Architecture

**Sam:** Notice how refreshingly simple this stack stays! One clean web app querying pre-built read-only warehouse marts, Git-versioned SQL views, SSO group scoping, and automated nightly reconciliation. Zero fragile custom streaming infrastructure needed!

**Clara:** And when executives later ask for an AI executive summary panel in V2, feed the LLM ONLY verified pre-computed rows from mart_qbr_monthly_arr. Verify every single dollar and percentage with a deterministic post-check before display!

### Act 8: Final Architecture Sign-Off: One Tower, Zero Number Fights

**Sam:** Read-only warehouse isolation, one signed Git-versioned metric layer, explicit grain checks, atomic nightly reconciliation, SSO Business Unit scoping, and crystal-clear freshness badges! One official control tower for every QBR.

**Clara:** Grab our Blueprint Seven study guide and drop-in SQL checklist! Next in Blueprint Eight, we tackle ultra-sensitive Tier 3 HR and Finance data: a Headcount and Compensation Band Planning Portal!
