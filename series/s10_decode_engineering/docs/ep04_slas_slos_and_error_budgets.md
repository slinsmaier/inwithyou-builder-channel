# S10 Ep 04: SLAs, SLOs, 99.9% Uptime & Error Budgets in Plain English

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** The Airline On-Time Promise, Target & Weather Buffer  
> **Target Runtime:** ~12.0 min

---

## 1. The Workplace Incident

A business VP demands '100% uptime' for an internal reporting app, unknowingly triggering a $240,000 multi-region active-active architecture quote when 99.5% uptime costs $800/month and covers business needs completely. Clara decodes SLIs, SLOs, SLAs, the real exponential cost of every extra nine, and how Error Budgets resolve feature-speed vs. stability tension.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Stakeholders write '99.999% or 100% uptime required' into RFPs and internal specs by reflex, accidentally forcing 10x multi-region cloud costs and freezing feature velocity for an app employees only use 9-to-5 weekdays.
- **Production Rule:** Match every app's Service Level Objective (SLO) to true business downtime tolerance (99% = 7.2h/mo, 99.5% = 3.6h/mo, 99.9% = 43m/mo, 99.99% = 4m/mo), keep internal SLOs tighter than contractual customer SLAs, and use Error Budgets to balance new launches against stability sprints.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before designing multi-region active-active high availability, calculate our app's true business-hours downtime tolerance, define three clear SLIs (availability, p95 latency, freshness), set a right-sized SLO (99.0%, 99.5%, or 99.9%) with concrete monthly downtime minutes, and compare single-region vs. multi-region cost.
```

### Architecture / InfoSec Review Question

> What exact monthly downtime budget is acceptable for this app's real business hours, and what concrete architectural cost are we paying for every extra nine?

### Drop-In `AGENTS.md` Rule

- **S10-04:** Never demand '100% uptime' or multi-region active-active redundancy by default; define explicit SLIs, right-sized SLOs matched to real business hours and revenue impact, and an Error Budget policy.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Innocent Sentence That Turned An $800 App Into A $240,000 Quote

**Clara:** Welcome back to Decode Engineering, Episode Four! Today we decode four terms that pop up in every enterprise software contract, outage call, and quarterly roadmap negotiation: SLIs, SLOs, SLAs, and Error Budgets.

**Sam:** Confession time! Two years ago I filled out an intake form for an internal quarterly planning portal used by ninety Finance managers nine-to-five on weekdays. Box nine asked: 'Required Uptime?' Without blinking, I typed '99.99% or 100%, it should never go down!' Three days later, Cloud Architecture came back quoting two hundred forty thousand dollars a year for multi-region active-active failover!

**Clara:** You are NOT alone, Sam; almost every business leader writes '100%' the first time! Picture an airline running flights between New York and Chicago. Promising literally zero delays across all storms requires keeping ten spare jets and thirty idle pilots fueled at every gate! Instead, smart operators separate three exact numbers.

### Act 2: SLI vs. SLO vs. SLA In 45 Seconds Flat

**Sam:** Give every executive in the room a dead-simple cheat sheet separating SLI, SLO. And SLA so we never mix them up in front of Legal or Engineering!

**Clara:** One: SLI stands for Service Level INDICATOR, the physical gauge on the dashboard! For example: 'Percentage of HTTP requests returning fast non-500 responses this month.' Two: SLO stands for Service Level OBJECTIVE, our internal engineering target for that gauge, like '99.9%'. Three: SLA stands for Service Level AGREEMENT, the legally binding contract with customers carrying financial penalty credits if we drop below, say, '99.5%'!

**Sam:** Aha! That is why Engineering sets an internal SLO of 99.9% when Legal promises customers an SLA of 99.5%! That gap gives Engineering an early warning buffer to fix flaky components LONG before the company owes contractual refunds!

### Act 3: The Exact Downtime Math Behind 'The Nines' (And Why Each Nine Costs 10x)

**Clara:** Never talk in abstract percentages; translate every nine straight into monthly downtime minutes! Ninety-nine point zero percent allows seven point two hours of downtime per month. Ninety-nine point five percent allows three point six hours. Ninety-nine point nine percent, called Three Nines, allows just forty-three minutes a month!

**Sam:** And jumping just ONE notch from Three Nines to Four Nines, ninety-nine point nine nine percent. Shrinks allowed downtime from forty-three minutes down to FOUR POINT THREE minutes a month! That means zero human can even wake up, read an alert, and click restart in time; EVERYTHING must auto-failover across multiple geographic cloud regions!

**Clara:** Each extra nine roughly doubles to ten-times your engineering and cloud bill! An internal expense tool or analytics hub runs weekdays nine-to-five. It shines at ninety-nine point five percent on a clean single-region managed stack for under a grand a month. Save Four Nines strictly for live payment checkout or hospital life-safety systems!

### Act 4: Error Budgets: Turning Speed vs. Stability Fights Into Clean Math

**Sam:** Now decode the coolest concept in modern engineering leadership: the Error Budget! Why on earth would a company WANT a budget for errors?

**Clara:** Inside every company, Product wants to ship bold new features fast, while Operations wants zero crashes so they push back on every deploy. An Error Budget turns that emotional tug-of-war into ONE shared number! If our SLO is 99.9%, our Error Budget is exactly forty-three minutes of allowed monthly turbulence.

**Sam:** So if the app had zero outages in weeks one and two. We still have forty-three minutes in the bank, meaning Product gets a green light to launch big experiments fast! Conversely, if two messy releases burn forty minutes by day eighteen, the agreed Error Budget policy triggers automatically. Freeze risky feature launches for ten days and spend one sprint hardening tests and rollbacks until reliability recovers!

**Clara:** Zero blame, zero hallway politics! Nobody has to be the 'bad cop' blocking a VP's pet feature because leadership already agreed on the exact budget math together at the start of the quarter.

### Act 5: Beware Of 'Silent Green' Metrics (Uptime Without Latency Or Freshness)

**Sam:** Quick warning for executives reading vendor status pages! Sometimes a SaaS vendor's status page proudly shows '100% Uptime'. Meanwhile, your entire sales team is furious because every page takes fourteen seconds to load or data is three days stale!

**Clara:** Always pair Availability with two sibling gauges: p95 Latency, proving ninety-five percent of clicks finish under four hundred milliseconds. And Data Freshness, proving synced dashboards are under one hour old! Measuring all three stops fake-green status pages cold.

### Act 6: How To Negotiate Real Vendor SLAs (Beyond Useless 10% Credit Coupons)

**Sam:** One huge side benefit of understanding SLAs: reading external SaaS contracts! A vendor promises 99.9% uptime, goes down for six hours during our Q4 close costing us fifty grand in lost sales. And hands us a 'ten percent service credit' worth two hundred dollars! What should leaders actually check in vendor SLAs?

**Clara:** Check four clauses! One: is uptime measured monthly or watered down across a full year? Two: do they exclude 'unscheduled emergency maintenance' from downtime math? Three: what is their P1 human response-time SLA, fifteen minutes or twenty-four hours? Four: add a chronic-failure termination exit clause letting you walk away penalty-free if they breach SLA three months in a row!

### Act 7: Choosing The Right Tier For Your Own Internal Apps

**Clara:** For your own internal apps, map every project cleanly onto four practical tiers: routine internal Ops tools target ninety-nine point five percent during business hours. Revenue-critical apps like Deal-Desk target ninety-nine point nine percent. Customer-facing live checkout targets ninety-nine point nine five percent or higher; nightly warehouse jobs target 'fresh before eight AM'.

**Sam:** Just changing my old intake box from '100%' to '99.5% weekday business hours' dropped that architecture quote from two hundred forty thousand dollars straight down to eight hundred dollars a month!

### Act 8: Spend Your Reliability Budget On What Truly Hurts

**Sam:** Stop asking for one hundred percent uptime by reflex! Pick an honest SLO matched to real business hours, measure latency and freshness alongside uptime, and use Error Budgets to align launch speed with stability.

**Clara:** Grab our printable Nines-to-Minutes cheat sheet, Internal SLO tier chart, and SaaS Vendor SLA red-flag checklist inside the companion Markdown guide. See you in Episode Five of Decode Engineering!
