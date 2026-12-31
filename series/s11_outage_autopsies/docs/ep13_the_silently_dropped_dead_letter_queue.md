# S11 Ep 13: The Unmonitored Dead-Letter Queue That Hid $340,000 in Uninvoiced Orders

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Silent Queue Drops & Reconciliation)  
> **Mental Model:** NTSB Black-Box Investigation of a Return-to-Sender Mail Bin Overflowing Behind a Locked Closet  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

A team responsibly builds an async background queue with a Dead-Letter Queue (DLQ) for NetSuite invoice syncs. When NetSuite quietly rejects a new Canadian tax code, 412 orders fail three retries and drop cleanly into the DLQ. Because nobody wired a `dlq_depth > 0` alert or daily reconciliation report, $340,000 in shipped orders sits uninvoiced for 19 days until month-end! Clara and Sam open the black box.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Configuring a Dead-Letter Queue (DLQ) to prevent crashed workers from blocking a queue, but never wiring alerts when messages land in the DLQ, building no replay tool, and skipping daily cross-system reconciliation.
- **Production Rule:** Alert Ops/Engineering immediately whenever `dlq_depth > 0` (paging if financial/critical), ship a 1-click idempotent DLQ Replay Admin screen showing the exact error payload, and run an automated nightly Reconciliation Job comparing order counts and dollar totals between your app DB, Stripe, and ERP.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Harden our async queue and Dead-Letter Queue pipeline: add an alert trigger whenever `dlq_depth > 0` or queue age exceeds 5 minutes, add an idempotent admin replay endpoint with error inspection, and write a nightly SQL reconciliation script verifying zero dollar variance against our ERP.
```

### Architecture / InfoSec Review Question

> If 20 background ERP sync jobs fail tonight because of a new vendor tax code, within how many minutes does an alert fire, how cleanly can Ops replay them after fixing the mapping, and what daily reconciliation proves zero revenue was dropped?

### Drop-In `AGENTS.md` Rule

- **S11-13:** Never treat a Dead-Letter Queue as a silent trash can. Wire immediate alerts on `dlq_depth > 0`, provide an idempotent admin replay UI, and run daily automated count-and-dollar reconciliation across every connected financial system.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box Day 19: Green Uptime Dashboards, $340K Missing

**Clara:** Welcome to Autopsy Thirteen! Today we dissect a sneaky half-finished safeguard! The team got a 100 percent green uptime dashboard, yet quietly hid three hundred forty thousand dollars of unbilled orders for nineteen days.

**Sam:** Black-box timeline: the team smartly used an async background queue plus a Dead-Letter Queue to push signed orders into NetSuite! On Day One, Finance launches a new Canadian tax code, and NetSuite starts rejecting every Canadian order with a validation error. Each failed job retries three times, drops neatly into the Dead-Letter Queue, and logs zero HTTP 500s on the customer website!

**Clara:** Customers got their software provisioned immediately! Website uptime stayed 100 percent green! Nobody discovered four hundred twelve uninvoiced orders totaling three hundred forty thousand dollars until Day Nineteen during month-end close!

### Act 2: The Mental Model: A Return-to-Sender Bin Inside a Locked Closet

**Clara:** Picture our mental model: A Return-to-Sender Mail Bin Sitting Behind a Locked Closet Door! Putting failed jobs into a Dead-Letter Queue is smart because one broken Canadian invoice cannot clog up ten thousand healthy US orders! An unmonitored Dead-Letter Queue with zero alarms is NOT a safety net. It is simply a quieter trash can!

**Sam:** And catch the brutal cloud timer hiding inside AWS SQS! Default message retention is often four to fourteen days! By Day Nineteen, the oldest five days of failed Canadian order payloads had ALREADY auto-expired and vanished forever from the queue!

### Act 3: Forensic Evidence: Zero DLQ Alarm and Zero Replay Button

**Sam:** Even AFTER the team fixed the Canadian tax code inside NetSuite in five minutes, they hit a wall: they had built ZERO Replay button! Engineers had to write frantic one-off terminal scripts at midnight to pull remaining JSON payloads out of the DLQ and re-submit them by hand!

**Clara:** Classic uptime pings only prove your web lobby door unlocks. They tell you NOTHING about whether your back-office mailroom actually delivered every invoice!

### Act 4: The 3-Part Zero-Drop Async Operations Kit

**Clara:** Turn every Dead-Letter Queue into a real revenue shield with three simple pieces! Piece One: wire an automated Slack and PagerDuty alert the instant `dlq_depth > 0` OR oldest job age exceeds five minutes! On Day One at nine oh-five AM, Ops sees Canadian tax code rejected immediately instead of Day Nineteen!

**Sam:** Piece Two: mirror dead-lettered jobs into a durable Postgres `failed_jobs` table (never relying solely on a 14-day expiring SQS queue!) with a clean admin button that safely replays fixed jobs using the original `Idempotency-Key`! Piece Three: run a twenty-line Nightly Reconciliation Script comparing total signed orders in your app DB against total posted invoices in NetSuite! Any one-dollar gap fires a morning Finance alert!

### Act 5: Why Cross-System Reconciliation Is Finance's Superpower

**Sam:** Think about how every real bank operates! Banks do not just hope every transfer job succeeded. Every night at midnight they reconcile Ledger A against Ledger B to the exact penny! That single nightly check catches broken webhooks, silent DLQ drops, and partial vendor outages within twenty-four hours!

**Clara:** Before launching any ERP sync, inject ONE fake poison-pill order in staging! Verify the `dlq_depth > 0` alarm pings Slack in two minutes, fix the mapping, and click Replay to watch it clear.

### Act 6: Silent Trash Can vs. Monitored Replay & Reconciliation

**Sam:** Before signing off any background integration, ask Engineering one killer question: if twenty syncs fail tonight, where does the alarm ring, and how do we replay them tomorrow morning?

**Clara:** A Dead-Letter Queue only saves revenue when someone gets woken up the minute the first envelope drops inside.

### Act 7: Autopsy Closed: Alert on DLQ Depth, Persist & Replay, Reconcile Nightly

**Sam:** Wire an immediate alarm on `dlq_depth > 0`, persist failed payloads durably in Postgres with 1-click idempotent replay, and run a nightly count-and-cent reconciliation check!

**Clara:** Grab our Case 13 DLQ & Reconciliation Checklist in the guide. Next in Autopsy Fourteen, we open the black box on an internal AI Wiki Copilot that happily summarized confidential layoff plans and executive salaries for a curious junior analyst!
