# S15 Ep 08: Capstone Ch 08: Multi-Subsidiary Postgres RLS & Automated Cross-Tenant 403 Tests

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 2 · Core Data Vault, Security, Async Workers & dbt)  
> **Mental Model:** Steel Bank Vault Partitions Where Your Badge Physically Unlocks Only Your Subsidiary's Drawer  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Meridian Global operates twelve separate legal entities across the US and Europe, including strict German subsidiary boundaries. Clara and Sam wire Postgres FORCE ROW LEVEL SECURITY, a NOBYPASSRLS application role, tenant-prefixed Redis/S3 keys, and automated CI cross-entity tests.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Filtering queries manually with `WHERE subsidiary_id = ...` across 40 endpoints while connecting as the Postgres superuser, guaranteeing one forgotten clause leaks German contracts to US users.
- **Production Rule:** Enable and `FORCE ROW LEVEL SECURITY` on every subsidiary-scoped table, connect the app exclusively as a `NOBYPASSRLS` role, set `SET LOCAL app.subsidiary_id` inside each request transaction strictly from verified Okta SSO claims, prefix S3 and Redis keys by subsidiary, and fail CI if cross-entity tests ever leak a byte.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Write Meridian Global's `002_rls_isolation.sql` migration and FastAPI transaction middleware: create a `NOBYPASSRLS` app role, apply `ENABLE` + `FORCE ROW LEVEL SECURITY` across all subsidiary tables including `contract_chunks` (`pgvector`), bind `SET LOCAL app.subsidiary_id` strictly from server-verified SSO sessions, and write a pytest suite proving US users receive zero German rows and HTTP 403 on direct ID guesses.
```

### Architecture / InfoSec Review Question

> If a future engineer forgets a `WHERE subsidiary_id` filter on a brand-new search endpoint, does PostgreSQL itself refuse to return rows from another Meridian legal entity?

### Drop-In `AGENTS.md` Rule

- **S15-08:** Enforce multi-entity isolation inside PostgreSQL using `ENABLE` + `FORCE ROW LEVEL SECURITY` with a `NOBYPASSRLS` runtime role, `SET LOCAL` session context from verified SSO claims, tenant-prefixed S3/Redis keys, and automated CI cross-tenant zero-leak tests.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Manual WHERE Clauses Fail Inside Real 12-Country Enterprises

**Clara:** Welcome to Chapter Eight! Meridian Global runs twelve legal subsidiaries across the United States and Europe. A regional procurement buyer in Chicago must NEVER see confidential union pricing or supplier contracts belonging to Meridian GmbH in Frankfurt! If you rely on developers remembering `WHERE subsidiary_id = current_user` across eighty API routes, one tired Friday commit leaks confidential German contracts!

**Sam:** Hold this mental model: Steel Vault Partitions Inside The Bank Where Your Employee Badge Physically Unlocks ONLY Your Subsidiary's Drawer! Even if a teller asks for every folder in the room, the locked drawers never budge!

### Act 2: Step 1: Create A Dedicated NOBYPASSRLS Runtime Role (Never Connect As Superuser!)

**Sam:** Watch out for the number-one Postgres RLS trap AI coding tools miss every single time! By default, your app connects as the database owner or `postgres` superuser. Superusers silently BYPASS every Row-Level Security policy without throwing a single warning!

**Clara:** Fix that cleanly with a strict Role Split! CI migrations run under a privileged `meridian_migrator` role. Our live FastAPI backend connects ONLY as `meridian_app`, created explicitly with `NOSUPERUSER` and `NOBYPASSRLS`! Then we run BOTH `ENABLE ROW LEVEL SECURITY` and `FORCE ROW LEVEL SECURITY` on every single Meridian table!

### Act 3: Step 2: Bind SET LOCAL Inside Every Request Transaction (Safe With PgBouncer!)

**Clara:** Now wire our middleware carefully for connection pooling! Never use global session `SET`, or one user's subsidiary context can accidentally linger on a pooled database connection for the next request! Inside every request's database transaction, FastAPI runs `SET LOCAL app. sub_id` using ONLY the verified Okta SSO session claim, NEVER a header or URL parameter sent by the browser! The instant the transaction commits, `SET LOCAL` vanishes cleanly!

**Sam:** What about Meridian's Global CFO who legitimately audits all twelve entities? Our RLS policy reads an allowed list from verified Okta SSO group claims: regional buyers get one entity ID, while Global Finance gets the audited list cleanly without disabling RLS!

### Act 4: Step 3: Don't Forget Adjacent Stores! (pgvector, S3 Keys & Redis Prefixes)

**Sam:** Database rows are only half the battle! What about our adjacent storage layers? Because our `pgvector` AI chunks live inside the EXACT same Postgres database with `subsidiary_id` attached, the exact same `FORCE RLS` policy shields every single AI vector search automatically!

**Clara:** And in Object Storage and Redis, we enforce a strict mandatory tenant prefix on every single key: `sub_de/contracts/doc_44. pdf` in S3 and `sub_de:renewals:q3` in Redis! Zero shared global cache keys can ever hand a German summary to a Chicago browser!

### Act 5: Step 4: Automated CI Cross-Tenant Zero-Leak Proof On Every Pull Request

**Clara:** Never trust security policies on faith! Add `test_rls_isolation. py` directly into Gate Four of our GitHub Actions CI pipeline! On every Pull Request, pytest seeds one US contract and one Frankfurt contract, then logs in as our Chicago buyer. The test lists all rows and guesses the German UUID directly, asserting ZERO German rows and clean HTTP 403! If anyone accidentally drops an RLS policy or connects as superuser, CI turns bright red immediately!

**Sam:** Hand that green CI test proof to InfoSec during Chapter Twenty-One's live review, and watch every cross-tenant anxiety vanish in ten seconds flat!

### Act 6: Chapter 08 Locked: Steel Subsidiary Vault Walls Verified On Every PR

**Clara:** Chapter Eight is locked! Every Meridian table, vector chunk, S3 bucket prefix, and Redis key now sits behind verified steel subsidiary walls tested automatically on every PR! Next up in Chapter Nine: wiring Meridian's Okta OIDC SSO login, `HttpOnly` cookies, RBAC authorization matrix, and sixty-second employee offboarding!

**Sam:** Grab `002_rls_isolation. sql` and our CI isolation test inside the Chapter Eight study guide! See you in Chapter Nine!
