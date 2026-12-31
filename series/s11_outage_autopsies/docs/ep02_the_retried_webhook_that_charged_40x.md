# S11 Ep 02: The Retried Webhook That Double-Charged 1,400 Enterprise Accounts

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Payments, Queues & Retry Storms)  
> **Mental Model:** NTSB Black-Box Investigation of a Mailroom That Re-Mailed Every Invoice Until Someone Signed  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

During a Monday renewal wave, a B2B billing app puts PDF invoice generation and Salesforce syncing directly inside its inbound payment webhook handler. When Salesforce slows down for 12 seconds, the payment gateway assumes the webhook failed and retries it automatically every few minutes, triggering duplicate downstream fulfillment, 40x invoice emails, and repeated add-on charges across 1,400 accounts. Clara and Sam dissect the retry-storm black box.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Running slow PDF generation, email sending, or ERP API calls synchronously inside an inbound webhook route without recording a unique `event_id` in Postgres first.
- **Production Rule:** Make every inbound webhook handler 3 fast steps (<200ms): (1) verify the raw HMAC signature, (2) `INSERT ... ON CONFLICT (provider_event_id) DO NOTHING` into a Postgres `webhook_events` inbox table, and (3) enqueue a background worker job and immediately return `202 Accepted`.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our inbound webhook endpoint for retry storms and duplicate side effects. Separate fast signature verification + `UNIQUE(provider_event_id)` database deduplication + `202 Accepted` response from all slow downstream billing, PDF, email, and CRM calls.
```

### Architecture / InfoSec Review Question

> If our payment or CRM provider delivers the exact same webhook payload 10 times over 20 minutes during a slowdown, does our database guarantee zero duplicate charges, credits, or emails?

### Drop-In `AGENTS.md` Rule

- **S11-02:** Never execute slow external work synchronously inside a webhook handler. Verify the raw signature, deduplicate `provider_event_id` via a Postgres `UNIQUE` constraint, enqueue a background job, and return `202 Accepted` in under 200ms.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box 10:15 AM: Support Phones Explode With Duplicate Bills

**Clara:** Welcome to Autopsy Two! Today we inspect one of the most expensive silent bugs in corporate SaaS: the self-inflicted Webhook Retry Storm.

**Sam:** Black-box timestamp: ten fifteen AM on the first Monday of the quarter, right as annual renewals fire! Suddenly your VIP Support inbox overflows! Enterprise controllers are forwarding twelve identical paid-invoice emails, duplicated seat-credit charges, and forty copies of their welcome packet! One customer threatens to pull a two-hundred-thousand-dollar renewal!

**Clara:** Zero hackers broke in! Your own payment provider behaved 100 percent according to its documentation, and your own webhook handler begged it to replay every single event over and over!

### Act 2: The Mental Model: A Mailroom That Re-Sends Until Signed

**Clara:** Picture our mental model: A Courier Who Only Waits Five Seconds For Your Signature! Payment providers like Stripe, Adyen, or DocuSign guarantee At-Least-Once delivery. They ring your doorbell and wait five seconds for a fast HTTP `200` receipt. Suppose your handler takes twelve seconds rendering a PDF and calling Salesforce before answering the door. The courier assumes nobody is home, marks delivery FAILED, and returns five minutes later with the exact same package!

**Sam:** And here is the lethal twist! Even though the courier walked away at Second Five, your server STILL finished running the billing add-on, email, and Salesforce write at Second Twelve! Five minutes later the courier returned, your server ran the entire block AGAIN without checking if it already processed that event ID, and multiplied traffic until Salesforce throttled everybody!

### Act 3: Forensic Evidence: Everything Stuffed Into One HTTP Handler

**Sam:** Opening the codebase revealed three textbook AI-default mistakes stacked inside one route! Mistake One: zero signature check on the raw body. Mistake Two: zero `webhook_events` table storing the provider's unique `event_id`. Mistake Three: four slow external API calls chained synchronously BEFORE sending back HTTP `200`!

**Clara:** On a developer laptop with one test invoice, Salesforce answers in three hundred milliseconds and everything looks spotless. The bug ONLY detonates when a real Monday morning spike slows down one downstream SaaS vendor!

### Act 4: Why 'At-Least-Once' Delivery Makes Idempotency Mandatory

**Clara:** Every veteran platform engineer fixes this forever with the Three-Step Webhook Inbox! Step One: verify the cryptographic HMAC signature against the raw request body so forged requests die at the door. Step Two: run `INSERT INTO webhook_events (event_id) ON CONFLICT DO NOTHING` inside Postgres! If that exact `event_id` already exists, return `200 OK` immediately and do ZERO work! Step Three: enqueue one background job and return `202 Accepted` in under fifty milliseconds!

**Sam:** And inside the background worker, pass that exact same `event_id` as the `Idempotency-Key` when creating downstream charges or CRM invoices! Even if a worker crashes halfway and retries cleanly, Postgres and Stripe refuse any second write!

### Act 5: The Replay Test Every Builder Should Run Before Launch

**Sam:** You do not need expensive chaos tools to verify this! Run the Five-X Replay Drill in staging before launch: fire the exact same signed webhook payload five times in one second, then check your database! You must see exactly ONE charge, ONE email queued, and five instant sub-200-millisecond responses!

**Clara:** And wire a Dead-Letter Queue on the background worker! If Salesforce goes down for an hour, the failed job waits cleanly in the DLQ with an Ops alert. Once Salesforce recovers, it replays safely with zero lost renewals and zero duplicates!

### Act 6: Synchronous Retry Storm vs. Fast Deduplicated Inbox

**Sam:** Twenty lines of database inbox code would have saved Finance three weeks of manual credit memos, Support four thousand angry tickets, and Sales an embarrassed executive apology tour!

**Clara:** Never make the courier wait while you read the mail! Sign the slip in fifty milliseconds, stamp the unique event ID into Postgres, and let your back office process the envelope calmly.

### Act 7: Autopsy Closed: Sign Fast, Deduplicate Hard, Process Async

**Sam:** Verify the raw webhook signature, enforce a Postgres `UNIQUE` `provider_event_id`, queue all slow work asynchronously, return `202 Accepted` fast, and pass the 5x Replay Drill before launch!

**Clara:** Grab our Case 02 Webhook Replay Checklist in the guide. Next in Autopsy Three, we investigate how ONE misconfigured CDN cache header accidentally showed the CFO's salary dashboard to eight hundred employees!
