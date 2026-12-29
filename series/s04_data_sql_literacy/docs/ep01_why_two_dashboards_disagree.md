# S04 Ep 01: Why Two Executive Dashboards Never Show the Same Number

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 1 · Operational Tables vs. Analytical Archives)  
> **Mental Model:** The National Archive & Shipping Manifests  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

At Monday's executive QBR, the Sales VP's dashboard reports $4.2 million in Q3 bookings while Finance's slide reports $3.7 million from the exact same company database. Neither team lied: they counted different timestamps, refund rules, and duplicate line items.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ask an AI coding agent to add a 'Revenue Dashboard' straight on top of live app tables without defining grain, timezone cutoffs, refunds, or cancelled statuses, creating instant metric drift against Finance.
- **Production Rule:** Before building any executive metric card, write a four-line Metric Card Definition inside METRICS.md locking down: exact source table, timestamp column + timezone, included/excluded statuses, and reconciliation match against Finance.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before writing any dashboard SQL, list the four hidden assumptions inside our 'Total Revenue' metric: exact table grain, date/timezone column, treatment of refunds and cancelled orders, and any join that could multiply row counts.
```

### Architecture / InfoSec Review Question

> Does your app's executive dashboard tie out penny-for-penny with Finance's source-of-truth definition, and where are the exact SQL rules documented?

### Drop-In `AGENTS.md` Rule

- **S04-01:** Never build a dashboard metric without documenting its source table, timestamp timezone, status filters, and grain in METRICS.md and verifying it reconciles against Finance's numbers.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Two Vice Presidents, One Database, Half a Million Apart

**Sam:** Welcome to Series Four: Data Modeling, SQL, and Analytics Literacy for Builders. Picture Monday morning's QBR. Slide four from Sales shows four point two million dollars in Q3 bookings. Slide seven from Finance shows three point seven million dollars from the EXACT same company database.

**Sam:** Instantly the whole meeting stalls for twenty-five minutes arguing over whose dashboard is broken. Nobody made up numbers. So how do two honest teams pull totals half a million dollars apart?

**Clara:** Welcome to the National Archive and Shipping Manifests. Every internal app you build becomes an executive reporting request within thirty days. Dashboards almost never break because of bad math. They disagree because of four silent definition mismatches.

### Act 2: The Four Silent Causes of Metric Drift

**Clara:** When two corporate dashboards disagree, check four culprits in sixty seconds. Culprit one: date and timezone. Sales counted contracts signed by midnight Pacific Time, while Finance counted invoices paid in UTC. Culprit two: status filters. Sales included pending renewals and ignored partial refunds.

**Sam:** And culprit three is the sneakiest bug AI coding agents write: joining an orders table to a three-line-item table and accidentally counting the order total three times!

**Clara:** Exact hit! Plus culprit four: data freshness. Your internal app queries live production rows from two seconds ago, while the company BI warehouse synced at three AM last night. Four tiny silent choices easily swing a total by half a million dollars.

### Act 3: Why Every Internal App Becomes a Reporting Source in 30 Days

**Sam:** You build a simple vendor approval tool just to save Ops time. Three weeks later, your VP says, 'Love this tool! Can you add a quick chart showing quarterly spend by region?'

**Clara:** If you tell your AI agent 'add a quarterly spend chart', the agent happily invents its own status filters, timezone cutoffs, and SQL joins without asking Finance. One Monday morning later, your beautiful app dashboard clashes publicly with the CFO's deck.

### Act 4: The Four-Line Metric Card Before Any SQL Runs

**Clara:** Stop metric drift before writing one line of SQL using a four-line Metric Card inside METRICS.md. Line one: exact source table and unit per row. Line two: exact timestamp column and timezone. Line three: explicit included and excluded statuses. Line four: Finance or BI contact who verified the match.

**Sam:** Even better: put a tiny info tooltip right beside every big number on the dashboard showing that exact definition and last-synced timestamp. Executives stop arguing instantly and trust the screen.

### Act 5: What You Will Master Across Series Four

**Clara:** Across eighteen crisp episodes, we turn you into a fluent corporate data builder without turning you into a full-time analyst. We decode operational tables versus warehouses, table grain, and reading AI SQL in sixty seconds. Then we tackle join fan-out traps, dirty corporate CSV imports, hybrid vector search, and PII masking.

**Sam:** You do not need to memorize complex SQL syntax from scratch. You just need sharp eyes to audit what your AI coding agent wrote before a VP puts it on a board slide.

### Act 6: Your First Metric Audit Prompt

**Clara:** Use this prompt before adding any KPI card to an internal app. Before generating dashboard SQL, write a four-line Metric Card in METRICS.md listing exact source table, row grain, timestamp timezone, and status exclusions. Flag any hidden assumption that could drift from Finance's official numbers.

**Sam:** Define the metric first, chart second, and eliminate Monday QBR math battles for good. Next in Episode Two, we unpack why your live app database and your company's data warehouse are two totally different buildings.
