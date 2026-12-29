# S05 Ep 03: API Keys, OAuth Apps & Dedicated Service Accounts

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 1 · Postal Protocols & Auth Contracts)  
> **Mental Model:** Personal Employee Badges vs. Scoped Courier Passports  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A senior Finance analyst leaves the company on Friday afternoon. At 5:01 PM, IT suspends her Okta account, instantly killing six automated Salesforce, Slack, and NetSuite integrations that ran under her personal OAuth token.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders connect corporate integrations using their own personal admin login or generate one master god-mode API key hardcoded in a .env file that never rotates.
- **Production Rule:** Provision a dedicated, non-human Integration Service Account or OAuth Client Credentials app scoped to the exact minimal read/write permissions required, store credentials exclusively in a cloud Secrets Manager, and calendar-schedule automated rotation.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit how our integration authenticates to every third-party SaaS system: confirm zero personal employee logins are used, list the exact least-privilege OAuth scopes requested, confirm secrets load from a managed Secrets Manager rather than committed .env files, and document how token refresh and 90-day rotation work without downtime.
```

### Architecture / InfoSec Review Question

> If the builder who created this integration leaves the company tomorrow, will the integration keep running safely, and what is the maximum blast radius if its API token leaks?

### Drop-In `AGENTS.md` Rule

- **S05-03:** Never authenticate production integrations under a personal employee account or wildcard admin API key; provision dedicated least-privilege service accounts or OAuth Client Credentials stored in a Secrets Manager with rotation.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: 5:01 PM Friday: One Employee Resigns And Six Automations Die

**Sam:** Picture Friday at five PM. Maya, a sharp Revenue Ops lead, wraps up her final day before starting a new job. At five-oh-one, IT disables her Okta and Salesforce accounts as required by SOC2 offboarding policy. By five-oh-five, six critical billing, Slack, and ERP automations crash across the whole company!

**Clara:** Classic personal-badge outage! Six months earlier, Maya clicked 'Connect with Salesforce' using her own personal admin badge. Worse yet, while she worked there, those scripts carried her FULL super-admin permissions. Meaning any bug inside a tiny Slack bot could theoretically delete every customer record in Salesforce!

### Act 2: Three Ways Systems Authenticate: Static Keys, OAuth & Service Accounts

**Sam:** When I open vendor API docs, I see static API keys, OAuth user login tokens, and OAuth Client Credentials or Service Accounts. Translate the security difference in thirty seconds.

**Clara:** Think of a Static API Key as an unmarked brass house key that never expires until manually changed. If it lands in a log or Git commit, anyone holds the house key forever. User OAuth acts as a personal employee badge. Great when a human logs in to act as themselves, terrible for background company syncs because it dies when that person leaves.

**Clara:** OAuth Client Credentials and Dedicated Integration Service Accounts are Scoped Courier Passports. They belong to the APPLICATION, never a human, issue short-lived tokens that auto-refresh every sixty minutes. And carry an exact stamp of which doors they may open.

### Act 3: Least-Privilege Scopes & Naming Your Integration Clearly

**Sam:** When setting up a Salesforce Connected App or Slack Bot, there is a big scary list of fifty permission checkboxes called scopes. It is SO tempting to just check 'Full Admin Access' so errors stop popping up!

**Clara:** InfoSec rejects wildcard admin scopes on sight! Request ONLY the exact actions your app performs: for example, read Opportunities and create Draft Invoices, with ZERO delete permissions and ZERO access to HR compensation objects. Also name the service account clearly, like svc-billing-sync-prod. So every edit in the Salesforce audit log shows clearly WHICH bot touched the row instead of blaming Maya!

### Act 4: Secrets Managers & Zero-Downtime 90-Day Rotation

**Sam:** Where should the client secret or API key sit at runtime, and how do we rotate it every ninety days without dropping live orders?

**Clara:** Store every integration secret in a managed cloud Secrets Manager like AWS Secrets Manager or GCP Secret Manager, NEVER hardcoded in Git or pasted into Slack. To rotate with zero downtime, use overlap rotation. Generate Key Two in the vendor portal, update your vault and deploy, confirm traffic uses Key Two, and THEN revoke Key One.

**Sam:** And here is a five-minute SOC2 habit IT loves: keep one tiny integration inventory table listing each service account name. That app uses it, its exact scopes, its owner team email. And its next ninety-day rotation date. During annual audits, you export that one table and pass in minutes!

**Clara:** Notice that owner detail: tie every service account alert to a shared team alias like revops-alerts@company.com, never one person's inbox. That way key expiry warnings still get answered when someone is on vacation!

### Act 5: The Offboarding Immunity Test

**Sam:** Run the Friday five PM test on every automation you own: if IT disables MY personal login right now, does any production sync break? If yes, migrate it to a scoped service account before launch!

**Clara:** Your courier now carries a valid, scoped passport. Next in Episode Four: what happens when your courier drives too fast and hits HTTP 429 Rate Limits!
