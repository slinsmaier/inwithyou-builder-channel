# S09 Ep 08: Surviving an Enterprise Integration Review: NetSuite ERP & Salesforce Sync

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Armored Postal Customs Checkpoint Between Two Countries  
> **Target Runtime:** ~6.7 min

---

## 1. The Workplace Incident

Sam walks into Enterprise Integration Review pitching OrderBridge, an AI-built portal syncing signed customer orders straight into Salesforce and NetSuite ERP. Playing Principal Integration Architect, Clara uncovers six Pass-1 traps (synchronous ERP calls inside checkout HTTP requests, dual-write drift with no Outbox table, unsigned webhooks, missing cross-system Idempotency-Keys double-invoicing clients, 429 rate-limit crash storms, and testing in a sandbox packed with real customer emails), issues a Conditional Hold, and approves Pass Two.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders call NetSuite and Salesforce synchronously inside HTTP handlers with zero Outbox pattern, skip cross-system Idempotency-Keys (risking duplicate invoices), ignore 429 backoff and Dead Letter Queues, and test integrations against live customer emails.
- **Production Rule:** Decouple every ERP/CRM sync through a Transactional Outbox table + background worker with exponential backoff + jitter + DLQ, pass deterministic cross-system Idempotency-Keys to stop double invoicing, verify raw HMAC webhook signatures + 5-minute replay windows, run nightly reconciliation ledgers, and test exclusively with synthetic sandbox fixtures.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our Salesforce + NetSuite OrderBridge integration like a Principal Integration Architect across six failure modes: (1) synchronous ERP calls blocking user HTTP requests, (2) dual-write drift vs Transactional Outbox, (3) missing cross-system Idempotency-Keys on NetSuite invoice creation, (4) unsigned webhooks without replay/dedup guards, (5) 429 rate-limit storms lacking backoff + DLQ, and (6) real customer PII leaking into dev/sandbox test runs.
```

### Architecture / InfoSec Review Question

> If NetSuite times out right after your app marks an order Paid in Postgres, prove your architecture neither loses the invoice silently nor creates two duplicate invoices on retry.

### Drop-In `AGENTS.md` Rule

- **S09-08:** Never call ERP or CRM APIs synchronously inside user write transactions: commit locally with an Outbox row, dispatch via async workers carrying cross-system Idempotency-Keys + exponential backoff + DLQ, verify incoming webhooks via HMAC + dedup, and reconcile totals nightly.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Opens: The 'Simple Three-API Sync' OrderBridge Pitch

**Clara:** Welcome back to The ARB Room, Episode Eight! Today we test the exact boundary where internal corporate apps break most often: integrating your shiny new portal with Salesforce CRM and NetSuite ERP. Sam is pitching OrderBridge; I am Principal Integration Architect.

**Sam:** Thanks Clara! Finance spends twelve hours every week re-keying signed orders from Salesforce into NetSuite! OrderBridge fixes that cleanly. When a rep clicks Finalize Order, our backend saves the order in Postgres, updates Salesforce Opportunity Closed-Won. Creates the NetSuite invoice right inside the API call. Works smoothly in my demo!

**Clara:** Great business win, Sam! Picture our mental model: An Armored Postal Customs Checkpoint Between Two Sovereign Countries. Trying to hand-carry cash across two borders simultaneously during one phone call always breaks when one border gate closes for maintenance! Let us inspect six traps in your Pass One design.

### Act 2: Traps 1 & 2: Synchronous ERP Calls & The Dual-Write Drift Trap

**Clara:** Question One: NetSuite often takes six to twelve seconds per invoice call, and slows down every month-end close! What happens if Postgres commits, Salesforce updates Closed-Won, and NetSuite returns HTTP 503 halfway through your handler?

**Sam:** Oh! Salesforce would show Closed-Won, OrderBridge would show Paid, and NetSuite would have ZERO invoice! Finance would not discover the missing forty-thousand-dollar bill until quarter-end close!

**Clara:** Blockers One and Two! NEVER chain external ERP or CRM calls synchronously inside a user write route! Use the Transactional Outbox Pattern: inside ONE fast Postgres transaction, save the order AND insert two rows into outbox_events (one for Salesforce, one for NetSuite). Then return HTTP 202 Accepted in forty milliseconds! Dedicated background workers dispatch each outbox row reliably until confirmed.

### Act 3: Trap 3: Missing Cross-System Idempotency-Keys (Double Invoicing)

**Clara:** Question Three: suppose our background worker sends the invoice to NetSuite. NetSuite actually CREATES the invoice, yet the network drops right before the 200 OK reply reaches our server! Our worker retries thirty seconds later. What stops NetSuite from billing a strategic customer forty thousand dollars TWICE?

**Sam:** Right now we just POST a fresh payload without a stable external ID! A retry WOULD create a duplicate invoice! We need to pass our deterministic OrderBridge UUID as NetSuite's externalId and Salesforce's upsert external key!

**Clara:** Exactly! Passing one deterministic cross-system Idempotency-Key means retrying that outbox job five times STILL produces exactly ONE NetSuite invoice!

**Sam:** We will also validate SKU codes and tax jurisdictions locally against a cached NetSuite item catalog BEFORE committing the order! Catching a bad SKU in two hundred milliseconds prevents broken half-synced orders later.

### Act 4: Traps 4 & 5: Unsigned Webhooks & 429 Rate-Limit Crash Storms

**Clara:** Blockers Four and Five! First, OrderBridge listens to inbound payment webhooks from Stripe and NetSuite without verifying HMAC signatures or rejecting replayed events! Second, on the last afternoon of Q4, fifty reps close three hundred orders at once. Salesforce starts returning HTTP 429 Rate Limit Exceeded. Your worker currently retries in a tight zero-delay loop!

**Sam:** A tight loop on 429 locks out our ENTIRE company's Salesforce API quota! Fix Four: verify raw HMAC webhook signatures, enforce a five-minute timestamp window, and deduplicate event IDs in Postgres. Fix Five: honor Retry-After headers with exponential backoff plus random jitter, cap concurrency to five workers. Route permanent failures into a replayable Dead Letter Queue dashboard!

**Clara:** Give Finance Ops a clean Dead Letter Queue UI showing exact failed orders, human-readable error messages like 'Missing NetSuite Tax Code,'. One idempotent Retry button once they fix the record!

### Act 5: Trap 6: Testing Against Real Customer Emails & Missing Reconciliation

**Clara:** Final Pass One question! I checked your staging environment variables. You cloned a full Salesforce sandbox containing real customer email addresses and connected a live NetSuite sandbox email sender! One test loop could email fake invoices to real Fortune 500 clients! Plus, how does Finance know every morning that OrderBridge and NetSuite match down to the penny?

**Sam:** Blocker Six caught before disaster! We will scrub staging strictly to synthetic @example. test accounts, sink all non-prod emails into a local trap inbox. Run a nightly reconciliation script comparing OrderBridge count and sum of cents against NetSuite's ledger, paging RevOps on ANY single-cent mismatch!

**Clara:** Store Salesforce OAuth and NetSuite token-based auth credentials strictly inside Secrets Manager with ninety-day rotation alerts! Never hardcode a departing employee's personal Salesforce login as the integration service account!

### Act 6: Pass One Verdict: Conditional Hold Pending Outbox & DLQ Proof

**Clara:** Pass One verdict: CONDITIONAL HOLD! You have the right business problem, Sam. Come back next week with the Transactional Outbox table, deterministic externalId keys, signed deduplicated webhooks. 429 backoff plus Dead Letter Queue, synthetic-only staging tests, and a nightly reconciliation job!

**Sam:** Every single fix fits cleanly inside one sprint! We will wire all six, test simulated NetSuite outages locally, and bring the green proofs to Pass Two!

### Act 7: Pass Two Return: Outbox, Idempotency & Reconciliation Verified

**Sam:** Welcome to Pass Two, Clara! All six fixes are live and passed automated integration tests! Finalize Order now writes the order plus outbox events atomically and returns 202 in thirty-eight milliseconds. In our chaos test, we killed NetSuite mid-reply and replayed the outbox job five times: NetSuite created EXACTLY ONE invoice via our externalId!

**Sam:** Unsigned webhooks return 401. Simulated Salesforce 429 bursts backed off smoothly with jitter without dropping a single order, and malformed payloads landed cleanly in our Replay DLQ dashboard. Staging uses synthetic @example. test accounts only, and our nightly ledger reconciler verified zero penny drift!

**Clara:** Every border crossing is armored, idempotent, and audited down to the penny! Pass Two verdict: APPROVED FOR PRODUCTION LAUNCH!

### Act 8: Pass Two Approved: Zero Double Invoices, Zero Silent Drift

**Sam:** Outbox queues, deterministic external IDs, HMAC webhook guards, 429 backoff with DLQ, synthetic staging, and nightly penny-exact reconciliation! Clean crossings between every enterprise system.

**Clara:** Grab our Episode Eight study guide and integration audit prompt! Next in Episode Nine: defending a global Headcount and Comp Planning App at HR Privacy and RLS Review!
