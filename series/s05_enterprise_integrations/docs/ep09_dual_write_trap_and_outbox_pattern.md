# S05 Ep 09: The Dual-Write Trap & Outbox Pattern in Plain English

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 2 · Reliability, Webhooks & Core Systems)  
> **Mental Model:** The Sealed Outgoing Mail Basket Inside The Vault  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

Your approval app marks an expense Paid in Postgres, then tries to notify Workday and Slack directly in the same route; the container crashes between line 10 and line 12, leaving Postgres saying Paid while Workday never got notified.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI code saves a row to Postgres and immediately calls await salesforce.update() or await queue.publish() right underneath it, creating a split-brain gap whenever the app crashes or the external API fails between the two steps.
- **Production Rule:** Use the Transactional Outbox Pattern: inside ONE single Postgres BEGIN/COMMIT transaction, update your business table AND insert a pending row into an outbox_events table; a separate background relay worker reads pending outbox rows, delivers them with retries and idempotency keys, and marks them sent.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Replace our inline dual-write (DB update followed by direct external API/Slack/ERP call) with a Transactional Outbox pattern: write both the domain row and an outbox_events record inside one Postgres ACID transaction, then build an idempotent background worker polling pending outbox rows with FOR UPDATE SKIP LOCKED and exponential backoff.
```

### Architecture / InfoSec Review Question

> If your app server restarts milliseconds after committing an order approval to Postgres but before calling the ERP API, how do you guarantee the ERP still receives that event?

### Drop-In `AGENTS.md` Rule

- **S05-09:** Never rely on raw inline dual-writes across Postgres and external APIs or queues for business-critical events; write the domain change and an outbox_events row inside one Postgres transaction and relay asynchronously.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Line 10 Committed, Line 12 Crashed: Two Systems Out Of Sync Forever

**Sam:** Look at these two super innocent lines of code an AI agent writes every day. Line ten: await db.approvals.markApproved(id). Line twelve: await workday.createPayout(id). On localhost, both lines succeed cleanly in two hundred milliseconds!

**Clara:** Now zoom straight into line eleven during real production traffic. Line ten commits to Postgres: Approved! One millisecond later, Workday returns HTTP 503 OR our app container restarts during a deploy. Line twelve NEVER runs! Now your app shows Approved and Paid, while Workday has ZERO record of that employee's reimbursement!

**Sam:** Wait: earlier in Series One we learned NOT to put external HTTP calls inside an open Postgres transaction because slow APIs lock database rows and exhaust connections. So if we cannot put Workday INSIDE the transaction, and putting it AFTER the transaction risks crashing at line eleven, how do senior architects solve this?

### Act 2: The Sealed Outbox Basket Inside Your Own Postgres Vault

**Clara:** Meet the Transactional Outbox Pattern, pictured as a Sealed Outgoing Mail Basket sitting right inside your bank vault! Inside ONE fast ten-millisecond Postgres BEGIN/COMMIT transaction, you write TWO local rows: update your approvals table to Approved. And insert one JSON letter into a local table called outbox_events with status pending!

**Sam:** Whoa! Because both tables sit inside the EXACT same Postgres database, Postgres guarantees 100% atomic all-or-nothing integrity! Either BOTH the approval and the outbox letter commit together, or NEITHER commits! Zero split-brain gap at line eleven, AND zero slow HTTP calls holding database locks!

**Clara:** Then a small background relay worker wakes up every second. Grabs pending rows from outbox_events using Postgres FOR UPDATE SKIP LOCKED so multiple workers never grab the same letter. Delivers each letter to Workday using its deterministic idempotency key, and flips status to sent!

### Act 3: What Happens When Workday Goes Down For Two Hours

**Sam:** Trace what happens on Saturday when Workday goes down for two hours of scheduled maintenance! Employees keep submitting and approving expenses with zero error banners because Postgres commits both rows in twelve milliseconds.

**Clara:** Meanwhile, those forty outbox letters wait safely on durable Postgres disk with exponential backoff. The minute Workday comes back online at two AM, the relay worker drains the backlog in order with zero lost records and zero angry Monday morning tickets!

**Sam:** Quick housekeeping question: after two years of sending events, does outbox_events balloon to fifty million rows and slow down Postgres? Not if you index strictly on status equals pending using a tiny partial index, and archive completed rows older than thirty days cleanly!

### Act 4: AI Default Trap vs. Outbox Pattern

**Sam:** Be pragmatic for us: do I need an outbox table for sending a casual non-critical welcome email, or strictly for state changes that must stay reconciled?

**Clara:** Use an outbox table whenever losing the outbound message breaks money, inventory, access provisioning, or Finance books. It is literally ONE ten-column Postgres table and a forty-line worker loop, zero Kafka cluster required!

**Clara:** Plus your Outbox table doubles as an instant live health monitor! Put one simple metric alert watching the oldest pending outbox row. If anything stays unsent longer than five minutes, Ops knows immediately that Workday or Slack is slow.

### Act 5: Commit Locally, Deliver Reliably

**Sam:** Drop the outgoing letter into your Postgres outbox basket inside the same transaction as your business write, and let your idempotent worker handle the bumpy road outside.

**Clara:** Now let us apply every postal law to the exact systems sitting inside your company! Next in Episode Ten: Salesforce and CRM Integration Traps!
