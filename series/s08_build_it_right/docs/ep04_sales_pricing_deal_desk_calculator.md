# S08 Ep 04: Blueprint 04: Enterprise Sales Pricing & Deal-Desk Calculator

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Finance & Operations Blueprints)  
> **Mental Model:** The Locked Pricing Ledger With A Fast Proposal Press  
> **Target Runtime:** ~14.7 min

---

## 1. The Workplace Incident

250 enterprise sales reps build multi-year quotes in broken Excel spreadsheets, leaking $380,000 a year in unauthorized discounts and stale promos while stalling quarter-end close. Clara and Sam architect a quarter-end-proof Deal-Desk Quote Calculator from scratch: versioned Postgres price books, server-enforced discount approval gates, live DB price locks, PgBouncer + composite indexes, async 202 PDF proposal workers, and Transactional Outbox Salesforce sync.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders let frontend React calculate volume discounts, cache prices in Redis without write invalidation, generate 18-second PDFs inline inside HTTP routes, and push quotes to Salesforce via fragile fire-and-forget API calls.
- **Production Rule:** Architect CPQ tools around versioned Postgres price books with BIGINT cents, server-enforced discount tier gates, write-invalidated Redis reads with live DB price re-verification on lock, PgBouncer pooling + composite indexes, async 202 PDF generation to private S3, and a Postgres Transactional Outbox syncing to Salesforce via External ID UPSERT.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold Slice 1 of our Deal-Desk Pricing Calculator strictly from SPEC.md: five normalized Postgres tables using BIGINT cents and effective-dated price_books, server-side discount tier validation enforcing manager/VP/CFO approval thresholds, live DB price re-verification on quote lock, PgBouncer-safe queries with composite indexes, async 202 PDF queue to private S3, and a Transactional Outbox syncing quotes to Salesforce Sandbox via External ID UPSERT.
```

### Architecture / InfoSec Review Question

> Prove that a sales rep cannot tamper with browser JavaScript to issue a 35% unauthorized discount, stale promos cannot lock after Finance ends them, and 250 quarter-end PDF exports will not crash Postgres.

### Drop-In `AGENTS.md` Rule

- **S08-04:** Never compute binding sales discounts or totals solely in browser code or stale caches; enforce versioned Postgres price books, server-side approval matrices, live DB locks, async 202 PDF queues, and Outbox CRM syncs.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Stopping $380K/Year In Excel Pricing Leakage

**Clara:** Welcome to Episode Four of Build It Right. Today we design one of the highest-impact revenue apps a corporate builder can ship: an Enterprise Sales Pricing and Deal-Desk Calculator.

**Sam:** Here is what Finance and RevOps brought us this morning. Two hundred fifty sales reps build custom multi-year enterprise quotes inside an Excel workbook emailed around last March. Reps accidentally use outdated price tabs, apply unauthorized thirty-percent discounts, and wait two days for VP sign-off in messy Slack threads.

**Sam:** Finance audited last year's deals and measured three hundred eighty thousand dollars in margin leakage from stale spreadsheets alone! Commercial CPQ software quoted us one hundred forty thousand dollars a year plus a six-month implementation. So we want a clean internal calculator built right.

**Clara:** This is a textbook Path C custom build because our tiered pricing model IS a unique business edge. Picture a Locked Pricing Ledger paired with a Fast Proposal Press. Every binding dollar lives strictly on the server ledger, while heavy branded PDF printing runs calmly off in a separate print room.

**Sam:** And because all two hundred fifty reps hammer this at four-thirty PM on the last day of the quarter, it must survive serious burst load too. Walk me through all eight architecture layers!

### Act 2: Layer 1: The One-Page SPEC.md & Hard Out-of-Scope Fence

**Clara:** Layer one locks our V1 scope fence inside SPEC.md. In Version One, reps sign in through Okta SSO, pick a Salesforce opportunity, configure multi-year seat tiers. See instant margin checks, route discounts over fifteen percent to Managers or VPs, export a branded PDF proposal. And sync the approved quote back to Salesforce.

**Sam:** And strictly OUT of scope for Version One: NO building our own e-signature engine; reps drop the finished PDF into existing DocuSign! NO building sales-tax math across fifty states; keep tax calculation inside NetSuite! And NO recurring subscription invoicing inside QuoteDesk.

**Clara:** Cutting e-signature, multi-state tax, and billing leaves ONE crystal-clear mission: accurate server-verified pricing, auditable discount approvals, fast PDFs, and clean CRM write-back.

### Act 3: Layer 2: Five Normalized Postgres Tables With Point-In-Time Price Snapshots

**Sam:** Layer two: our Postgres database schema! Watch a classic historical data bug from Series Four. If Finance raises Enterprise Seat pricing from fifty dollars to sixty dollars in July, what happens when a rep re-opens a signed Q2 quote?

**Clara:** Never compute historical quote totals by joining live mutable product prices! Table one: price_books with version_id, effective_from, effective_to, and product unit_price_cents stored strictly as BIGINT cents, never FLOAT. Table two: quotes storing account_id, Salesforce opportunity_id, owner_user_id, status, and locked_total_cents. Table three: quote_items storing an IMMUTABLE unit_cents_snapshot and discount_bps copied at quote-lock time!

**Sam:** Table four: approval_steps tracking each required approver role, actor ID, decision timestamp, and rationale with ON DELETE RESTRICT so Finance audits stay intact for seven years. Table five: outbox_events holding pending Salesforce quote syncs committed atomically alongside quote approval!

### Act 4: Layer 3: Server-Enforced Margin Math & Multi-Tier Approval Matrix

**Clara:** Layer three protects company margin from browser tampering and UI bugs. Reps love instant live preview totals as they slide seat counts in React. Keep browser math strictly for zero-millisecond UX preview!

**Sam:** The moment a rep clicks Submit Quote, our server ignores any client-submitted total_cents field completely. It reads unit prices directly from Postgres, recalculates every line item in exact integer math. And runs our deterministic Discount Approval Matrix: zero to fifteen percent auto-approves. Sixteen to twenty-five percent requires Regional Manager; twenty-six to forty percent requires VP Sales; above forty percent requires CFO!

**Clara:** And add two rock-solid authorization checks: standard reps can only view or edit quotes owned by their territory. And a Postgres CHECK constraint ensures approver_user_id IS DISTINCT FROM owner_user_id so no Sales Manager can ever self-approve their own deal!

### Act 5: Layer 4: Smart Catalog Caching With Live DB Verification At Lock

**Sam:** Layer four: keeping the screen blazing fast without issuing expired promos! Our price catalog rarely changes, so caching it in Redis makes dropdowns load in two milliseconds. How do we prevent stale discounts from leaking when Finance ends a Q4 promotion at noon?

**Clara:** Three strict rules! Rule one: namespace Redis keys by region and active version, like cpq:us:catalog:v4, with a five-minute TTL. Rule two: the Finance admin save route explicitly deletes the Redis key right after Postgres COMMIT. Rule three: the final Lock Quote endpoint ALWAYS bypasses Redis and validates against live Postgres inside a transaction!

### Act 6: Layer 5: Quarter-End Scale Rails (PgBouncer, Composite Indexes & Zero N+1)

**Sam:** Layer five prepares us for Friday four forty-five PM on the final day of Q4 when all two hundred fifty reps build quotes together. What four rails make this unbreakable without touching Kubernetes?

**Clara:** Rail one: place managed PgBouncer in front of Postgres so six autoscaled web containers share twenty database sockets cleanly instead of hitting connection ceilings. Rail two: index every foreign key and hot sort path, specifically quotes(owner_user_id. Updated_at DESC) and quote_items(quote_id), verified via EXPLAIN ANALYZE on two hundred thousand seeded rows.

**Sam:** Rail three: fetch quotes, items, and approval history in ONE eager SQL JOIN so territory dashboards never trigger N+1 query storms. Rail four: save every unfinished quote draft straight to Postgres so containers stay one hundred percent stateless with a fast slash health check!

### Act 7: Layer 6: Async 202 PDF Proposal Print Room & Private S3 Links

**Clara:** Layer six separates the Proposal Print Room from live quoting traffic! Generating a crisp branded fifteen-page PDF takes six to twelve seconds of heavy CPU and RAM. Running that inside web API handlers freezes everyone during quarter-end.

**Sam:** When a rep clicks Export PDF, our API checks that the quote status is Approved, enqueues a pdf_render job keyed by quote_id plus version_num. And returns HTTP 202 Accepted in forty milliseconds. A separate worker container renders the PDF, uploads it to private KMS-encrypted S3 under a UUID key. And flips the UI download button active using a sixty-second presigned link!

**Clara:** Bonus win: because approved quote version three is immutable, if the rep clicks Download PDF five more times. We return the already-rendered S3 file immediately instead of wasting CPU rendering it five times!

### Act 8: Layer 7: Transactional Outbox Write-Back To Salesforce CRM

**Sam:** Layer seven connects QuoteDesk cleanly back to Salesforce so Sales Ops never re-types numbers manually! When VP Sales approves Quote #814, how do we push the approved total and PDF metadata into Salesforce without dual-write bugs or duplicate opportunities?

**Clara:** Inside the exact same Postgres transaction that marks Quote #814 Approved, we insert one row into outbox_events! Our relay worker authenticates as a dedicated least-privilege Salesforce service account svc-quotedesk-prod, passes pinned API version v61.0 behind a single-file Adapter, and calls Salesforce External ID UPSERT using external_id equals quote_814_v3. Retries never create duplicates, two AM Salesforce maintenance simply queues safely, and any validation-rule rejection lands in our Ops Replay UI with an instant Slack alert!

### Act 9: Layer 8: Automated Margin, Security & 250-Rep Load Proof

**Sam:** Before inviting all two hundred fifty reps before Q4 close, what four automated tests prove our pricing calculator is bulletproof?

**Clara:** Test one: submit a tampered browser payload claiming zero dollars or an unapproved thirty-five percent discount and assert server recalculation blocks it with HTTP 403. Test two: attempt to approve your own quote and assert Postgres CHECK rejection. Test three: deactivate a promo in Postgres while Redis holds old cache and assert Lock Quote uses live Postgres pricing. Test four: run a synthetic two-hundred-fifty-rep load test including fifty concurrent PDF exports and verify zero 500s!

### Act 10: The 4-Slice Build Plan & Exact Day-0 Build Prompt

**Sam:** Let us sequence all four vertical build slices so our AI coding tool stays razor-focused on every branch!

**Clara:** Slice one: five normalized Postgres tables with BIGINT cents, effective-dated price books, composite indexes, and Okta SSO session roles. Slice two: server-side pricing engine, discount approval matrix, Slack approve notifications, and automated tamper plus self-approval tests.

**Sam:** Slice three: write-invalidated Redis catalog cache plus the async 202 PDF print worker writing to private S3. Slice four: Transactional Outbox Salesforce Sandbox sync, DLQ Replay UI, and a two-week pilot with twenty top reps before company-wide Q4 rollout!

**Clara:** Grab the complete Day-Zero prompt, SQL schema, approval matrix, and Salesforce Outbox spec inside the companion Markdown guide for Episode Four. Keep money math on the server ledger, push PDFs off to the print room, and kill Excel margin leakage for good. See you in Blueprint Five!
