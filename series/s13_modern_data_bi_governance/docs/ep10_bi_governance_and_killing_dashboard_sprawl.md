# S13 Ep 10: Killing Dashboard Sprawl: Certify, Deprecate & Archive 400 Zombie Charts

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 4 · BI Governance, Security & Observability)  
> **Mental Model:** Well-Curated Public Library With Certified Reference Shelves And Auto-Archived Study Notes  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Search 'Revenue' in your company's BI tool and 47 dashboards pop up. `Revenue_v2`, `Revenue_FINAL_Dave`, `Q3_Board_Copy`. and 44 of them are broken or stale. Clara and Sam lay out a 3-tier BI governance system that prunes zombie charts automatically without slowing self-serve exploration.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Giving every employee publish rights into one flat company BI folder with zero certification badges, zero owners, and zero expiration. causing 47 conflicting 'Revenue' charts and massive warehouse compute waste from scheduled zombie refreshes.
- **Production Rule:** Separate BI into 3 explicit tiers (Certified Executive with owner + SLA + Git review, Team Operational, and Personal Sandbox auto-archived after 90 days of zero views), turn off scheduled refreshes on unread dashboards, and require every Certified chart to display owner, definition link, and last-verified timestamp.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build a BI Governance cleanup plan for our Looker/Tableau/Metabase workspace: query BI usage logs to identify every dashboard with zero human views in 90 days, calculate wasted warehouse query spend from zombie schedules, split surviving assets into Certified vs. Team vs. Sandbox folders, and enforce an automated 90-day sunset notice.
```

### Architecture / InfoSec Review Question

> When an executive searches 'Gross Margin' in our BI portal, can they accidentally open an abandoned intern draft from 2024 and paste broken numbers into a board deck?

### Drop-In `AGENTS.md` Rule

- **S13-10:** Structure BI workspaces into Certified, Team, and Sandbox tiers, disable scheduled refreshes on zero-view charts, and auto-archive unviewed personal dashboards after 90 days.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 47-Revenue-Dashboard Search Result

**Clara:** Welcome to Episode Ten! Try this painful test on Monday morning: type 'Revenue' into your company's BI search bar. Forty-seven dashboards pop up! `Revenue_Final`, `Revenue_Q2_Copy`, `Dave_Test_ARR_NEW`! Eighty percent have had zero human views in ninety days, yet half still run expensive hourly warehouse queries burning thousands of dollars a month!

**Sam:** Hold this mental model: A Well-Curated Public Library With Locked Certified Reference Shelves And Auto-Cleared Study Tables! You want everyone exploring freely at study tables, without letting random sticky notes get mixed onto the official reference shelf!

### Act 2: The 3-Shelf BI System: Certified, Team Ops & Auto-Expiring Sandbox

**Clara:** Divide every BI workspace into exactly three shelves! Shelf One is Certified Executive. strictly fifteen to twenty-five official company dashboards backed by tested Gold marts, a named human owner, and a green Verified badge! Shelf Two is Team Operational for department workflows! Shelf Three is Personal Sandbox. open to everyone, clearly badged 'Draft Only,' and automatically archived after ninety days of zero views!

**Sam:** And configure BI search defaults to hide Personal Sandbox drafts unless a user checks 'Include Drafts'! Now typing 'Revenue' surfaces ONE green-badged Certified Revenue Hub right at the top!

### Act 3: The 4-Field Certified Dashboard Passport

**Sam:** Every Certified dashboard earns its badge with a tiny four-line header passport: named human owner, link to the official metric definition, live data-freshness timestamp, and quarterly audit date! If an owner leaves the company and nobody adopts the chart within thirty days, the badge turns amber automatically!

**Clara:** Never list 'Data Team' as an anonymous owner! Real accountability happens when one named business partner and one analytics owner co-sign each board chart! Review those twenty Certified boards together once a quarter so executive priorities stay sharp and dead KPIs retire gracefully!

### Act 4: Turning Off Zombie Scheduled Refreshes (Instant 40% Warehouse Savings)

**Clara:** Want an instant forty-percent warehouse cost reduction this Friday? Pull BI usage logs and find every scheduled hourly dashboard refresh or automated Slack PDF digest with zero clicks in the last thirty days! Pause those zombie schedules automatically and send the creator a polite note: 'Click Keep if you still use this, otherwise it archives cleanly next week!'

**Sam:** Move unused charts into a hidden `Archive` folder instead of hard-deleting on day one! If one VP actually needed that quarterly chart on day ninety-five, you restore it in ten seconds. zero panic, zero angry emails! Track total monthly compute saved from paused schedules and share that win with Finance!

### Act 5: Design For Decisions, Not Vanity Cockpit Walls

**Sam:** One final BI craft rule: reject forty-chart airplane-cockpit walls! Every Certified dashboard should answer ONE clear weekly decision with at most six numbers above the fold! Show Actual versus Target clearly, and link down to row-level tables when metrics turn red!

**Clara:** Pruning four hundred noisy charts down to twenty sharp certified views boosts both human executive clarity and AI assistant retrieval signal overnight! Schedule one thirty-minute quarterly BI spring cleaning with department leads to retire stale campaign boards and promote new high-value analyses! Lean workspaces stay fast, cheap, and easy to search!

### Act 6: Takeaway: 3 Shelves, Named Owners, Auto-Archive At 90 Days

**Clara:** Lock in Episode Ten! Protect your Certified Reference Shelf fiercely, let teams explore freely in an auto-expiring Sandbox, and pause zombie refresh schedules at thirty days! Next up in Episode Eleven: Warehouse RBAC, Dynamic PII Masking, and Column-Level Security for HR and Finance data!

**Sam:** Grab our 90-Day Zombie Cleanup Script prompt and Certified Passport checklist inside the Episode Ten study guide!
