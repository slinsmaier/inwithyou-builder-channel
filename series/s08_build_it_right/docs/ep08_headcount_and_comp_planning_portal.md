# S08 Ep 08: Blueprint 08: Headcount & Compensation Band Planning Portal

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Finance & Operations Blueprints)  
> **Mental Model:** Locked Department Safes Inside The Corporate Treasury  
> **Target Runtime:** ~7.0 min

---

## 1. The Workplace Incident

Every annual planning cycle, 40 department heads email giant Excel spreadsheets full of employee salaries and proposed hires back and forth until one wrong reply-all leaks executive pay and two VPs double-book the exact same headcount slot. Clara and Sam architect a Tier 3 secure Headcount & Comp Planning Portal: Postgres FORCE RLS by reporting tree, ACID headcount-slot locking, zero salary fields in logs or Redis, soft-delete audit history, and Outbox sync to Workday.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders email salary spreadsheets or build an internal web app checking manager hierarchy only in React UI, caching salary rows in shared Redis, logging request bodies, and running non-atomic budget checks that allow double-booking headcount slots.
- **Production Rule:** Classify headcount and compensation strictly as Tier 3 Restricted: enforce Postgres ENABLE + FORCE ROW LEVEL SECURITY over reporting-tree membership via a NOBYPASSRLS role, lock department budget pools inside ACID SELECT FOR UPDATE transactions, store all pay in BIGINT cents with zero salary PII in logs or Redis, preserve 7-year history via ON DELETE RESTRICT + archived_at, and push approved requisitions to Workday/Greenhouse via an Outbox table.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Architect our Tier 3 Headcount & Comp Planning Portal: five normalized Postgres tables (org_nodes, budget_pools, headcount_reqs, comp_proposals, approval_audit) with BIGINT cents and ON DELETE RESTRICT, Postgres FORCE ROW LEVEL SECURITY scoped to verified Okta SSO reporting-tree membership, ACID SELECT FOR UPDATE budget-slot reservation preventing concurrent over-hiring, PII-scrubbed structured logs with zero Redis caching of pay fields, and a transactional Outbox worker syncing approved reqs to Workday.
```

### Architecture / InfoSec Review Question

> If an Engineering Director guesses another VP's requisition UUID in the browser address bar, what database-level control blocks access, and what stops two managers from approving two hires against the last single budget slot simultaneously?

### Drop-In `AGENTS.md` Rule

- **S08-08:** Treat compensation and headcount planning strictly as Tier 3 Restricted: enforce Postgres FORCE RLS by verified org hierarchy, lock budget slots inside ACID transactions, keep pay fields out of logs and shared caches, use ON DELETE RESTRICT for pay-equity audits, and sync HRIS systems via transactional Outbox queues.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Killing The Terrifying Salary Spreadsheet

**Clara:** Welcome to Episode Eight of Build It Right! Today we build one of the highest-sensitivity internal tools any company owns: a Headcount, Requisition, and Compensation Band Planning Portal for Finance and People Ops.

**Sam:** Every October, Finance emails forty massive Excel workbooks packed with current employee salaries, equity bands, and open hire slots to forty department heads! Last year one manager hit reply-all with the wrong tab unlocked, nearly leaking VP pay! On top of that, two directors simultaneously hired against the exact same final engineering headcount slot!

**Clara:** Picture our mental model: Locked Department Safes Inside The Corporate Treasury. Each director's key ONLY opens their own department safe, never a peer's safe. Every headcount voucher is a numbered physical token inside the Treasury ledger that cannot be spent twice!

### Act 2: Layer 1: Tier 3 Classification & Five Normalized Ledger Tables

**Sam:** Step One: classify this entire portal as Tier 3 Restricted HR and Financial Data! In scope for V1: annual department budget pools, requisition requests, approved comp-band lookups, multi-tier Finance plus HR sign-off. Clean push of approved reqs into Workday or Greenhouse. Strictly OUT of scope: payroll execution, freeform AI salary chat, or emailing raw salary CSVs!

**Clara:** Model five crisp normalized Postgres tables! Table One: org_nodes mapping reporting trees synced nightly from Okta and Workday. Table Two: budget_pools holding each department's approved headcount count and total dollars in integer BIGINT cents. Table Three: headcount_reqs tied by FOREIGN KEY to a budget pool. Table Four: comp_proposals holding target level and band. Table Five: append-only approval_audit!

**Sam:** Notice every single foreign key enforces ON DELETE RESTRICT, NEVER CASCADE! If a VP leaves or a role is cancelled, we set archived_at instead of deleting rows. Preserving seven full years of pay-equity and SOX budget history!

### Act 3: Layer 2: Org-Tree Authorization & Postgres FORCE RLS

**Sam:** Here is InfoSec's number one fear! Suppose Director A opens their browser DevTools, sees /api/reqs/req_8841, and guesses /api/reqs/req_8842 belonging to Director B's team! How do we make a horizontal pay leak mathematically impossible?

**Clara:** Never rely on hiding tabs in React or remembering WHERE filters in fifty routes! First, every authenticated route checks server-side SSO role and reporting-tree membership. Second, we turn on Postgres ENABLE and FORCE ROW LEVEL SECURITY across headcount_reqs and comp_proposals using a NOBYPASSRLS database role! On every request, middleware sets the caller's verified org_path inside the DB transaction. Postgres physically refuses to return a single row outside their authorized reporting tree!

**Sam:** And HR Business Partners get scoped strictly to their assigned divisions. While CFO and Chief People Officer roles hold read-all claims verified fresh from Okta on every fifteen-minute token refresh, with instant offboarding revocation!

### Act 4: Layer 3: ACID Budget-Slot Locking (Zero Double-Booked Hires)

**Sam:** Now fix the double-booking bug! Engineering has ONE final senior headcount slot left with two hundred twenty thousand dollars in the pool. Two managers click Submit Approval at the exact same second!

**Clara:** Never check remaining slots in Node or Python memory! Wrap approval inside ONE Postgres BEGIN and COMMIT transaction. Execute SELECT FOR UPDATE on the budget_pools row, verify remaining_slots >= 1 and remaining_cents >= req_cents, decrement both counters, insert the approval_audit row. Back it with a database CHECK (remaining_slots >= 0) constraint plus a UNIQUE Idempotency-Key! The first click reserves the slot cleanly; the second click gets a clean 409 Conflict!

**Sam:** What if Engineering trades one open slot over to Product mid-year? Never let anyone hand-edit raw budget totals! Model a formal budget_transfers ledger table debiting Pool A and crediting Pool B inside one ACID transaction requiring Finance VP sign-off!

### Act 5: Layer 4: Zero Salary Leaks In Logs, Caches, Or AI Prompts

**Clara:** Even with perfect Postgres RLS, four sneaky side channels leak compensation data! First, NEVER cache employee salary or comp proposals in shared Redis; read fresh from RLS-protected Postgres. Second, enforce Cache-Control: private, no-store on every API response so CDNs and corporate proxies never cache a pay screen!

**Sam:** Third, configure your structured JSON logger to NEVER log HTTP request bodies, salary amounts, or employee names, recording only trace_id, actor_id, and req_id! Fourth, keep unapproved consumer LLMs completely away from this database. If HR ever wants draft job descriptions later, send ONLY anonymized level bands like 'L5 Backend Engineer,' never employee names or real salaries!

### Act 6: Layer 5: Transactional Outbox Sync To Workday & Greenhouse

**Sam:** Once Finance and HR both click Approve, how do we create the open requisition inside Workday and Greenhouse without calling external APIs inside an open Postgres lock?

**Clara:** Use the Transactional Outbox Pattern! Inside the exact same Postgres transaction that marks headcount_reqs APPROVED, insert one row into outbox_events and COMMIT immediately! A background worker reads pending outbox rows, calls Workday's API using our requisition UUID as the cross-system Idempotency-Key, retries rate limits with exponential backoff. Routes permanent failures to a Dead Letter Queue for People Ops!

**Clara:** Tag every requisition explicitly as NET_NEW or BACKFILL linked to a departing seat ID! That prevents managers from quietly inflating total company headcount while Finance thinks a hire is budget-neutral.

### Act 7: AI Default Trap vs. Treasury-Grade Headcount Architecture

**Sam:** Before opening to forty directors, ship three automated tests in CI. Cross-manager IDOR returns 403 and zero rows under FORCE RLS, two concurrent approvals against one final slot yield one 200 and one 409. Zero salary digits appear anywhere in log output!

**Clara:** Show the Chief People Officer and CFO those three green automated proofs, and emailed salary spreadsheets disappear from your company forever!

**Clara:** Encrypt the Postgres volume and nightly backups with a dedicated KMS key restricted solely to Production runtime and Security break-glass! Regular developers never query Production HR rows from their laptops.

### Act 8: Final Sign-Off: Locked Safes, Atomic Slots, Clean HRIS Sync

**Sam:** Org-tree Postgres FORCE RLS, ACID budget-slot locking, zero salary leaks in logs or Redis, soft-delete audit trails, and Outbox HRIS sync! Every department safe locked tight.

**Clara:** Grab our Blueprint Eight study guide and schema template! Next in Blueprint Nine: an IT Access Request and Just-In-Time Privilege Bot that kills permanent standing admin accounts!
