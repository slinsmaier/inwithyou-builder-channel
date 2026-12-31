# S11 Ep 11: The Single Missing WHERE Clause That Showed Rival A's Pipeline to Rival B

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Multi-Tenant Isolation & RLS Failure)  
> **Mental Model:** NTSB Black-Box Investigation of Shared Bank Vaults Relying Only on Clerks Reading Folder Stickers  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

A B2B partner portal adds a quick new 'CSV Export' route for enterprise accounts. In 79 existing routes, developers remembered to add `WHERE tenant_id = session.tenantId`. On route 80, an AI autocomplete forgot that single filter, and Rival B downloads Rival A's entire pricing pipeline! Clara and Sam open the black box and lock multi-tenant isolation physically inside Postgres with `FORCE ROW LEVEL SECURITY`.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Relying on developers and AI coding tools to manually remember `WHERE tenant_id = $1` across 80 separate API routes while connecting to Postgres as a superuser role.
- **Production Rule:** Enforce `ENABLE` and `FORCE ROW LEVEL SECURITY` on every multi-tenant table in Postgres, connect via a dedicated `NOBYPASSRLS` application role, set `SET LOCAL app.tenant_id` per transaction exclusively from the verified SSO session, prefix every Redis/S3 key with `tenant_id`, and ship automated cross-tenant zero-leak CI tests.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our multi-tenant database and API layer for cross-tenant leakage. Enable `ENABLE` + `FORCE ROW LEVEL SECURITY` on every tenant-scoped table, verify our app DB user has `NOBYPASSRLS`, bind `app.tenant_id` strictly from verified server sessions, and write a CI test asserting Tenant B gets zero rows from Tenant A even if an app query omits `WHERE`.
```

### Architecture / InfoSec Review Question

> If a future engineer or AI pull request forgets `WHERE tenant_id` on a new export or search endpoint, does Postgres `FORCE RLS` under a `NOBYPASSRLS` role still return zero cross-tenant rows?

### Drop-In `AGENTS.md` Rule

- **S11-11:** Never rely on manual `WHERE tenant_id` filters alone for multi-tenant isolation. Enforce Postgres `ENABLE` + `FORCE ROW LEVEL SECURITY` with a `NOBYPASSRLS` app role, derive tenant strictly from server SSO sessions, and test cross-tenant zero-leakage in CI.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box: Route 80 of 80 Leaks a Rival's Entire Pipeline

**Clara:** Welcome to Autopsy Eleven! Today we open the black box on the single fastest way for a B2B software app or partner portal to lose enterprise trust overnight: the Missing `WHERE tenant_id` Leak.

**Sam:** Black-box timeline: the team built seventy-nine rock-solid endpoints, and on EVERY SINGLE ONE they carefully wrote `WHERE tenant_id = session.tenantId`. On Friday, a PM asks for Route Eighty: a quick CSV export button! An AI coding tool writes a clean `SELECT * FROM deals WHERE status = 'open'` and simply forgets the `tenant_id` clause!

**Clara:** On Monday morning, Enterprise Customer B clicks Export CSV and opens a spreadsheet containing their fiercest competitor Customer A's active deals, discounts, and executive contacts! By noon, Legal is drafting a formal breach notification!

### Act 2: The Mental Model: Unlocked Vaults Trusting Sticky Notes

**Clara:** Picture our mental model: Storing Rival Clients' Contracts in One Unlocked Filing Cabinet and Hoping Clerks Always Read the Sticky Note! Asking humans and AI assistants to remember `WHERE tenant_id` across eighty endpoints, twenty reports, and ten background jobs guarantees an eventual slip. You only have to be right seventy-nine times and forget ONCE to trigger a reportable breach!

**Sam:** And watch out for the sneaky second mistake we catch in real audits! Even teams that turn on Postgres Row-Level Security often connect their app using the default `postgres` superuser or table-owner role, which SILENTLY BYPASSES RLS completely!

### Act 3: Forensic Evidence: Raw Export Route + Unprefixed S3 & Redis

**Sam:** Forensics also checked the side doors: S3 object uploads and Redis cache keys! If you store PDFs at `/uploads/invoice-44.pdf` or cache `/metrics/top` without prefixing `tenant_id` in the key path, cross-tenant leakage walks right out the side door even if SQL is locked!

**Clara:** Never accept `tenant_id` from a browser URL parameter or JSON request body either! Derive the caller's exact `tenant_id` strictly from the verified server-side SSO session cookie.

### Act 4: The 4-Bolt Postgres FORCE RLS Vault Architecture

**Clara:** Lock every multi-tenant app with four steel bolts! Bolt One: run BOTH `ENABLE ROW LEVEL SECURITY` and `FORCE ROW LEVEL SECURITY` on every single tenant table! Bolt Two: create a dedicated non-owner `app_runtime` Postgres role marked explicitly `NOBYPASSRLS` so nothing can ever skip the lock!

**Sam:** Bolt Three: inside each database transaction, run `SET LOCAL app.tenant_id` using ONLY the verified server SSO session, so connection poolers like PgBouncer never bleed one request's tenant context into the next! Bolt Four: prefix every S3 key and Redis cache key with `tenant:{id}:` automatically in your storage wrapper!

### Act 5: The Deliberately Broken Query Test in CI

**Sam:** Here is my favorite CI security test in the entire channel! Seed Tenant A and Tenant B into test Postgres, open a session as Tenant B, and DELIBERATELY run a bare `SELECT * FROM deals` with ZERO `WHERE` clause! If Postgres returns a single Tenant A row, the test fails loudly and blocks the merge!

**Clara:** Showing an enterprise CISO that exact automated CI test proof clears multi-tenant security questionnaires in five minutes flat.

### Act 6: 80 Manual Filters vs. Database-Enforced Steel Walls

**Sam:** Remember: multi-tenancy is NOT only for external B2B SaaS! Internal portals serving walled-off business divisions, M&A deal rooms, or regional EU vs. US payroll need the exact same `FORCE RLS` steel walls!

**Clara:** Keep `WHERE tenant_id` in your queries for clarity, and lock `FORCE RLS` in Postgres so one human slip can never open another client's vault.

### Act 7: Autopsy Closed: Enforce FORCE RLS, NOBYPASSRLS & Negative CI Tests

**Sam:** Enforce `ENABLE` and `FORCE ROW LEVEL SECURITY` via a `NOBYPASSRLS` role, set `SET LOCAL app.tenant_id` from server SSO, prefix Redis and S3 keys, and assert zero leaks on bare `SELECT *` in CI!

**Clara:** Grab our Case 11 Multi-Tenant Isolation Checklist in the guide. Next in Autopsy Twelve, we open the black box on a Daylight Saving Time bug that double-billed Europe while silently skipping APAC renewals!
