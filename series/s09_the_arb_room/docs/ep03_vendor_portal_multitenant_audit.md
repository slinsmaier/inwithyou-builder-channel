# S09 Ep 03: When Two Suppliers Almost Saw Each Other's Bids

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Boardroom Stress-Test  
> **Target Runtime:** ~16.0 min

---

## 1. The Workplace Incident

During a dry run of BidRoom, an AI-built supplier bidding portal for sixty external contractors, Supplier B refreshes their dashboard and briefly sees Supplier A's confidential pricing bid. Sam walks into The ARB Room thinking he missed one WHERE clause; Clara plays the Staff Database Architect who exposes six hidden multi-tenant leaks across client IDs, missing Postgres RLS, PgBouncer session bleed, Redis cache collisions, S3 paths, and cross-tenant foreign keys.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders rely on manual `WHERE vendor_id = req.params.id` filters scattered across routes while connecting as a Postgres superuser, sharing un-prefixed Redis keys, and storing supplier PDFs under predictable filenames.
- **Production Rule:** Enforce tenant isolation in depth across six walls: derive `tenant_id` solely from verified server sessions, enable `ENABLE` + `FORCE ROW LEVEL SECURITY` under a `NOBYPASSRLS` Postgres role, use `SET LOCAL` inside transactions for PgBouncer safety, prefix all Redis and S3 keys with `tenant_id`, enforce composite foreign keys, and run automated two-tenant cross-access tests in CI.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our multi-tenant vendor portal as a Staff Database Architect across six isolation walls: (1) zero client-supplied tenant_id trust, (2) Postgres ENABLE + FORCE ROW LEVEL SECURITY with a NOBYPASSRLS role, (3) transaction-scoped SET LOCAL safe for PgBouncer pooling, (4) tenant-prefixed Redis keys and private no-store cache headers, (5) tenant-scoped UUID S3 paths with short-lived presigned URLs, and (6) automated two-tenant zero-leak integration tests.
```

### Architecture / InfoSec Review Question

> If an engineer forgets a WHERE tenant_id filter on a brand-new route tomorrow morning, what technical wall stops Supplier B from reading Supplier A's confidential bid?

### Drop-In `AGENTS.md` Rule

- **S09-03:** Never rely on manual route-level WHERE filters for multi-tenant isolation; enforce Postgres ENABLE + FORCE ROW LEVEL SECURITY via a NOBYPASSRLS role with transaction-scoped SET LOCAL, tenant-prefixed Redis/S3 keys, and automated cross-tenant zero-leak CI tests.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Begins: The UAT Refresh That Froze Procurement

**Clara:** Welcome back to The ARB Room, Episode Three. Today we tackle one of the highest-stakes reviews any builder faces: letting outside customers or suppliers share one app. Sam is a Procurement Operations lead who built BidRoom, a bidding portal for sixty external contractors. I am chairing this emergency audit as Staff Database Architect.

**Sam:** Thanks for jumping in fast, Clara. Yesterday during user acceptance testing, two test supplier accounts logged in at the same time. When Supplier B hit refresh on their dashboard, Supplier A's confidential pricing summary flashed on screen for two seconds. Procurement slammed the brakes. Good news though: I already found the missing WHERE clause on that summary query and fixed it last night.

**Clara:** I am very glad you caught that in testing, Sam, instead of during a live ten-million-dollar RFP. Exposing one supplier's confidential bid to a competing bidder triggers immediate NDA breaches, legal claims, and antitrust scrutiny. Fixing one missing WHERE clause does not make BidRoom safe. Let us inspect all six multi-tenant isolation walls right now.

**Sam:** Six walls? I thought keeping tenant_id on every table was basically all multi-tenancy meant. Walk me through every single gap.

### Act 2: Wall 1: Never Trust Tenant IDs Sent From the Browser

**Clara:** Wall one: where does your backend learn which supplier is making a request? Open your bid-submission API route and tell me where vendor_id comes from.

**Sam:** When a contractor logs in, React saves their vendor_id in page state. When they view quotes or submit a bid, the browser sends GET slash api slash vendors slash 104 slash quotes, or passes vendor_id inside the JSON body.

**Clara:** Watch how fast a rival bidder breaks that. Supplier 105 opens Chrome DevTools, changes 105 to 104 in the fetch request, and presses Enter. Because your backend trusts the vendor_id sent by the browser instead of the verified server session, Postgres dutifully returns Supplier 104's entire bid history.

**Sam:** Oh man. Even when the login screen works, trusting a URL number hands out rival bids for free.

**Clara:** Exact rule for Wall One: completely ignore any tenant_id or vendor_id coming from the browser URL, query string, or JSON body. Derive tenant_id strictly on the server from the signed, HttpOnly session record linked to that authenticated user. If a route takes a bid_id, verify ownership against the session tenant_id every time.

### Act 3: Wall 2: Postgres Row-Level Security & The Superuser Trap

**Clara:** Wall two: the human-error safety net inside Postgres. BidRoom already has forty API routes, and next quarter your AI coding agent will add twenty more. If the agent forgets WHERE vendor_id on just one export route next month, what stops Supplier B from downloading all sixty suppliers' bids?

**Sam:** Right now? Honestly, only hoping I catch it during code review. I did not know Postgres itself could enforce supplier walls.

**Clara:** Think of a bank vault where every customer gets a locked steel safe-deposit box. Even if a distracted teller reaches into the wrong cabinet, their key physically refuses to turn anyone else's lock. Inside Postgres, that steel wall is called Row-Level Security, or RLS. You turn on ENABLE ROW LEVEL SECURITY and FORCE ROW LEVEL SECURITY on every single tenant table.

**Sam:** Wait: I read a warning in our AGENTS.md file about connecting as a Postgres superuser. Why does that break RLS?

**Clara:** Great catch! Most cloud Postgres dashboards hand you a default admin or owner connection string on day one. Superusers and table owners silently bypass RLS by default unless you run FORCE ROW LEVEL SECURITY and connect your live app using a restricted role created with NOBYPASSRLS. Use the admin role ONLY for migrations, never inside your running web app.

### Act 4: Wall 3: PgBouncer Pooling & The Session-Bleed Bug

**Clara:** Wall three catches teams who DID turn on RLS and still leaked data under load. Tell me: does your managed Postgres use a connection pooler like PgBouncer or Supabase Supavisor?

**Sam:** Yes, our cloud Postgres uses a pooled transaction connection URL by default so we do not run out of database sockets.

**Clara:** Listen closely, because coding agents get this wrong all the time. If your app runs SET app.current_tenant_id = '104' outside a transaction, that value sticks to the underlying pooled database connection. Two milliseconds later, PgBouncer hands that exact same connection to Supplier 105. If Supplier 105's request hits an edge case before resetting the variable, the sticky connection runs as Supplier 104!

**Sam:** That explains why pooling leaks only happen when two people click at the same exact second! How do we make the tenant tag vanish automatically?

**Clara:** Wrap every authenticated database operation in one middleware helper that opens a transaction, executes SET LOCAL app.current_tenant_id using a parameterized query, runs your SQL, and commits. The word LOCAL guarantees Postgres wipes that tenant tag automatically the instant the transaction ends. Zero bleed, ever.

### Act 5: Wall 4: Shared Redis Keys & Edge Caching Collisions

**Clara:** Now for Wall four, and I suspect this is what ACTUALLY caused Supplier A's summary to flash on Supplier B's screen yesterday. Did you add Redis caching or CDN caching to make the supplier dashboard load faster?

**Sam:** Wait a second. Yes! Last Friday the dashboard took two seconds to calculate bid totals, so I asked my agent to cache it in Redis for thirty seconds. Let me check the key name in code... oh no. The key is literally 'rfp_dashboard_summary_2026'.

**Clara:** Mystery solved in ten seconds! Even with perfect Postgres Row-Level Security, Redis has zero built-in tenant awareness. Supplier A opened the dashboard at 10:00:01, filling key 'rfp_dashboard_summary_2026' with Supplier A's confidential margins. Supplier B hit refresh at 10:00:03 and Redis handed them Supplier A's cached JSON instantly.

**Sam:** Postgres was not even the only leak! And what about Cloudflare or Vercel CDN caching in front of the app?

**Clara:** Lock both down together. Rule one: NEVER call raw Redis directly; wrap it in a tenantCache helper that forcibly prepends tenant colon tenant_id colon to every single key. Better yet, do not cache live confidential bid figures at all unless proven slow. Rule two: return Cache-Control: private, no-store on every authenticated API and HTML route so CDNs never store supplier screens at the edge.

### Act 6: Wall 5: Supplier PDF Buckets & Presigned URL Locks

**Clara:** Wall five: uploaded files. Suppliers upload technical proposals and confidential price schedules as PDFs and Excel sheets. Where do those attachments live, and what does the download link look like?

**Sam:** Good news: I remembered Series One and put them in S3 instead of local disk! The agent stored them under slash bids slash rfp-42 slash original-filename dot pdf. It also turned on public read URLs so the browser viewer loaded easily.

**Clara:** Any public-read bucket turns every confidential supplier quote into a guessable internet link. Worse, if two suppliers both upload a file named '2026_Pricing_Sheet.pdf', the second upload silently overwrites the first contractor's legal bid! Forwarded links also stay alive forever even after a vendor drops out of the RFP.

**Sam:** So lock S3 to Block All Public Access and store files under tenants slash tenant_id slash bids slash random-UUID dot pdf. Then mint sixty-second presigned download URLs on demand?

**Clara:** Spot on! Before your backend mints that sixty-second presigned URL, it checks Postgres under RLS to verify the logged-in supplier owns that exact file record. And set Content-Disposition to attachment so malicious scripts inside uploaded files never execute inside your app domain.

### Act 7: Wall 6: Composite Foreign Keys & Automated Red-Team CI Tests

**Clara:** Final check, Wall six: relational integrity and automated proof. Suppose Supplier B crafts an API call posting a clarifying comment linked to bid_id 901, which actually belongs to Supplier A. How does your database block cross-tenant joins, and how will we PROVE isolation never regresses next month?

**Sam:** Right now our comments table has a plain foreign key to bid_id, which does not check whether both rows share the same tenant_id. And we do not have an automated two-supplier test yet.

**Clara:** Two surgical upgrades finish your vault. First, use composite foreign keys on child tables: reference BOTH tenant_id AND bid_id together. Postgres makes it mathematically impossible for a Supplier B comment to attach to a Supplier A bid. Second, write one automated two-tenant red-team test that runs on every single GitHub pull request.

**Sam:** The test spins up two fake competing vendors: Apex Corp and Cedar LLC. Apex uploads a secret four-hundred-thousand-dollar bid and PDF. Then Cedar tries every API route, URL guess, Redis read, and S3 link. The build fails bright red if a single Apex byte leaks!

**Clara:** When that automated red-team test runs green on every merge, Procurement, Legal, and I can all sleep soundly during live multi-million-dollar RFPs.

### Act 8: Pass One Verdict: Stop-Ship Until All Six Walls Stand

**Clara:** Pass One verdict: external supplier invites stay paused until all six isolation walls stand together. Not one of these requires rewriting your UI or abandoning Postgres. Give yourself seventy-two hours to wire all six locks cleanly and bring me the raw CI test log.

**Sam:** If you had not caught that unscoped Redis key and superuser connection, we would have leaked real bids to competitors on launch day. I will wire all six walls cleanly and be back Friday morning.

**Clara:** Let us jump ahead seventy-two hours. Notice how crisp, calm, and indisputable Sam's Pass Two walkthrough sounds when database engines and automated tests carry the burden instead of human memory.

### Act 9: Pass Two: Six Steel Walls & Zero-Leak CI Proof

**Sam:** Morning, Clara. Our updated Security Summary and raw GitHub Actions CI report are linked in the ticket. Here are all six isolation walls verified live in staging.

**Sam:** Walls one through three: we stripped every client-supplied vendor_id from routes and JSON payloads so the server derives tenant_id solely from verified HttpOnly SSO sessions. Every tenant table now has ENABLE and FORCE ROW LEVEL SECURITY active, plus composite tenant foreign keys. Our live app connects via a restricted bidroom_app role with NOBYPASSRLS, and our single transaction middleware executes parameterized SET LOCAL on every request so PgBouncer never bleeds state.

**Sam:** Walls four through six: we removed shared Redis dashboard caching and set Cache-Control private no-store on all authenticated routes. Our S3 bucket enforces Block All Public Access. Supplier PDFs upload to random UUID paths under tenant prefixes and download solely through sixty-second RLS-verified presigned URLs forced as attachment.

**Sam:** Finally, our automated two-tenant CI suite runs on every pull request. It attempts twenty-four hostile cross-tenant attacks from Cedar LLC against Apex Corp across REST endpoints, intentional bug queries, cache reads, and S3 keys. All twenty-four assertions pass with zero bytes leaked, even if a developer deliberately omits a WHERE clause.

**Clara:** Even an intentionally buggy query returns zero rival rows under NOBYPASSRLS, backed by twenty-four automated isolation tests in CI. That is enterprise-grade multi-tenancy, Sam. BidRoom is officially Cleared for all sixty suppliers.

### Act 10: Your Multi-Tenant Isolation Pre-Flight Prompt

**Clara:** Whenever two outside customers, suppliers, or walled-off corporate divisions share one app, run this shield prompt before launch. Audit our repo across six multi-tenant isolation walls. Verify session-only tenant derivation, Postgres ENABLE and FORCE RLS with NOBYPASSRLS, and transaction-scoped SET LOCAL for pooler safety. Confirm tenant-prefixed caches with no-store headers, private UUID S3 presigned URLs, and a two-tenant zero-leak CI test suite.

**Sam:** Grab the full Multi-Tenant Defense Guide and drop-in AGENTS.md rules right below. Next in Episode Four of The ARB Room, a Site Reliability Architect grills our quarter-end Sales Pricing app on traffic spikes, connection pools, and stale discount caches.
