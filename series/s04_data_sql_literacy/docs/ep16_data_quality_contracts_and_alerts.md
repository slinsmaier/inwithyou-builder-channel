# S04 Ep 16: Automated Freshness & Row-Count Alerts Before Executives Notice

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 4 · Governance, Metrics & Handoff)  
> **Mental Model:** Smoke Detectors in the Archive Room  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A Salesforce admin renames one deal-stage column on Tuesday afternoon. The nightly warehouse sync quietly loads zero rows for four straight days until the CEO notices blank regional charts on Friday morning.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ship data pipelines and dashboards with zero automated sanity checks, discovering silent zero-row syncs, NULL spikes, or broken upstream renames only when an angry executive screenshots a blank chart.
- **Production Rule:** Wire four lightweight automated data quality tests after every sync: Freshness (synced within SLA), Volume (row count within expected band), Uniqueness (zero duplicate grain keys), and Non-Null/Range checks (zero negative prices or blank IDs), paging your team Slack channel at 6 AM.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Add four automated post-sync data quality checks to our pipeline: (1) freshness timestamp within SLA, (2) daily row count anomaly guard (no sudden 0-row drop or 3x spike), (3) unique primary grain keys, and (4) non-null critical fields, firing a Slack webhook alert on any failure.
```

### Architecture / InfoSec Review Question

> If an upstream SaaS vendor silently changes a column name or stops sending data overnight, how fast does your team receive an automated alert before executives rely on stale charts?

### Drop-In `AGENTS.md` Rule

- **S04-16:** Attach four automated post-sync data quality assertions (freshness, row-volume anomaly, key uniqueness, and non-null critical fields) with Slack alerting to every recurring data pipeline.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Four-Day Silent Outage Nobody Saw Until Friday's Board Call

**Sam:** Nothing sinks a builder's stomach faster than this Friday morning Slack from the CEO: 'Why does Europe show zero bookings all week?' You check the database and discover an upstream Salesforce admin renamed one field Tuesday afternoon.

**Sam:** The nightly sync script did not even crash! It quietly loaded zero Europe rows four nights in a row and reported Status Green. Why do broken data pipelines fail silently so often?

**Clara:** Because code errors crash loudly, while data errors whisper silently. Every production pipeline needs four simple automated smoke detectors so YOU catch broken data at six AM instead of letting the CEO find it at nine.

### Act 2: The Four Smoke Detectors Every Data Pipeline Needs

**Clara:** Wire four five-line SQL checks right after every sync job finishes. Detector one: Freshness. Did the newest updated_at timestamp arrive within the last two hours, or is the table frozen? Detector two: Volume. Normally Europe syncs two hundred rows a day; if today drops below twenty or jumps above two thousand, fire an alert immediately.

**Sam:** Detector three: Uniqueness, proving COUNT star still matches COUNT DISTINCT on our grain key so no duplicate fan-out slipped in. Detector four: Non-Null and Range checks, flagging blank invoice IDs, negative dollar totals, or impossible dates like year 1970!

**Clara:** Those four tiny checks take twenty minutes to wire once and catch ninety-five percent of real corporate data incidents before a single executive opens their laptop.

### Act 3: What Is a Data Contract? (A Handshake Between App and BI)

**Sam:** Engineers keep mentioning Data Contracts lately. Is that a legal document, or just a simple handshake agreement between the app team and the analytics team?

**Clara:** Simply a written technical promise checked by CI! Your app agrees: we will NEVER rename or drop columns inside our reporting view, change cents to dollars, or add unannounced status values without giving Analytics two weeks notice. GitHub tests enforce that promise automatically on every pull request.

**Sam:** So if anyone accidentally renames a billing column inside an app pull request, CI flags the broken contract immediately before bad code ever merges to main.

### Act 4: Quarantine Bad Loads Instead of Overwriting Good Dashboards

**Clara:** Want executive trust to skyrocket? Follow the Write-Audit-Publish pattern. Load tonight's batch into a staging table, run all four smoke detectors FIRST, and ONLY swap it live if all four pass! If tonight's sync arrives empty, halt the swap, keep yesterday's clean numbers live with an amber banner, and ping your team Slack.

**Sam:** You fix the column rename calmly over morning coffee at eight AM, rerun the sync, and leadership never even saw a broken chart on their screen.

### Act 5: Alert Fatigue Kills Quality: Keep Alerts Actionable and Rare

**Sam:** One hard lesson from Ops: if a data-alerts Slack channel fires fifty false warnings a week, everyone mutes the channel within ten days and misses the real outage!

**Clara:** Only wire alerts that demand real action, and include the exact table name, failing rule, and clickable runbook link inside every Slack message. High signal and zero noise keep every team sharp.

### Act 6: Your Four Smoke Detectors Prompt

**Clara:** Add these four smoke detectors to every scheduled sync or materialized view refresh. Write automated post-sync checks testing freshness SLA, expected row-count bands, primary key uniqueness, and non-null non-negative critical columns. Halt live swaps and send one actionable Slack alert on failure.

**Sam:** Catch silent pipeline breaks at six AM before executives wake up or open a board deck. Next in Episode Seventeen, we connect Data Literacy straight back to InfoSec: PII Masking when exporting app tables into corporate BI tools.
