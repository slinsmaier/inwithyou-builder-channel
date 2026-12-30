# S05 Ep 16: Surviving Schema Drift When a SaaS Vendor Renames a Field

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 3 · Legacy Bridges, iPaaS & Governance)  
> **Mental Model:** The Universal Travel Plug Adapter Between Two Grids  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A third-party vendor upgrades its webhook payload renaming amount to total_amount_cents, silently breaking 14 separate files inside an internal app because vendor field names were scattered everywhere across business logic.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders copy raw external SaaS JSON shapes (like sfdc_Account_Status__c or stripe_amount) straight through frontend components, database columns, and business rules so one vendor rename breaks dozens of files.
- **Production Rule:** Isolate every external SaaS dependency behind a single Adapter (Anti-Corruption) module that pins an explicit API version, validates inbound JSON with strict runtime schemas (Zod/Pydantic), and translates external names into clean internal domain objects in ONE file.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Refactor our external vendor integration behind one strict Adapter module: pin the exact vendor API version header, validate every inbound/outbound payload with Zod or Pydantic (ignoring harmless new optional fields while alerting loudly on missing required fields), and map vendor field names into clean internal domain types so zero vendor keys leak into our core app.
```

### Architecture / InfoSec Review Question

> If Salesforce renames a custom field or Stripe deprecates an API version next quarter, how many files in your codebase break and how fast do you detect it?

### Drop-In `AGENTS.md` Rule

- **S05-16:** Never scatter raw third-party SaaS field names across core business logic; pin explicit vendor API versions and translate all external JSON at the border inside one schema-validated Adapter module.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: One Field Rename In A Vendor Webhook Broke Fourteen Files At Once

**Sam:** Six months after launching our app cleanly, our logistics vendor rolled out API version three and renamed one field from ship_cost to shipping_amount_cents! Because our AI agent had pasted ship_cost straight into fourteen different React components, SQL queries, and email templates, half our app crashed showing NaN dollars!

**Clara:** Picture plugging your laptop into an overseas hotel wall! You do NOT rewire your laptop's internal motherboard to match European outlets. You snap ONE tiny five-dollar travel plug adapter right at the wall! In software architecture, engineers call that single border file an Adapter or Anti-Corruption Layer.

### Act 2: The Single-File Adapter Boundary: Keep Vendor Jargon At The Door

**Clara:** Place ONE adapter file at the border of each external vendor, like integrations/salesforce_adapter.ts. Every messy Salesforce name like Enterprise_Tier__c or NetSuite internalId enters that single file, gets validated, and exits as your clean internal word like customer.tier or invoice.amountCents.

**Sam:** When Sales Ops renames Enterprise_Tier__c next winter, you open ONE single file, change ONE mapping line, run your unit test, and deploy in five minutes! Zero hunt across fourteen UI and database files!

**Clara:** Wait until you see the bonus prize of a clean Adapter! Two years later, Procurement switches your company from SendGrid to Postmark, or HubSpot to Salesforce. Because your core app only speaks clean internal domain objects, you swap ONE adapter file at the door without touching a single business rule or React screen!

### Act 3: Strict Border Validation: Ignore Safe Additions, Catch Missing Required Fields

**Sam:** Wait: what if Stripe adds a harmless brand-new optional field called loyalty_badge to its JSON webhook next month? Should our strict validator reject the whole webhook because an unknown field showed up?

**Clara:** Never break on harmless new additive fields! Configure your Zod or Pydantic border schema to IGNORE unknown extra keys safely. Meanwhile, failing LOUDLY into your Dead-Letter Queue whenever a REQUIRED field goes missing or flips from an integer to null. And ALWAYS pin an explicit vendor API version header, like Stripe-Version 2026-01-01 or Salesforce v61.0, so vendor upgrades never surprise you overnight!

**Sam:** And drop five real anonymized vendor JSON payloads right into a tiny adapter unit test! Any time a vendor emails a breaking API changelog, paste the new sample JSON into your test. Watch exactly which mapping line turns red, fix that ONE line, and ship calm!

### Act 4: AI Default Trap vs. Version-Pinned Adapter Architecture

**Sam:** And route every vendor's API deprecation changelog newsletter straight to that shared team alias like revops-alerts@company.com! Vendors give twelve months of warning before retiring pinned versions, IF someone actually reads the notice.

**Clara:** Twelve months of calm notice plus a single-file adapter turns scary vendor upgrades into a boring twenty-minute Tuesday ticket.

**Clara:** When your Zod or Pydantic adapter catches a missing required field, log the exact field name, vendor name, and HTTP status code without dumping raw customer PII. On-call diagnoses the exact vendor change in thirty seconds flat!

**Sam:** Even better, your AI coding agent loves clean single-file adapters! Whenever you add a new Salesforce field, you only attach ONE small adapter file to your context window instead of stuffing fourteen UI screens into the prompt.

### Act 5: Plug Every Vendor Through One Adapter

**Sam:** Keep external vendor jargon strictly at the border: one pinned version, one Zod or Pydantic schema check, one adapter translating into clean internal names.

**Clara:** Now how do you test all of these retries, webhooks, and adapters safely in CI without ever charging a real credit card or emailing a real customer? Next in Episode Seventeen!
