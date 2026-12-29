# S05 Ep 02: REST, GraphQL, SOAP & Bulk APIs in Plain English

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 1 · Postal Protocols & Auth Contracts)  
> **Mental Model:** Standard Mail, Custom Packing Lists, Registered Seals & Freight Trucks  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

A RevOps builder connects an AI script to Salesforce's single-record REST API to refresh 80,000 customer accounts overnight, burning the company's entire daily API quota by 3 AM and locking every other sales tool out of Salesforce until noon.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI coding tools default to single-record REST loops for every integration task, burning 80,000 individual API calls for a batch sync instead of using the vendor's Bulk API.
- **Production Rule:** Match the API style to the job: use REST for single real-time actions, GraphQL when modern vendors support tailored multi-object reads, SOAP XML strictly when legacy ERPs require it, and Bulk/Batch APIs whenever syncing >1,000 records.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before writing sync code against Salesforce, Workday, or NetSuite, check which official API matches our record volume: REST for real-time single records, GraphQL for selective nested reads, SOAP if required by legacy endpoints, or Bulk/Batch API for >1,000-row syncs, and calculate our daily vendor API quota consumption.
```

### Architecture / InfoSec Review Question

> How many vendor API calls per day will this integration consume against our shared corporate Salesforce or ERP quota, and why did you choose this API style?

### Drop-In `AGENTS.md` Rule

- **S05-02:** Never sync >1,000 enterprise records via single-record REST loops; check vendor daily API quotas first and use Bulk/Batch endpoints for high-volume backfills and nightly syncs.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: How One Overnight Sync Locked The Whole Sales Org Out Of Salesforce

**Sam:** Imagine walking into work at nine AM and discovering Slack, Marketo, and your billing app ALL stopped syncing with Salesforce! Why? Because overnight, a builder's AI script refreshed eighty thousand customer accounts using eighty thousand separate single-record REST calls. Burning the entire company's shared daily Salesforce API quota before sunrise!

**Clara:** That builder tried to move an entire warehouse across town by mailing eighty thousand individual postcards! Inside real enterprises, software vendors speak four distinct postal formats: REST, GraphQL, SOAP, and Bulk APIs. Knowing which vehicle to pick takes three minutes and saves you from breaking company quotas.

### Act 2: REST & GraphQL: Standard Envelopes vs. Custom Packing Lists

**Clara:** First up: REST, the everyday standard mail of the modern web used by Stripe, Slack, Jira, and most new SaaS apps. Each noun has a clean URL like slash invoices slash 42, and it hands back a fixed JSON box containing every field on that invoice. Simple, cacheable, and easy to debug.

**Sam:** Second: GraphQL, used by modern APIs like Shopify, GitHub, and Linear. Instead of calling three separate REST URLs and getting back ninety fields you ignore, GraphQL hands the clerk a custom packing list. 'Give me ONLY the customer name, their last three orders. And total spend in ONE single round trip.'

**Clara:** Great for selective nested reads when the vendor already offers GraphQL cleanly, yet never feel pressured to invent your own GraphQL server for a simple internal app. Plain REST covers ninety percent of internal APIs.

### Act 3: SOAP XML & Bulk Freight Trucks: Talking To Legacy ERPs

**Sam:** Third: SOAP! The moment a builder tries to integrate with Workday, SAP, or older NetSuite endpoints, the docs mention SOAP and WSDL XML files and everyone panics. What is SOAP in plain English?

**Clara:** SOAP is just older registered mail wrapped in verbose XML envelopes instead of tidy JSON, with a rigid printed rulebook called a WSDL listing every legal field. Nobody picks SOAP for brand-new tools, yet enterprise HR and finance giants still run reliably on it. When a vendor only offers SOAP, use an official SDK or approved connector rather than hand-crafting XML strings.

**Clara:** Fourth, and most important for preventing our Salesforce outage: Bulk or Batch APIs! Think of a Bulk API as an eighteen-wheel freight truck. Instead of eighty thousand separate REST postcards burning eighty thousand quota points. You pack all eighty thousand rows into ONE compressed CSV batch job, submit it in ONE API call. And poll until the warehouse finishes unloading!

### Act 4: AI Default Trap vs. Quota-Safe Selection

**Sam:** Why do AI coding agents almost always generate single-record REST loops? Because quickstart tutorials only show how to update ONE record! Give us a crisp row-count rule of thumb.

**Clara:** Under one hundred real-time records: single REST or GraphQL is clean and fast. Between one hundred and one thousand: use a vendor's composite or batch endpoint packing twenty to two hundred records per call. Above one thousand records or any nightly backfill: ALWAYS use the Bulk API!

**Sam:** One smart detail about Bulk APIs: a freight truck can still have three bad boxes inside! Always inspect the Bulk job's failed-rows CSV output when the job completes, route just those three bad rows to your dead-letter alert. And never blindly assume 200 OK on submission meant every single row succeeded.

### Act 5: Check The Vendor Quota Dashboard First

**Sam:** Before syncing any enterprise CRM or ERP, ask the platform admin one question: 'What is our shared daily API limit, and what percentage are we using today?' That two-minute Slack check prevents burning down Sales Ops overnight.

**Clara:** Now that you know which postal truck to load, who signs the delivery badge? Next in Episode Three: API Keys, OAuth Apps, and Dedicated Service Accounts!
