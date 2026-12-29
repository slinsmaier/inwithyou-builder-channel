# S04 Ep 17: Masking PII When Exporting App Data to BI Tools

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 4 · Governance, Metrics & Handoff)  
> **Mental Model:** Redacted Statistical Copy for the Reading Room  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

An Operations team syncs its live customer app straight into Looker so analysts can plot regional trends, accidentally copying 40,000 customer home addresses, phone numbers, and personal emails into a BI tool open to 300 employees.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run `SELECT *` syncs copying entire operational user tables (emails, phones, home addresses, medical notes) straight into shared BI warehouses where hundreds of analysts can browse and download raw PII.
- **Production Rule:** Sync strictly from curated non-PII reporting Views: drop direct identifiers (`name`, `email`, `phone`, `address`), replace raw user IDs with keyed/salted hashes or opaque UUIDs for cohort joins, and generalize sensitive fields (birth year instead of exact DOB; 3-digit zip instead of street).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create a dedicated `analytics_safe` Postgres schema containing curated Views that exclude all direct PII columns (email, name, phone, address, free-text notes), preserve opaque UUIDs for counting/cohort joins, and verify our BI read-only role can ONLY query `analytics_safe`.
```

### Architecture / InfoSec Review Question

> When your app exports data to corporate BI or analytics tools, which exact columns leave the operational database, and how are personal identifiers stripped or masked?

### Drop-In `AGENTS.md` Rule

- **S04-17:** Never sync raw operational tables with `SELECT *` to BI tools; expose strictly allowlisted non-PII SQL Views in an `analytics_safe` schema using opaque IDs and generalized attributes.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The One 'SELECT *' Sync That Exposed 40,000 Home Addresses

**Sam:** Your internal customer app has tight SSO, RBAC, and Row-Level Security inside Postgres. Then Marketing asks to chart monthly signups by state in Looker. A builder hooks up Fivetran with default settings and syncs the entire users table.

**Sam:** Overnight, forty thousand customer names, phone numbers, and home addresses sit inside a company BI tool accessible to three hundred employees and summer interns! How do analysts chart trends without seeing personal identities?

**Clara:** Analysts counting orders by state almost NEVER need someone's home address or personal email. Always hand the National Archive reading room a cleanly redacted statistical copy, NEVER the raw vault ledger.

### Act 2: Four Simple PII Masking Moves Every Builder Should Know

**Clara:** Four effortless moves cover ninety-nine percent of corporate analytics exports. Move one: Drop direct identifiers completely. Never include full name, personal email, phone number, street address, or SSN inside BI reporting views.

**Sam:** Wait: if we drop customer names and emails, how can BI still count unique repeat buyers and build retention cohorts? That is Move two: Opaque IDs! Keep a random UUID or keyed hash like user_analytics_id so analysts join orders cleanly without knowing who the person is.

**Clara:** And Move three: Generalize quasi-identifiers. Export Country and State instead of street address, Birth Year instead of exact date of birth, and salary band instead of exact dollar pay. Plus Move four: NEVER sync messy free-text support notes into BI, because humans constantly paste phone numbers and credit cards into comment boxes!

### Act 3: Allowlist Views Beat Blocklist Syncs Every Single Time

**Clara:** Never configure a BI connector using a blocklist like 'sync every column except SSN'. Three months later, someone adds a home_phone column to the users table and Fivetran happily copies it into Looker automatically! Always build an explicit Allowlist SQL View inside an analytics_safe schema naming ONLY the six approved columns.

**Sam:** With an Allowlist View, new sensitive columns added to production stay strictly locked out of BI until a human explicitly reviews and approves exposing them.

### Act 4: Pseudonymized vs. Truly Anonymous (GDPR Reality Check)

**Sam:** Quick Privacy Officer check: if I replace user_email with a hashed analytics ID, does GDPR treat that table as fully anonymous now?

**Clara:** Great catch! Replacing an email with a hashed ID is called Pseudonymization, NOT full Anonymization. Because your company still holds the lookup table connecting that ID back to a person, GDPR still governs it. True anonymization requires irreversible aggregated rollups like 'total weekly orders per state' with minimum group sizes above five people.

### Act 5: Keep Your Staging & Dev Databases 100% Free of Real PII Too

**Clara:** One bonus habit InfoSec adores: NEVER dump a copy of live production customer tables into your staging database or laptop to debug a chart bug. Generate realistic synthetic seed data using libraries like Faker so zero real employee or customer PII ever leaves production.

**Sam:** AI coding agents write a thousand realistic synthetic test rows in five seconds with zero privacy risk, instant repeatable local tests, and full InfoSec peace of mind!

### Act 6: Your Safe BI Export View Prompt

**Clara:** Run this check before connecting any BI dashboard or warehouse sync to your app. Create an analytics_safe Postgres schema exposing strictly allowlisted SQL Views with all direct PII and free-text notes stripped. Keep opaque UUIDs for cohort joins, generalize dates and locations, and restrict our BI role solely to that schema.

**Sam:** Clean analytics with zero privacy leaks across every dashboard. Next up is our Series Four finale, Episode Eighteen: the Day-One Analytics-Ready App Checklist that makes Data Engineering and Finance love every tool you ship.
