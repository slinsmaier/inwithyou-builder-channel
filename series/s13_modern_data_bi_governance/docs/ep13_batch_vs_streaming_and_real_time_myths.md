# S13 Ep 13: Batch vs. Streaming & The Real-Time Cost Myth

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 5 · Streaming, Experiments, AI Data & FinOps)  
> **Mental Model:** Scheduled Freight Trains vs. Dedicated Helicopter Couriers For Fresh Milk  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

A stakeholder asks for 'real-time dashboards' during kickoff, and engineering spends four months building a Kafka streaming cluster that triples cloud bills for a metric humans only check every Monday morning. Clara and Sam show how to pick cleanly between nightly batch, 15-minute micro-batch, and true sub-second streaming.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Defaulting to Kafka, Flink, or real-time streaming pipelines simply because a stakeholder casually asked for 'live numbers,' multiplying infrastructure cost and operational pager load by 10x.
- **Production Rule:** Match pipeline latency strictly to human or automated decision cadence: Nightly Batch for Finance and executive KPIs, 15-Minute Micro-Batch for Sales CRM and support queues, and true Sub-Second Streaming strictly for fraud blocks, live pricing, or real-time ops alerts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Challenge our latency requirement before designing ingestion: ask what exact human or automated action happens within 60 seconds of a new row arriving, compare 12-month cost and on-call burden across Nightly Batch, 15-Minute Micro-Batch, and Streaming, and default to the slowest tier that still satisfies the business action.
```

### Architecture / InfoSec Review Question

> Does a single automated workflow or human decision genuinely fail if this dashboard updates every 15 minutes instead of every 500 milliseconds?

### Drop-In `AGENTS.md` Rule

- **S13-13:** Never build sub-second streaming infrastructure without a proven sub-minute business action; default to Nightly Batch or 15-Minute Micro-Batch and document the latency-cost trade-off.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Casual 'Make It Real-Time' Request That Tripled The Data Budget

**Clara:** Welcome to Episode Thirteen! Two casual words blow up corporate data budgets faster than anything else: 'Make it real-time!' A VP asks for a live sales dashboard in kickoff. Engineering dutifully stands up Kafka brokers, streaming workers, and twenty-four-seven on-call rotations. Three months later, usage logs show executives only open that chart once a week on Monday at nine AM!

**Sam:** Hold this mental model: Scheduled Freight Trains versus Dedicated Helicopter Couriers! Helicopters save lives for trauma hospitals and credit-card fraud blocks! Hiring a helicopter to deliver printer paper every thirty seconds when the mailroom opens once a day is pure budget bonfire!

### Act 2: The 3 Latency Tiers: Match Refresh Speed To Decision Cadence

**Clara:** Map every dataset cleanly to its true human or machine decision cadence! Tier One is Nightly Batch: perfect for ARR, margins, board decks, and cohort retention! Tier Two is Fifteen-Minute Micro-Batch: ideal for inbound lead routing, support SLA queues, and daily launch monitors! Tier Three is Sub-Second Streaming: reserved strictly for credit-card fraud blocks, live inventory holds, and automated dispatch!

**Sam:** Here is the industry secret: ninety percent of executives who say 'real-time' actually mean 'fresh since my last coffee break!' Running an incremental dbt micro-batch every fifteen minutes feels instant to humans while costing a tenth of a Kafka cluster!

### Act 3: Why True Streaming Costs 10x More In Operations (Not Just Cloud Bills)

**Sam:** Why does true streaming cost so much more than cloud servers alone? Mobile phones lose Wi-Fi and deliver events out of order forty minutes late! Joining two live event streams in flight requires tricky state windows, deduplication buffers, and specialized engineers on pager duty at three AM! Batch SQL waits calmly and processes clean slices predictably!

**Clara:** Even better: micro-batch dbt models simply re-scan a rolling three-day lookback window on every run! Late Stripe refunds and delayed mobile check-ins reconcile cleanly with zero streaming headache!

### Act 4: The One Discovery Question That Cuts Through Latency Hype

**Clara:** Ask one calm question in every kickoff meeting: 'What exact dollar loss or operational failure happens if this number arrives fifteen minutes later instead of one second later?' Put that concrete answer right in your RFC! If nobody can name a real sub-minute action, lock the project to nightly or micro-batch immediately!

**Sam:** Remember: your live operational Postgres app already shows instant status for ONE single customer order! Your analytical warehouse only needs to refresh as fast as aggregate cross-company decisions actually happen! Write that latency decision directly into your data catalog so new engineers never accidentally spin up a streaming topic for a nightly report!

### Act 5: Event-Driven Triggers: Smart Freshness Without Polling Waste

**Sam:** One clever optimization inside batch pipelines: stop running dumb blind timers every ten minutes when zero new files arrived! Wire your orchestrator like Dagster, Airflow, or Prefect to trigger dbt ONLY after the upstream ELT sync finishes landing fresh rows! Zero wasted compute on quiet nights!

**Clara:** Combined with our visible dashboard freshness timestamp from Episode Three, executives see fresh data fast while Finance enjoys a tiny, predictable cloud bill! Review refresh frequencies every quarter and downgrade noisy hourly pipelines that nobody inspects before noon! Calm batch schedules keep engineering focused on real product features!

### Act 6: Takeaway: Default To Batch, Earn Streaming With Real Dollars

**Clara:** Lock in Episode Thirteen! Match pipeline latency strictly to decision speed, use fifteen-minute micro-batch for most 'live' requests, and make true streaming earn its ten-times cost with concrete dollars! Next up in Episode Fourteen: A/B Testing and Experimentation Traps. why peeking early ruins product launches!

**Sam:** Grab our 3-Tier Latency Sizing Matrix inside the Episode Thirteen study guide!
