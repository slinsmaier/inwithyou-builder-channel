# S05 Ep 08: Idempotency Keys Across Two Separate Systems

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 2 · Reliability, Webhooks & Core Systems)  
> **Mental Model:** The Numbered Check Stub Shared Between Two Banks  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

Your app sends a Create Invoice API call to NetSuite, the connection drops right after NetSuite saves the invoice, and your retry worker runs three times, billing an enterprise client $96,000 three times in one minute.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders generate a brand-new random UUID inside the retry loop on every attempt, or skip passing an externalId/Idempotency-Key header when writing to Stripe, NetSuite, or Salesforce.
- **Production Rule:** Generate and persist one deterministic business key (like inv_order_8412) in your local Postgres row BEFORE the first external API call, reuse that exact key on every retry, and prefer vendor UPSERT-by-external-ID endpoints.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit every outbound write call to Stripe, NetSuite, Salesforce, or Slack: verify a deterministic idempotency or external_id key is persisted in our Postgres table BEFORE calling the external API, verify retries reuse that identical key instead of minting a fresh UUID, and verify what happens if the external call succeeds right before a network timeout.
```

### Architecture / InfoSec Review Question

> If NetSuite saves a $32,000 invoice and the network drops before returning HTTP 200, prove your retry worker will NOT create a second duplicate invoice.

### Drop-In `AGENTS.md` Rule

- **S05-08:** Persist a deterministic idempotency or external_id key in Postgres before any outbound external write, pass that identical key across all retries, and use vendor UPSERT endpoints whenever available.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $96,000 Triple-Invoice Caused By One 5-Second Network Blip

**Sam:** In Episode Four we learned to retry failed API calls after a timeout. Now watch what goes catastrophically wrong if you add retries WITHOUT cross-system idempotency! Your app calls NetSuite to create a thirty-two-thousand-dollar customer invoice. Five seconds later, your HTTP client hits a network timeout!

**Clara:** Stop right there! When an API call times out, your app is completely blind between two worlds. World A: the request died on the wire and NetSuite never saw it. World B: NetSuite received it, saved invoice number 901, and the reply got lost on the way back! If your retry worker simply calls Create Invoice again blindly, World B bills that customer ninety-six thousand dollars across three duplicate invoices!

### Act 2: The Numbered Check Stub: Deterministic Keys Saved Before Calling

**Sam:** You cannot wrap Postgres and NetSuite inside one single database transaction! So how do we make retries completely harmless across two separate systems?

**Clara:** Attach a unique numbered check stub BEFORE mailing the check! Step one: inside your own Postgres database, generate and save ONE stable deterministic key on the order row. Like inv_order_8412, BEFORE the first API call ever leaves your server. Step two: send that exact key on the external API call.

**Sam:** Catch this huge AI bug! Sometimes an AI agent calls uuid.v4() INSIDE the retry function! That prints a brand-new check number on every retry attempt, defeating idempotency completely! The key MUST live in Postgres first or derive deterministically from your immutable order ID.

### Act 3: Two Vendor Patterns: Header Keys vs. External ID Upsert

**Sam:** Stripe, Adyen, and modern payment APIs support an explicit Idempotency-Key HTTP header natively. What about Salesforce, NetSuite, or HubSpot where there is no Idempotency-Key header?

**Clara:** Use the vendor's External ID UPSERT field! Almost every enterprise CRM and ERP lets you define a unique custom field called external_id and call an UPSERT endpoint instead of blind POST Create. First call sends external_id equals order_8412 and creates the record. Retry sends external_id equals order_8412 again, and Salesforce or NetSuite recognizes the stub and updates in place instead of spawning a clone!

**Sam:** And if a rusty legacy API has neither headers nor UPSERT, put your unique reference token inside the vendor's memo or reference field. And have retries query by that reference token before inserting.

### Act 4: AI Default Trap vs. Deterministic Key Architecture

**Clara:** Before going live, run the double-send test against your vendor sandbox: invoke your exact sync worker TWICE in a row for the exact same order ID. Open NetSuite or Salesforce sandbox and verify ONE single invoice exists, never two.

**Sam:** Smart edge case: Stripe expires Idempotency-Key caches after twenty-four hours! That is why our local Postgres table ALSO stores the returned stripe_invoice_id the instant a write succeeds. If a job accidentally replays three days later, our own database sees stripe_invoice_id is already populated and stops before even dialing Stripe!

**Clara:** Even better, storing that exact deterministic key on BOTH sides lets Finance reconcile every row in seconds! When an auditor asks which internal approval produced NetSuite invoice 901, one single shared key ties both systems together permanently.

### Act 5: Save The Stub Before You Mail The Check

**Sam:** Never pair retries with blind POST creates. Save one deterministic key in Postgres before calling out, reuse that exact key on every retry, and use vendor UPSERT endpoints.

**Clara:** Now what if our server crashes right AFTER saving to Postgres and BEFORE sending the call to Salesforce at all? Next in Episode Nine: the Dual-Write Trap and the Outbox Pattern in plain English!
