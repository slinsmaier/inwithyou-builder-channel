# S05 Ep 15: Dead-Letter Queues, Partial Failures & Safe Replay Dashboards

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 3 · Legacy Bridges, iPaaS & Governance)  
> **Mental Model:** The Post Office Undeliverable Mail Counter  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

After a NetSuite outage, 74 failed integration jobs land in a raw cloud dead-letter queue with zero alerts and zero UI, sitting unread for six weeks until an angry enterprise customer asks why their renewal never provisioned.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders either skip dead-letter queues completely (letting poison-pill payloads crash workers in infinite loops) OR turn on a hidden cloud DLQ with zero alerts and zero safe replay tool so failed records rot unseen forever.
- **Production Rule:** Pair every dead-letter queue with three operational pieces: instant Slack/Pager alert the moment DLQ depth > 0, scrubbed error summaries storing exact reason + payload reference + idempotency key, and a role-gated one-click Replay button for Ops after fixing the root cause.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build a complete Dead-Letter Queue lifecycle for our integration workers: isolate poison-pill messages after 5 transient retries or immediately on 4xx errors, trigger an alert whenever DLQ depth exceeds zero, display failed items (with PII scrubbed) inside an admin-only Replay screen showing exact error cause, and ensure clicking Replay re-queues idempotently with an audit log entry.
```

### Architecture / InfoSec Review Question

> When 30 sync jobs fail because an ERP cost center was deactivated, how does Ops get alerted, inspect why they failed, and replay all 30 safely once Finance fixes the cost center?

### Drop-In `AGENTS.md` Rule

- **S05-15:** Never deploy a Dead-Letter Queue without alerting on DLQ depth > 0, storing clear error reasons plus idempotency keys, and exposing an authorized, audited Replay workflow so Ops can recover failed messages safely.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Unmonitored Dead-Letter Queue That Became A Six-Week Black Hole

**Sam:** Our team proudly checked the box at Architecture Review: 'Yes, we added a Dead-Letter Queue!' Two months later, an angry customer called wondering why their enterprise upgrade never turned on. Turns out seventy-four failed jobs had landed cleanly in our AWS SQS Dead-Letter Queue six weeks earlier, and NOBODY ever got alerted or looked inside!

**Clara:** A Dead-Letter Queue with zero alerts and zero replay button is just a fancy trash can! Picture a real post office's Undeliverable Mail Counter. When one damaged box cannot deliver, clerks move it off the main conveyor belt immediately so ten thousand good boxes keep rolling. THEN a bell rings and a clerk inspects the label and resends it cleanly.

### Act 2: Stopping Poison-Pill Messages From Blocking The Whole Conveyor Belt

**Sam:** First, why do engineers call a malformed record a 'poison pill'? Suppose row number twelve in a batch of five hundred orders has an emoji inside a numeric tax field. Without a DLQ, your worker crashes on row twelve, restarts, grabs row twelve again, and crashes forever while rows thirteen through five hundred starve!

**Clara:** With per-item error isolation, four hundred ninety-nine clean orders finish in seconds. And ONLY poison-pill row twelve gets shunted straight into the dead-letter table tagged with its exact HTTP 400 error message and original idempotency key.

### Act 3: Three Pieces Every Production DLQ Needs: Alert, Diagnose & Replay

**Clara:** Build three simple pieces around every DLQ so Ops solves incidents in five minutes instead of six weeks. Piece one: an automated Slack alert firing whenever DLQ depth rises above zero. Grouped into a calm summary so an outage sends one alert instead of seventy-four pings.

**Sam:** Piece two: an internal admin-only Sync Health screen listing each failed item with its record ID, target system, timestamp, attempt count. And plain error message like 'Cost Center CC-99 inactive in NetSuite', keeping raw PII masked! Piece three: an audited Replay Selected button that drops fixed items straight back into the active queue carrying their original idempotency keys.

**Clara:** Track BOTH DLQ count AND oldest message age! If a single failed invoice sits unresolved for more than four business hours, escalate automatically to the team lead before month-end creeps closer.

### Act 4: AI Default Trap vs. Complete DLQ Operations

**Clara:** And guard that Replay button with RBAC so only authorized Ops Admins can click it, log every replay click in your immutable audit table. And cap bulk replays to ten jobs per second so clicking Replay All on five hundred items does not trigger an HTTP 429 storm!

**Sam:** Add one second audited button right beside Replay: 'Resolve & Archive With Reason!' Sometimes a test order or canceled duplicate genuinely should NOT replay. Requiring a short human reason note keeps your DLQ cleanly at zero while leaving a crystal-clear SOC2 trail!

**Clara:** Every Friday, glance at your top three DLQ error reasons from the past week. If twenty failures share one missing field mapping, fix the root validation rule upstream so next week's DLQ stays clean at zero!

**Sam:** Test your Replay button intentionally on Staging before launch! Feed one deliberately malformed JSON record, verify the Slack depth alert fires in sixty seconds, fix the mapping, and click Replay to confirm clean recovery.

### Act 5: Turn Outages Into Routine Five-Minute Clicks

**Sam:** A Dead-Letter Queue only counts when depth greater than zero fires an alert, shows the exact error reason clearly, and gives Ops an audited Replay button.

**Clara:** And what is the single most common reason fifty jobs suddenly drop into your DLQ on a random Wednesday? Next in Episode Sixteen: surviving Schema Drift when a SaaS vendor silently renames a field!
