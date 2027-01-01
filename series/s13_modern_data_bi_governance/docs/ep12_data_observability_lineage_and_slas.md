# S13 Ep 12: Data Observability, Column Lineage & Executive Freshness SLAs

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 4 · BI Governance, Security & Observability)  
> **Mental Model:** Municipal Water Pressure Sensors Detecting Leaks Miles Before Any Tap Runs Dry  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Your CEO discovers at 8:30 AM that yesterday's European orders never loaded, and the data team spends four frantic hours tracing twelve upstream tables to find out why. Clara and Sam cover the 5 Pillars of Data Observability, column-level lineage, and clear executive SLAs.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Finding out about missing rows, silent zero-value columns, or stalled overnight runs only when an executive screenshots a broken chart in `#general` Slack.
- **Production Rule:** Monitor the 5 Pillars of Data Observability (Freshness, Volume, Distribution, Schema, Lineage) on Tier-1 tables, wire automated column-level lineage from raw source to BI tile, and publish explicit Tier-1/2/3 Freshness SLAs (e.g., Finance Close ready by 7:00 AM PT, 99.5% on-time) with incident status banners inside BI.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Set up lightweight Data Observability for our Tier-1 executive tables: monitor the 5 pillars (freshness SLA, daily row-volume anomaly band, null-rate distribution shift, upstream schema change, and dbt/BI column lineage), route alerts to Slack with blast-radius impact lists, and publish an explicit Tier-1/2/3 SLA table.
```

### Architecture / InfoSec Review Question

> When an overnight ingestion pipeline drops 60 percent of EMEA orders, does Data Ops know within 15 minutes. or do executives make pricing decisions on half-loaded numbers until noon?

### Drop-In `AGENTS.md` Rule

- **S13-12:** Instrument Tier-1 analytical tables across all 5 Data Observability pillars (Freshness, Volume, Distribution, Schema, Lineage) with explicit delivery SLAs and automated BI staleness banners.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Never Let The CEO Be Your Data Monitoring System

**Clara:** Welcome to Episode Twelve! There is one golden rule of executive credibility in analytics: NEVER let your CEO be your monitoring system! If the CFO screenshots a chart at eight-thirty AM asking 'Why did European revenue drop sixty percent yesterday?', you already lost the room. even if you fix it by lunch!

**Sam:** Think back to our Municipal Water Plant! Engineers do not wait for citizens to call complaining the shower stopped! Automated pressure and clarity sensors along every main pipe fire alarms miles upstream BEFORE a single kitchen tap runs dry! In modern data stacks, those sensors are the Five Pillars of Data Observability!

### Act 2: The 5 Pillars Of Data Observability In Plain English

**Clara:** Every great observability tool. whether open-source Elementary on dbt or enterprise Monte Carlo. watches the exact same Five Pillars! One: Freshness. did the table update on schedule? Two: Volume. did fifty thousand expected daily orders suddenly drop to twelve thousand? Three: Distribution. did `discount_pct` suddenly jump to ninety percent nulls? Four: Schema. did a column disappear or change type? Five: Lineage. WHICH exact executive charts just broke downstream?

**Sam:** Look why Volume and Distribution matter so much! A Stripe sync job can exit with status `200 OK` and zero errors while silently skipping Europe due to a pagination glitch! Volume anomaly detection catches that sixty-percent drop in fifteen minutes automatically!

### Act 3: Column-Level Lineage: Cutting Root-Cause Time From 4 Hours To 4 Minutes

**Sam:** Table-level lineage shows which tables connect, yet Column-Level Lineage is the true time machine! Click `net_arr` on Board Looker Tile Three and trace backward column by column straight to `stripe. charges. amount_captured`! When something breaks at six AM, on-call traces root cause in four minutes instead of reading twenty SQL files!

**Clara:** Better yet, run column lineage INSIDE Pull Requests! Before an analyst edits `stg_charges`, GitHub posts an automated Impact Summary listing the exact four BI charts and two Reverse ETL syncs downstream!

### Act 4: Tiered Executive Freshness SLAs (Not Everything Needs Real-Time!)

**Clara:** Without explicit tiers, every stakeholder demands 'real-time streaming' and triples your cloud bill! Publish a crisp three-tier Data SLA! Tier One covers your fifteen Certified board and finance tables: refreshed by seven AM daily, 99.5 percent on-time, paging on-call on failure! Tier Two covers operational CRM syncs every two hours with Slack alerts! Tier Three is exploratory ad-hoc. best effort, zero pages!

**Sam:** And wire Tier-One incident alerts directly to an automatic amber banner at the top of affected Looker or Tableau views: 'EMEA Stripe sync delayed. ETA 8:15 AM'! One honest banner prevents forty frantic Slack DMs!

### Act 5: Lightweight Start: Zero-Budget Observability In One Afternoon

**Sam:** Do not wait six months for an 80,000-dollar observability contract! In one afternoon, turn on native `dbt source freshness`, add open-source Elementary anomaly tests on your top ten Gold tables, and route failures to `#data-alerts`! Upgrade to full commercial observability once your warehouse crosses two hundred active models!

**Clara:** Share a tiny monthly Data Reliability Scorecard with leadership showing 99.7 percent on-time delivery! Visible reliability turns data from a complaint magnet into trusted infrastructure!

### Act 6: Takeaway: Watch 5 Pillars, Trace Column Lineage, Publish Tiered SLAs

**Clara:** Lock in Episode Twelve! Monitor all five pillars on Tier-One tables and trace column lineage inside every Pull Request! Publish tiered SLAs with automated BI status banners so your team stays credible every morning! Coming up next in Series Thirteen: Streaming vs. Batch, Experimentation & A/B Tests, AI-Ready Data Lakes, and our Data Platform Capstone!

**Sam:** Grab our 5-Pillar Observability Checklist and 3-Tier Data SLA template inside the Episode Twelve study guide!
