# S05 Ep 10: Salesforce & CRM Traps: Governors, Custom Fields & Sandboxes

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 2 · Reliability, Webhooks & Core Systems)  
> **Mental Model:** A Crowded City Hall Where Every Department Adds Signs  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A working Salesforce sync pushes straight into Production without testing in a Full Sandbox, hitting a hidden Sales Ops validation rule and firing an Apex Flow loop that emails 1,400 prospects twice.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI agents generate Salesforce code using standard textbook field names, test directly against Production, and ignore bidirectional update loops that trigger hidden Flows, Apex triggers, and validation rules.
- **Production Rule:** Inspect the company's live CRM object schema first (exact custom __c API names and active validation rules), develop and load-test strictly inside a Salesforce Sandbox, add an integration bypass/loop-breaker flag, and never hardcode CRM record IDs across environments.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before connecting our app to Salesforce or HubSpot: export our real Sandbox object metadata (including __c custom fields and required picklists), confirm zero hardcoded RecordType or User IDs across environments, build an echo-loop guard so our own updates do not re-trigger outbound syncs, and test every write against a Sandbox first.
```

### Architecture / InfoSec Review Question

> If Sales Ops adds a new required field or Apex automation in Salesforce next month, how do we prevent infinite sync loops and catch broken writes in Sandbox first?

### Drop-In `AGENTS.md` Rule

- **S05-10:** Never integrate against Production CRM directly or hardcode environment-specific CRM IDs; map real Sandbox custom field metadata, add bidirectional echo-loop guards, and test every CRM write inside a Sandbox.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: How One Innocent Sync Triggered 1,400 Duplicate Customer Emails

**Sam:** If you have never integrated with a ten-year-old corporate Salesforce or HubSpot org, brace yourself! Our AI agent generated super clean code updating the standard Account.BillingCity field. We pointed it straight at Production, ran it on fourteen hundred accounts. And five minutes later Marketing ran down the hall screaming because a hidden Salesforce Flow emailed all fourteen hundred prospects!

**Clara:** Picture your company's CRM as a Crowded City Hall where Sales, Marketing, Billing. And Legal have nailed hundreds of hidden alarms, custom rooms, and automated tripwires onto the walls over ten years. Touching one innocent field can fire five automations you did not know existed!

### Act 2: Trap 1 & Trap 2: Custom __c Fields & Hardcoded Environment IDs

**Clara:** Trap one: AI coding tools only know Salesforce's vanilla textbook field names. In real companies, core data lives in custom fields ending in underscore underscore c. Like Enterprise_Tier__c, with strict restricted picklist values and twenty active Validation Rules!

**Sam:** Trap two: hardcoded internal IDs! A builder copies a RecordType ID or Owner User ID out of Sandbox into code. The day you deploy to Production, Salesforce assigns a totally different eighteen-character ID and every single insert crashes with INVALID_CROSS_REFERENCE_KEY! Always look up IDs by stable DeveloperName or store them in environment config.

**Clara:** Watch Salesforce's famous governor limits too! Updating two hundred Account rows in one API batch fires every company Apex trigger on all two hundred rows at once. If a legacy trigger hits CPU or SOQL limits, shrink your batch size from two hundred down to twenty-five rows so Sales Ops automations breathe cleanly!

### Act 3: Trap 3 & Trap 4: Validation Rules, Governors & Infinite Echo Loops

**Sam:** Now explain Trap three: the bidirectional ping-pong loop! Suppose our internal app updates an Account in Salesforce. That triggers a Salesforce webhook back to our app saying 'Account updated!' Our app saves it and pushes it right back to Salesforce! In ten minutes, two servers bounce fifty thousand updates back and forth and burn the company's daily API quota!

**Clara:** Two clean guards stop ping-pong loops permanently! Guard one: remember our dedicated service account svc-app-sync from Episode Three? Make your webhook handler IGNORE any Salesforce change where LastModifiedById equals your own service account. And compare field hashes so you never write back when zero values actually changed! Guard two: coordinate with your Salesforce admin to check active Flows and Apex governor limits before updating large batches.

### Act 4: AI Default Trap vs. Sandbox-First CRM Integration

**Sam:** Honestly, the single highest-ROI move in any CRM integration is grabbing ten minutes with your Salesforce or HubSpot admin BEFORE writing code! Ask three questions: can we get a Partial or Full Sandbox, which Flows fire when we touch Account or Opportunity. And which custom fields are the true source of truth?

**Clara:** Pull the Sandbox's live Describe metadata JSON, hand that exact schema file to your AI coding tool so it never guesses field names. And run your full sync test in Sandbox before touching Production.

**Sam:** One quick calendar note for CRM builders: whenever IT refreshes a Salesforce Sandbox from Production, Sandbox passwords and connected-app secrets reset! Keep a five-minute Sandbox refresh checklist in your README so staging never stays dark after IT refreshes.

### Act 5: Respect The Crowded City Hall

**Sam:** Never test against Production CRM, never hardcode environment IDs, read live custom field metadata, and wire a self-echo loop guard.

**Clara:** CRM City Hall is cleared. Next in Episode Eleven: stepping inside the Finance Vault to integrate safely with NetSuite, SAP, and Workday ERPs!
