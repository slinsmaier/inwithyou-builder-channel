# S13 Ep 01: Why Finance's Dashboard & Sales's Dashboard Never Match

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 1 · Metric Drift & Modern Data Foundations)  
> **Mental Model:** Municipal Water Plant Supplying Every Tap From One Filtered Main Line  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Every Monday QBR starts with twenty wasted minutes arguing over why Finance shows $14.2M ARR in Tableau while Sales shows $15.1M in Salesforce. Clara and Sam launch Series 13 by tracing metric drift to shadow SQL formulas and introducing our Municipal Water Plant mental model.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Letting every BI tool, spreadsheet, and AI text-to-SQL bot write its own ad-hoc SQL definition of ARR, Churn, and Active Users directly against raw operational tables.
- **Production Rule:** Separate raw ingestion from certified metrics: transform raw tables once inside version-controlled dbt models, codify core KPIs inside a single Semantic Layer, and force every dashboard and AI analyst to query certified marts only.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our BI and reporting queries for metric drift: list every place ARR, Gross Margin, or Active Users is calculated differently across SQL views, BI charts, or AI prompts, and propose a single certified warehouse model plus metric definition file so every surface returns the exact same dollar figure.
```

### Architecture / InfoSec Review Question

> When an executive asks our AI copilot and our board Looker dashboard for Q4 ARR, what guarantees both pull from the exact same versioned SQL definition rather than diverging by 6 percent?

### Drop-In `AGENTS.md` Rule

- **S13-01:** Never embed business-critical KPI formulas inside individual dashboard tiles or LLM system prompts; define every official metric once in version-controlled warehouse models and a Semantic Layer.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Monday QBR Meltdown: $14.2M vs. $15.1M On The Same Screen

**Clara:** Welcome to Series Thirteen: Modern Data Platforms, dbt, Warehouses, and BI Governance! Every corporate builder eventually hits the exact same Monday morning wall. Finance opens a board slide showing 14.2 million dollars in ARR. Two minutes later, the VP of Sales shares a Salesforce chart showing 15.1 million!

**Sam:** The whole room goes into deep freeze! Instead of debating strategy, twelve executives burn forty minutes arguing over who pulled the 'real' numbers! Nobody trusts the data, and by Wednesday everyone goes back to exporting CSV files into personal spreadsheets!

**Clara:** For all eighteen episodes of Series Thirteen, hold one physical mental model: A Municipal Water Treatment Plant and Metered Distribution Network! Raw rivers flow into one central filtration plant, pass strict chemical tests, and reach every kitchen tap clean and identical! Nobody asks each apartment tenant to boil raw river water on their own stove!

### Act 2: Anatomy Of Metric Drift: Why Smart Teams Still Get Different Answers

**Sam:** Here is the shock: usually neither team made a math typo! Sales counted contracts on the signature date and included one-time onboarding fees. Finance counted revenue on the live billing start date and stripped out free trial credits! Both formulas lived hidden inside separate BI dashboards that nobody reviewed together!

**Clara:** Now add an AI text-to-SQL chatbot pointing directly at raw database tables! Every time a VP asks 'What was last month's ARR?', the LLM invents a brand-new third SQL formula on the fly! AI acts as a chaos multiplier whenever your underlying data layer lacks certified definitions!

### Act 3: The Five Stations Of The Modern Data Water Plant

**Clara:** Every clean corporate data platform moves data through four simple stations! Station One: source apps like Salesforce, Stripe, and Postgres! Station Two: automated ELT pipes copy raw tables untouched into a cloud Warehouse! Station Three: version-controlled dbt SQL models clean, join, and test the data! Station Four: one Semantic Layer serves identical certified metrics to Looker, Tableau, Excel, and AI agents!

**Sam:** Notice what happens when you fix logic ONCE at Station Three and Four! Finance, Sales, Operations, and your AI copilot all drink from the exact same filtered pipe! Zero duplicate formulas, zero 900,000-dollar mystery gaps!

### Act 4: The Three Questions That Diagnose Any Broken BI Stack In 5 Minutes

**Sam:** Run a five-minute audit on your own company's analytics this week! Ask four plain questions! One: where does our official ARR formula live in Git? Two: who reviews a Pull Request before someone edits that formula? Three: do automated tests check for nulls and duplicates before executives wake up? Four: are BI tools and AI agents blocked from querying raw messy tables?

**Clara:** Does any answer sound like 'it lives in a Tableau workbook on Dave's laptop'? You just found the exact root cause of every conflicting board slide!

### Act 5: How Non-Technical Builders Trigger A Metric Alignment Sprint

**Clara:** You do not need a VP of Data to stop metric drift this quarter! Write a one-page KPI Charter for your top three numbers: ARR, Churn, and Active Accounts. List exactly what goes in, what stays out, and ONE human approver! Put Finance and Sales in one room for thirty minutes to sign that sheet BEFORE anyone opens a BI tool!

**Sam:** Once Finance and Sales sign that single page, hand it to your analytics team or AI coding agent to lock into Git! Every future debate ends in five seconds by pointing straight to the signed charter!

### Act 6: Takeaway: Filter Once At The Plant, Serve Every Tap Equally

**Clara:** Lock in Episode One! Never let dashboards or AI prompts invent private revenue math on raw tables! Filter once at the central plant so every executive tap pours the exact same certified number! Next up in Episode Two: Postgres versus Cloud Warehouses versus Iceberg Lakehouses. knowing exactly when one database stops being enough!

**Sam:** Grab the Metric Drift Audit Worksheet inside the Episode One study guide, and see you in Episode Two!
