# S05 Ep 07: Inbound Webhooks: HMAC Signatures, Timestamps & Replay Guards

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 2 · Reliability, Webhooks & Core Systems)  
> **Mental Model:** The Wax Seal, Postmark Date & Stamped Receipt Book  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A builder exposes an unauthenticated POST /webhooks/stripe URL on the public internet, allowing anyone who guesses the URL to send fake JSON claiming a $50,000 enterprise invoice was paid.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI coding tools scaffold POST /webhooks/stripe routes that parse incoming JSON directly with zero HMAC signature check, or accidentally hash re-serialized JSON instead of the raw request bytes.
- **Production Rule:** Protect every inbound webhook endpoint with three mandatory locks: verify the vendor HMAC signature against the exact raw request body bytes using constant-time comparison, reject timestamps older than 5 minutes, and deduplicate event_id via a Postgres UNIQUE constraint.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit every inbound webhook route in our app: confirm HMAC verification runs against raw untouched request bytes using constant-time comparison before JSON parsing, confirm timestamps older than 300 seconds return 401, confirm event_id deduplication uses a Postgres UNIQUE table, and add an automated test proving unsigned payloads return 401.
```

### Architecture / InfoSec Review Question

> Your webhook URL sits open on the public internet. Prove in code what stops an external attacker from posting fake 'invoice.paid' JSON or replaying yesterday's real message.

### Drop-In `AGENTS.md` Rule

- **S05-07:** Never trust inbound webhook JSON blindly; verify HMAC signatures against raw request body bytes in constant time, enforce a 5-minute timestamp window, and deduplicate event_id in Postgres before running business logic.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Fake $50,000 Payment Posted To An Open Webhook URL

**Sam:** Welcome to Phase Two of Enterprise Integrations! Because webhooks come from outside vendors like Stripe, DocuSign, or Okta, your webhook URL MUST sit open on the public internet. That creates a huge blind spot for AI-built apps.

**Sam:** On a prototype I audited last month, the route POST slash webhooks slash stripe read req.body.event and immediately unlocked paid enterprise seats. An attacker ran ONE single curl command from a laptop sending fake JSON saying invoice_paid: fifty thousand dollars. The app believed it and unlocked twenty seats for free!

**Clara:** In our Armored Postal Network, anyone can drop an envelope through your front mail slot. Before acting on ANY webhook letter, your mailroom checks three physical marks: the Wax Seal proving who sent it, the Postmark Date proving it is fresh. And the Receipt Book proving we never processed this letter twice.

### Act 2: Lock 1: Verify The Raw-Body HMAC Cryptographic Seal

**Clara:** Lock one is the HMAC signature header. You and Stripe share one private webhook signing secret stored in your Secrets Manager. Before sending a webhook, Stripe hashes the exact message bytes with that secret and stamps the resulting signature in an HTTP header.

**Sam:** Watch the sneaky bug AI agents hit constantly here: standard web middleware parses incoming JSON into an object first, then the code calls JSON.stringify to check the signature! Changing one space or key order breaks the hash every single time!

**Clara:** Always read the raw untouched request body bytes BEFORE any JSON parser runs, compute the expected HMAC using your secret. And compare using a constant-time equality check so timing attacks cannot guess the signature. Any mismatch returns HTTP 401 immediately.

### Act 3: Locks 2 & 3: Five-Minute Freshness Window & Event ID Dedup

**Sam:** Wait: if the signature is valid, what is a replay attack? Why do we need Lock two and Lock three?

**Clara:** Two reasons! First, if someone intercepts a valid signed webhook from yesterday and resends those exact signed bytes tomorrow, Lock two stops it. Reject any webhook whose signed timestamp is older than five minutes. Second, legitimate vendors like Stripe and DocuSign guarantee at-least-once delivery, meaning they WILL send the same valid webhook twice during brief network hiccups!

**Sam:** That is Lock three: create a processed_webhook_events table in Postgres with a UNIQUE constraint on provider plus event_id. Insert the event ID first. If Postgres throws a unique conflict, return HTTP 200 cleanly and skip running the business logic a second time!

**Clara:** One pro tip when rotating a webhook signing secret every ninety days: accept BOTH the old secret and the new secret during a fifteen-minute overlap window. Zero valid payment webhooks drop while your vault updates cleanly!

### Act 4: AI Default Trap vs. Hardened Webhook Handler

**Clara:** Once all three locks pass, push the verified event onto your background job queue and return HTTP 200 in under one hundred milliseconds. Never make Stripe wait while you generate a PDF or call NetSuite.

**Sam:** And add three tiny automated tests in CI: unsigned request returns 401, six-minute-old signed request returns 401. And sending the same valid event_id twice processes the order exactly once!

**Clara:** And keep totally separate webhook signing secrets for Staging and Production! If someone copies a test webhook secret into Production by mistake, real live payment events fail validation immediately instead of silently skipping checks.

### Act 5: Never Act On An Unsealed Letter

**Sam:** Three locks on every public webhook endpoint: raw-body HMAC signature, five-minute timestamp freshness, and Postgres UNIQUE event_id deduplication.

**Clara:** That seals inbound mail coming IN. Next in Episode Eight: how to stop OUR outbound retries from creating duplicate bills and duplicate shipments in external systems!
