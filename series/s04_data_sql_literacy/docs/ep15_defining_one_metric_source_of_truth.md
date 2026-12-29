# S04 Ep 15: Semantic Layers & Defining One Metric Source of Truth

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 4 · Governance, Metrics & Handoff)  
> **Mental Model:** One Official Dictionary Shared by Every Tool in the Building  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

After Finance, Sales, and Product each copy-paste slightly different 'Net Retention' SQL formulas into Looker, Tableau, and an internal React app, leadership spends three quarters arguing over three different churn rates before consolidating one governed metric layer.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders copy-paste business formulas (like Net Revenue, Active User, or Gross Margin) into five different React components, Python endpoints, and BI charts so one policy tweak breaks four out of five screens.
- **Production Rule:** Define each core business KPI ONCE in a shared SQL View or semantic layer (dbt/LookML/governed view) owned by a named business steward, and force every app screen, CSV export, and AI query to read that single definition.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Consolidate all repeated KPI formulas across our frontend, backend, and exports into one governed Postgres SQL View (or semantic layer query) documented in METRICS.md with a named owner, so every screen and export returns identical numbers.
```

### Architecture / InfoSec Review Question

> Where does the single authoritative formula for your core business KPIs live, and do your dashboard, API, and CSV export all pull from that exact same source?

### Drop-In `AGENTS.md` Rule

- **S04-15:** Never duplicate core business KPI formulas across multiple frontend components, API routes, or exports; centralize each official metric in one shared SQL View or semantic layer with a named business owner.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Three Dashboards, Three Different Net Retention Numbers

**Sam:** Welcome to Phase Four: Governance, Metrics, and Handoff. At one growing company, Finance computed Net Dollar Retention in Excel, Sales computed it in Tableau, and an internal AI app computed it inside a React page. All three showed different numbers!

**Sam:** Whenever Finance updated how mid-quarter upgrades counted, only one of those three places got updated. How do mature organizations keep every dashboard, internal app, and AI bot speaking the exact same math?

**Clara:** They put ONE official business dictionary in the middle and forbid individual screens from inventing their own formulas. In modern data teams, that shared dictionary is called a Semantic Layer.

### Act 2: What a Semantic Layer Actually Is (Without Vendor Buzzwords)

**Clara:** A Semantic Layer sounds expensive and academic, yet the idea is dead simple. It is a single version-controlled middle layer sitting above your database tables. It stores official business formulas in clean code: Net Revenue, Active Customer, and Gross Margin.

**Sam:** Oh! So when Data Engineering mentions dbt Semantic Layer, LookML, Cube, or Power BI Semantic Models, they just mean that shared dictionary!

**Clara:** Exactly! When Finance decides to exclude free sandbox trials from Active Customers, you edit ONE line inside the Semantic Layer. Instantly Tableau, Excel exports, your internal React app, and your AI chat assistant all update in lockstep everywhere.

### Act 3: The Lightweight Version Inside Your Own Internal App

**Sam:** Wait: if I am a solo Operations builder shipping one Postgres app for my department, I do not need a giant enterprise semantic platform on day one, right?

**Clara:** Never buy heavy tools early! Inside your own Postgres app, your Semantic Layer is simply a folder of clean, named SQL Views, like v_monthly_net_spend. Your dashboard page, weekly PDF report, CSV export, and API endpoint ALL query v_monthly_net_spend instead of recalculating totals inside React or Python.

**Sam:** Update one SQL View file, run one automated test, and all four places match penny-for-penny forever.

### Act 4: Why Every Official Metric Needs One Named Human Steward

**Clara:** Code alone cannot stop metric fights if nobody owns the business definition. Put ONE named human steward beside every core KPI in METRICS.md. Finance owns Revenue and Margin. Sales Ops owns Pipeline Coverage. People Ops owns Active Headcount.

**Sam:** And mark approved metrics with a green Certified badge in your UI so executives instantly tell the difference between an official Finance metric and an exploratory team chart! Everyone knows which numbers belong in board decks.

### Act 5: Why Semantic Layers Unlock Accurate AI Chat-With-Data

**Sam:** Wait: this also explains why raw text-to-SQL AI assistants hallucinate revenue numbers, right? Without a semantic layer, the LLM has to guess which status codes count as cancelled!

**Clara:** Spot on! Point your AI assistant strictly at your governed Semantic Layer or SQL Views instead of thirty messy raw tables. Accuracy jumps from fifty percent straight past ninety-five percent overnight. Executives finally get consistent answers whether they ask Slack, Looker, your internal app, or a quarterly board summary. One shared dictionary beats endless corporate metric arguments forever.

### Act 6: Your Single-Source Metric Consolidation Prompt

**Clara:** Run this cleanup pass before sharing your internal app across departments. Consolidate every repeated KPI calculation across our UI, API routes, and CSV exports into one governed Postgres SQL View. Document each official metric and its named business steward in METRICS.md.

**Sam:** One official dictionary shared by humans, charts, and AI across the entire company. Next in Episode Sixteen, we build Data Quality Contracts and automated freshness alerts so YOU know a pipeline broke at six AM before the CEO opens the dashboard at nine.
