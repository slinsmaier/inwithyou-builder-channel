# S05 Ep 04: Rate Limits, HTTP 429 & Exponential Backoff With Jitter

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 1 · Postal Protocols & Auth Contracts)  
> **Mental Model:** The Highway Speed Camera & Staggered Toll Lanes  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A marketing ops sync script uses Promise.all to blast 500 simultaneous contact updates into HubSpot at once, triggering HTTP 429 rate-limit blocks, retrying instantaneously in a tight loop, and getting the company's API token throttled for an hour.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI agents fire unbounded parallel loops (Promise.all over 500 rows) against HubSpot, Slack, or Jira and either crash on HTTP 429 or retry instantly in a tight loop creating a self-inflicted thundering herd.
- **Production Rule:** Cap outbound concurrency with a bounded worker pool or token bucket, honor the vendor's Retry-After HTTP header, and use capped exponential backoff with random jitter on 429 and 5xx errors (never retrying 400/401/403).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit every external API client in our codebase: verify bounded concurrency (never unbounded Promise.all over variable row arrays), verify HTTP 429 honors Retry-After headers, verify capped exponential backoff with jitter applies strictly to 429 and 5xx responses, and verify 400/401/403 errors fail loudly to the dead-letter queue without retrying.
```

### Architecture / InfoSec Review Question

> What happens in your integration when Slack or HubSpot returns HTTP 429 Too Many Requests during a large campaign sync?

### Drop-In `AGENTS.md` Rule

- **S05-04:** Never fire unbounded parallel API calls against SaaS vendors; bound outbound concurrency, obey Retry-After headers, apply capped exponential backoff with random jitter on 429/5xx, and never retry non-transient 4xx errors.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: How Promise.all Got Our HubSpot Sync Throttled For An Hour

**Sam:** Watch how easily an innocent AI speedup breaks a corporate SaaS integration! Last week I told my AI agent: 'Updating five hundred HubSpot contacts one by one is slow, make it parallel.' The agent wrapped all five hundred calls inside Promise.all and fired all five hundred requests in the exact same ten milliseconds!

**Clara:** And HubSpot's API allows roughly ten requests per second! Picture a highway toll gate with a strict speed camera. Throwing five hundred trucks at one toll booth simultaneously triggers an instant HTTP 429 Too Many Requests flag. Worse yet, if your code immediately retries all five hundred trucks one second later, you launch a retry storm that extends your penalty ban!

### Act 2: Obey Retry-After & Cap Outbound Concurrency First

**Sam:** So how do we sync fast enough for Marketing Ops without tripping HubSpot, Slack, or Jira speed cameras?

**Clara:** Rule one: NEVER use unbounded Promise.all on dynamic business lists! Put outbound calls behind a bounded concurrency cap, like five workers at a time. Or a simple token-bucket rate limiter matching eighty percent of the vendor's published speed limit. Rule two: when an HTTP 429 arrives, ALWAYS inspect the response's Retry-After header first. Vendors literally print 'Wait twelve seconds and try again' right inside that header!

**Sam:** Wait: remember that rate limits on Salesforce, Slack, and HubSpot are often SHARED across the whole company! Even if your script stays just under ten calls per second, three other teams might also be running syncs at noon. Aiming for sixty to seventy percent of the published cap leaves polite headroom for everyone else.

### Act 3: Exponential Backoff With Random Jitter (Stopping The Thundering Herd)

**Sam:** I keep hearing senior engineers say 'exponential backoff with jitter.' I get doubling the wait time: one second, two seconds, four seconds, eight seconds. Why on earth do we add random jitter?

**Clara:** Imagine fifty background workers all hit a brief vendor hiccup at exactly twelve noon. Without randomness, all fifty wait exactly two point zero seconds and slam the door together again at twelve-oh-two, then again at twelve-oh-six! That synchronized wave is called a thundering herd. Adding random jitter spreads each worker across a smooth window like one point four, two point three, or two point eight seconds. Traffic glides cleanly back through the toll lane.

### Act 4: Which HTTP Codes To Retry vs. Fail Loudly Immediately

**Sam:** One subtle bug I have seen AI agents write: retrying EVERY non-200 error! If Salesforce returns HTTP 400 because a required email field is invalid, or HTTP 401 because our token expired, retrying five times just wastes quota!

**Clara:** Exact distinction! Retry ONLY transient network hiccups: HTTP 429 rate limits, HTTP 502, 503, 504 gateway errors. And socket timeouts, capped at five attempts before routing to the Dead-Letter Queue. Permanent 400, 401, 403, and 404 errors will NEVER magically heal ten seconds later; fail them immediately to the DLQ and alert Ops!

**Sam:** And pair retries with an idempotency key on any write call! If a timeout occurred right AFTER the vendor created the invoice, retrying safely returns the original invoice instead of charging a customer twice.

### Act 5: The Polite Courier Checklist

**Sam:** Whenever an AI coding agent writes an external sync script, scan for Promise.all or unrestricted threads immediately. Replace it with a bounded worker pool, honor Retry-After, and add jittered backoff strictly on 429 and 5xx errors.

**Clara:** Your courier now cruises smoothly under every speed limit. Next in Episode Five: why fetching 'Page 2' with naive OFFSET pagination silently drops and duplicates live Salesforce records!
