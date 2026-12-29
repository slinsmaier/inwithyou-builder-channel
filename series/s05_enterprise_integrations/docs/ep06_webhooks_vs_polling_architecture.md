# S05 Ep 06: Webhooks vs. Polling: Choosing Push, Pull, Or Both

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 1 · Postal Protocols & Auth Contracts)  
> **Mental Model:** Checking The Mailbox Every Minute vs. A Smart Doorbell Plus Nightly Audit  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A team relies 100% on Stripe webhooks to unlock enterprise subscriptions, then suffers a 12-minute deploy outage where 19 payment webhooks time out and fail permanently, leaving paying customers locked out until Support notices.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders either hammer vendor APIs every 15 seconds with wasteful polling loops OR trust webhooks alone assuming 100% of push notifications will arrive forever with zero outages.
- **Production Rule:** Use real-time webhooks for low-latency UX AND pair every mission-critical webhook pipeline with a scheduled reconciliation poll (hourly or nightly) over the vendor's cursor API to self-heal any dropped events.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Review our event sync design between our app and Stripe/Salesforce: confirm fast events arrive via signature-verified webhooks with immediate 200 ACK onto a queue, AND add a scheduled reconciliation sweep job querying recent updated records so any missed webhook heals automatically.
```

### Architecture / InfoSec Review Question

> If our webhook endpoint goes offline during a deploy or network blip and the vendor gives up retrying, how does our system discover and heal missed billing or CRM events?

### Drop-In `AGENTS.md` Rule

- **S05-06:** Never rely solely on webhooks for financial or compliance state changes; pair instant signature-verified webhooks with a scheduled incremental reconciliation sweep so dropped push events always self-heal.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 12-Minute Deploy Outage That Locked Out 19 Paying Customers

**Sam:** Every developer tells you: 'Never poll an API every thirty seconds like a kid asking Are we there yet? Use webhooks!' So our team wired Stripe payment webhooks to unlock enterprise seats instantly. Then last month a bad firewall rule blocked our webhook URL for twelve minutes, nineteen webhook pushes failed. And nineteen paying enterprise customers stayed locked out until they emailed our CEO!

**Clara:** Here is the secret seasoned integration architects know: polling and webhooks are NOT bitter enemies. Polling is walking to the mailbox every few minutes to check for letters. Webhooks are a smart doorbell ringing the instant a courier arrives. In real corporate finance and ops, you often want BOTH.

### Act 2: When Pure Polling Wins vs. When Push Webhooks Win

**Sam:** Wait: when is plain scheduled polling actually the BETTER choice?

**Clara:** Polling wins cleanly in three corporate cases. First: when the vendor is a legacy ERP or internal warehouse that does NOT even offer webhooks. Second: when your internal app sits strictly behind a private corporate VPN where outside vendors cannot send inbound HTTP requests through the firewall. Third: when syncing nightly reporting tables where fifteen-minute or daily freshness is totally fine.

**Sam:** Meanwhile, webhooks shine whenever a human is waiting on screen right now, like unlocking paid seats after Stripe checkout, receiving a DocuSign contract signature. Or posting an urgent Slack escalation in two seconds without burning ten thousand empty 'anything new?' poll requests all day!

### Act 3: The Enterprise Gold Standard: Instant Webhooks + Reconciliation Sweep

**Clara:** Now combine them into the Enterprise Hybrid Pattern for anything touching money, access, or customer contracts! First, receive instant push webhooks for crisp two-second user experience: verify the HMAC signature, drop the event ID into your idempotent queue. And return HTTP 200 in under one hundred milliseconds.

**Sam:** Second, run a tiny scheduled reconciliation sweep every hour or every night using the cursor watermark pattern from Episode Five! It asks Stripe or Salesforce: 'Give me every payment or contract updated in the last twenty-four hours.' Any event our webhook already processed gets skipped cleanly via UPSERT; any dropped webhook from a firewall blip heals itself automatically!

**Clara:** And because both the webhook worker AND the reconciliation sweep call the EXACT same idempotent handle_payment_event function. Adding self-healing reconciliation takes thirty lines of code and turns flaky push events into bank-grade reliability.

**Sam:** Watch one classic webhook mistake that causes outages: doing slow PDF work or ERP calls BEFORE returning HTTP 200 to Stripe! Most webhook senders time out after five to ten seconds and treat a slow reply as a failed delivery. Always verify signature, drop the payload in your queue, and return 200 in under one hundred milliseconds!

### Act 4: AI Default Trap vs. Self-Healing Event Architecture

**Sam:** Think about what that does for on-call peace of mind. Even if a vendor has an outage and drops webhooks for forty minutes, your hourly cursor sweep catches every missed order while Ops sleeps!

**Clara:** Even better: log a warning metric whenever the reconciliation sweep heals more than zero rows. If that count suddenly jumps from zero to nineteen, you immediately discover your webhook endpoint is silently misconfigured!

### Act 5: Your Push vs. Pull Decision Rule

**Sam:** Simple decision rule: batch or behind-VPN syncs use cursor polling; real-time user or billing triggers use signature-verified webhooks paired with a reconciliation sweep.

**Clara:** That wraps Phase One of Enterprise Integrations! Next up in Phase Two, Episode Seven: hardening webhook signatures, timestamp windows, and replay defense step by step!
