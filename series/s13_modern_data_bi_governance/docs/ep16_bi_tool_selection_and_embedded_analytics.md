# S13 Ep 16: Picking BI Tools & Embedded Analytics Without Vendor Lock-In

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 5 · Streaming, Experiments, AI Data & FinOps)  
> **Mental Model:** Swappable Kitchen Faucets Connected To Standard Plumbing Pipes Behind The Wall  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Companies spend $250,000 migrating off a legacy BI tool only because five years of business logic were trapped inside proprietary chart formulas instead of dbt. Clara and Sam decode Looker, Tableau, Power BI, Metabase, and customer-facing Embedded BI.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Writing complex revenue transformations, joins, and currency conversions inside proprietary Tableau calculated fields or Power BI DAX scripts. trapping the company in an expensive 12-month migration if BI pricing jumps.
- **Production Rule:** Keep every BI tool razor-thin: push 95% of transforms and business logic upstream into open SQL/dbt models and your Semantic Layer, pick BI strictly on org ecosystem fit (Power BI for M365, Looker for Git-governed teams, Metabase/Evidence for lean builders), and enforce tenant RLS strictly on any customer-facing Embedded BI.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Evaluate our BI tool choice and lock-in risk: audit how much business SQL or calculated-field logic currently lives inside our BI tool versus upstream dbt models, recommend a thin-BI fit for our company stack, and design tenant-isolated token signing if we embed charts inside our customer app.
```

### Architecture / InfoSec Review Question

> If we embed analytics dashboards inside our customer portal, how do we enforce server-signed tenant filters so Customer A can never tamper with URL query strings to view Customer B's charts?

### Drop-In `AGENTS.md` Rule

- **S13-16:** Keep BI tools strictly as thin presentation faucets over open dbt Gold marts; never bury core business logic in proprietary chart formulas, and enforce server-signed tenant RLS on every embedded chart.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $250K BI Migration Trap: Logic Trapped Inside Proprietary Charts

**Clara:** Welcome to Episode Sixteen! Ever wonder why BI vendors double renewal prices and customers still grudgingly pay? Because over five years, analysts buried hundreds of complex revenue joins, currency conversions, and custom formulas INSIDE proprietary Tableau workbooks or Power BI DAX scripts! Switching tools means rebuilding the entire company brain from scratch!

**Sam:** Hold this mental model: Swappable Kitchen Faucets Connected To Standard Plumbing Pipes Behind The Wall! When ninety-five percent of your transformations live in open SQL inside dbt and your Semantic Layer, your BI tool becomes a thin, swappable chrome faucet!

### Act 2: The Honest 4-Tool Landscape (No Vendor Hype)

**Clara:** Let us cut through sales brochures across the four main BI lanes! Running Microsoft 365, Teams, and heavy Excel Finance workflows? Power BI wins easily on seat pricing and native Office fit! Want strict Git version control and centralized metric governance? Looker or Omni shine! Need bespoke visual storytelling for external analysts? Tableau excels! Lean builder team wanting fast SQL dashboards live in one afternoon? Metabase or code-first Evidence beats everything on speed and cost!

**Sam:** Avoid the worst enterprise disease: paying for Looker AND Tableau AND Power BI simultaneously! Pick ONE primary company faucet so training, SSO permissions, and certified links stay unified!

### Act 3: The Thin-BI Rule: Zero Complex Math Inside Chart Layers

**Sam:** Enforce one crisp rule in code reviews: your BI tool handles filtering, sorting, chart colors, and drill-downs. NEVER multi-table joins or core revenue business logic! Keep all plumbing inside open dbt models so you keep negotiating power at every renewal!

**Clara:** Bonus payoff: logic trapped inside Tableau CANNOT be reused by Reverse ETL, Python notebooks, or AI agents! Logic living in dbt Gold marts powers every single consumer equally!

### Act 4: Customer-Facing Embedded Analytics: Security & Tenant Isolation

**Clara:** Planning to embed analytics charts INSIDE your customer-facing SaaS portal? Watch out for one deadly mistake: NEVER pass `?customer_id=402` in a plain iframe URL! Any customer will change `402` to `403` and view a competitor's live metrics! Always mint a short-lived server-signed JWT locking `tenant_id` cryptographically from your verified session. and back it with warehouse Row-Level Security!

**Sam:** Need just three pre-computed summary cards inside your customer portal? Query a fast Postgres table and render native React charts! It feels ten times snappier and costs ninety percent less than embedded BI seats! Document your top ten executive dashboard queries right inside your dbt repo so any analyst can reproduce key charts in plain SQL during vendor reviews!

### Act 5: Negotiating BI Seat Tiers Without Overpaying For Viewers

**Sam:** Before signing any annual BI contract, audit Creator versus Viewer seats! Ninety percent of employees ONLY view charts or filter dates. never pay expensive Creator licenses for passive viewers! Automate a sixty-day seat-reclamation script that downgrades inactive Creators automatically!

**Clara:** When your plumbing is portable open SQL in dbt, vendors know you can walk cleanly. and suddenly renewal discounts appear like magic! Before signing any multi-year analytics renewal, run a quick portability drill exporting two core charts straight from your dbt Gold marts! Knowing you can move cleanly protects your budget every year! Pair that drill with an annual seat audit so pricing surprises never catch Finance off guard!

### Act 6: Takeaway: Thick dbt Plumbing, Thin Swappable BI Faucet

**Clara:** Lock in Episode Sixteen! Keep ninety-five percent of business logic in open dbt plumbing, treat BI as a thin swappable faucet, and sign every customer-embedded chart cryptographically on the server! Next up in Episode Seventeen: Warehouse FinOps and stopping runaway cloud data bills cold!

**Sam:** Grab our BI Vendor Evaluation Rubric and Embedded Security Checklist inside the Episode Sixteen study guide!
