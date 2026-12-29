# S05 Ep 01: Why Enterprise Integrations Break Silently At 2 AM

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 1 · Postal Protocols & Auth Contracts)  
> **Mental Model:** The Armored Postal Network & Customs Slips  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

A quick AI-built sync connecting Salesforce closed-won deals to NetSuite invoices runs smoothly for three weeks, then silently drops 140 customer invoices overnight after a minor field rename, leaving Finance chasing $420,000 in missing billings at month-end.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ask an AI tool to write a direct script copying records from Salesforce to NetSuite with zero schema validation, zero retry queues, and empty catch blocks that hide failed syncs for weeks.
- **Production Rule:** Treat every cross-system integration as an Armored Postal Network with four guarantees: explicit source-of-truth ownership per field, typed payload contracts, durable retry + dead-letter queues, and daily reconciliation counts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before writing our Salesforce-to-NetSuite integration, document our four reliability contracts: which system owns each field, how schema changes fail loudly instead of silently, how failed records enter a dead-letter queue with alerts, and how a nightly count check proves zero dropped records.
```

### Architecture / InfoSec Review Question

> If the downstream ERP returns HTTP 503 for twenty minutes at 2 AM, where do failed deal records sit and how does Ops know they were recovered?

### Drop-In `AGENTS.md` Rule

- **S05-01:** Never build fire-and-forget cross-system sync scripts; enforce explicit field ownership, schema validation, durable retry plus dead-letter queues, and automated daily count reconciliation.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Silent $420K Sync Failure Nobody Noticed Until Month-End

**Sam:** Welcome to Series Five: Enterprise Integrations, APIs, Webhooks, ERP, and CRM Glue! Almost no internal corporate app lives on an island. Within two weeks, leadership asks you to connect it to Salesforce, NetSuite, Workday, Slack, or SharePoint.

**Sam:** Last month, a RevOps manager used an AI coding agent to connect Closed-Won Salesforce opportunities straight into NetSuite draft invoices. It worked smoothly for twenty days. Then a Salesforce admin renamed one dropdown value from 'Annual' to 'Annual-Upfront'. For eleven straight days, one hundred forty invoices totaling four hundred twenty thousand dollars vanished without a single alert!

**Clara:** Welcome to the Armored Postal Network and Customs Slips. Every SaaS tool inside your company is a separate sovereign country with its own language, office hours, and strict border guards. Naive scripts toss unsealed letters over the fence and walk away assuming delivery succeeded.

### Act 2: Four Reasons Point-To-Point Glue Snaps In Real Enterprises

**Clara:** Enterprise integrations rarely break because of complex math. They break for four mundane reasons every single week. First: another department renames a picklist field in Salesforce without telling you. Second: NetSuite takes a twenty-minute maintenance nap at two AM.

**Sam:** Third: the employee whose OAuth login wired the script leaves the company and Okta kills their account. Fourth: the AI coding tool wrapped the API call in a generic try-catch block that swallowed HTTP 400 errors and logged nothing!

**Clara:** Zero tracking numbers, zero signed delivery receipts, and zero returned-mail desk! So Finance thinks everything arrived until cash goes missing at month-end.

### Act 3: The Four Armored Postal Guarantees Every Integration Needs

**Sam:** How do we turn fragile glue into an Armored Postal Network that sleeps peacefully through two AM maintenance windows?

**Clara:** Build four guarantees into EVERY corporate integration. Guarantee one: declare one System of Record per field. Salesforce owns Opportunity Amount; NetSuite owns Invoice Status. Never let two systems randomly overwrite the same field in both directions.

**Clara:** Guarantee two: validate every incoming payload against a strict typed customs slip so unexpected renames fail LOUDLY and page Ops in sixty seconds. Guarantee three: push every sync job through a durable retry queue with a Dead-Letter Queue so two AM outages auto-recover at two-thirty. Guarantee four: run a five-line daily reconciliation check comparing source counts against destination counts.

### Act 4: AI Default Trap vs. Loud, Recoverable Integration Design

**Sam:** Notice how freeing that mindset is! You are NOT trying to make external SaaS APIs never fail; Salesforce and NetSuite WILL hiccup. You are designing your postal bridge so failures shout loudly, hold the envelope safely in a dead-letter tray, and replay cleanly once the road reopens.

**Clara:** Over the next seventeen episodes of Series Five, we will walk through every piece of this postal network. API styles, service accounts, rate limits, pagination, webhooks, idempotency, schema drift. And when to use iPaaS tools like Workato versus writing custom code.

**Sam:** Picture how calm Finance feels when a tiny bot posts one line in Slack every morning at eight AM. '42 closed deals in Salesforce, 42 draft invoices in NetSuite, zero gaps.' If Salesforce says 42 and NetSuite says 39, Ops fixes three rows by eight-fifteen instead of hunting down missing cash three weeks later!

### Act 5: Your Pre-Integration Contract Checklist

**Sam:** Before prompting your AI tool to connect any two corporate systems, require four explicit answers in writing. Field ownership map, strict payload validation, durable DLQ retries, and a nightly count check.

**Clara:** Never toss an unsealed envelope over a corporate fence again. Next up in Episode Two: decoding REST, GraphQL, SOAP, and Bulk APIs in plain English!
