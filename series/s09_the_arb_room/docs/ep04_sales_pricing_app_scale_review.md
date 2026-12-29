# S09 Ep 04: Surviving Quarter-End Traffic & Cache Staleness at ARB

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Quarter-End Rush Hour Stress-Test  
> **Target Runtime:** ~15.3 min

---

## 1. The Workplace Incident

Sam walks into the Architecture Review Board pitching an AI-built Deal-Desk Quote & Discount Calculator for 250 sales reps right before Q4 close. Playing Site Reliability Architect, Clara calmly exposes six hidden scale and data-freshness traps that pass on localhost and crash at 4 PM on the last day of the quarter: stale Redis discount caches, N+1 ORM loops, Postgres connection exhaustion, missing composite indexes, synchronous 18-second PDF exports, and stateful in-memory quote drafts.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders test a quote calculator alone on localhost with 20 sample rows, shipping un-invalidated 24-hour Redis discount caches, N+1 ORM loops, direct Postgres sockets without pooling, unindexed foreign keys, synchronous 18-second PDF exports, and RAM-stored draft quotes.
- **Production Rule:** Hard-proof quarter-end business apps before launch: invalidate Redis on price edits AND re-verify live Postgres prices at quote lock, replace N+1 loops with JOINs verified by EXPLAIN ANALYZE on 100x data, put PgBouncer in front of Postgres, index all filter/sort columns, move >500ms PDF exports to a 202 Accepted async queue, and keep servers 100% stateless with a fast /health endpoint.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Act as a Site Reliability Architect stress-testing our Deal-Desk Quote Calculator for 250 simultaneous reps at quarter-end. Audit our code for six traps: (1) stale Redis pricing caches without write invalidation or lock-time DB verification, (2) N+1 ORM query loops, (3) missing PgBouncer connection pooling, (4) missing composite indexes verified via EXPLAIN ANALYZE at 100x row volume, (5) synchronous >500ms PDF generation inside HTTP handlers, and (6) in-memory state or missing /health checks.
```

### Architecture / InfoSec Review Question

> When 250 sales reps generate PDF proposals simultaneously at 4:45 PM on the last day of Q4 while Finance removes an expired 20% promo, prove your app neither crashes nor issues stale discounts.

### Drop-In `AGENTS.md` Rule

- **S09-04:** Before launching high-burst corporate tools, verify write-path Redis invalidation plus live DB price locks, zero N+1 query loops, composite indexes tested via EXPLAIN ANALYZE at 100x scale, PgBouncer pooling, async 202 Accepted queues for >500ms exports, and 100% stateless servers with /health.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Begins: The Deal-Desk Quote App Pitch Before Q4 Close

**Clara:** Welcome back to The ARB Room, Episode Four. Earlier episodes stress-tested InfoSec, GDPR Privacy, and Multi-Tenant Isolation. Today we step into a Reliability and Scale Review two weeks before quarter-end. Sam is a RevOps builder pitching a brand-new Deal-Desk Quote Calculator for two hundred fifty enterprise sales reps. I am playing the Site Reliability Architect.

**Sam:** Thanks for making time, Clara! Right now our two hundred fifty sales reps build enterprise quotes in broken Excel spreadsheets that constantly miscalculate volume tiers. Over the last ten days I built QuoteDesk with an AI coding agent. Reps pick products, calculate discounts, export a branded PDF proposal, and send it to prospects. It feels super fast on staging, and Sales wants it live before Q4 close!

**Clara:** Killing broken pricing spreadsheets is huge for Sales and Finance, Sam. Nobody wants to slow down revenue. Still, a pricing app behaves very differently on a quiet Tuesday morning with two testers. Compare that to four forty-five PM on the final Friday of Q4 when all two hundred fifty reps hit Generate Quote at once.

**Sam:** Totally fair, though two hundred fifty users is pretty tiny compared to consumer websites, right? We even added Redis caching so it runs extra fast.

**Clara:** Two hundred fifty reps hammering quotes together can still melt an un-tuned app in ninety seconds flat. Let us walk through six reliability checks right now and see how QuoteDesk holds up.

### Act 2: Trap 1: Stale 24-Hour Redis Discount Cache Giving Away Expired Promos

**Clara:** Check one: you mentioned Redis caching. Exactly what did your AI coding agent put inside Redis, what is the TTL expiration time. And what happens at two PM when Finance cancels an aggressive twenty-percent Q4 promo?

**Sam:** Let me look. The agent cached the full price catalog JSON in Redis under a global key called price_book with a twenty-four-hour TTL. So the quote builder screen loads instantly. Wait: when Finance updates a price tier in the admin panel, it writes to Postgres, and I do not see any Redis delete call!

**Clara:** Picture what happens on quarter-end afternoon. Finance ends the twenty-percent discount at noon to protect annual margin. For the next twenty-four hours, QuoteDesk keeps handing out that dead discount on signed proposals! Even worse, did the final 'Lock and Send Quote' endpoint read prices from Redis or straight from Postgres?

**Sam:** Both the screen AND the final quote save call the same cached helper function. So stale cached prices could lock straight into binding customer quotes.

**Clara:** Write this down as Fix One. Namespace the catalog cache key by region and version, cut TTL to five minutes, delete the key explicitly inside the Finance price-update route. And make final quote locking bypass Redis completely to recalculate totals strictly against live Postgres rows.

### Act 3: Trap 2: The Hidden N+1 ORM Query Storm Inside Quote History

**Clara:** Check two: your Manager Deal-Desk dashboard showing every open quote across a territory. On staging you tested with eight quotes. By December, that screen loads eighty open quotes with thirty line items each. How many SQL queries fire when one Sales VP opens that screen?

**Sam:** Oh no. Look at the code the agent wrote: first it runs one query to fetch eighty quotes. Then inside a for-loop, for EVERY quote it calls await db.quoteItems.findMany, and for EVERY item it looks up the product discount tier separately!

**Clara:** Do the math! One query plus eighty quote lookups plus two thousand four hundred product lookups equals over two thousand four hundred SQL round trips for ONE page refresh! Multiply that by thirty sales managers refreshing simultaneously at quarter-end and you have seventy-two thousand queries slamming Postgres in three seconds.

**Sam:** With eight tiny test rows on localhost it finished in forty milliseconds, so I never suspected a thing! Fix Two: kill the ORM loop and fetch quotes, items, and tiers in ONE single parameterized SQL JOIN or eager-load query.

### Act 4: Trap 3: Missing PgBouncer Pooling Hitting Postgres Connection Limits

**Clara:** Check three: connection pooling. You configured our cloud platform to autoscale up to ten app containers during Q4 close. Each app container opens a default pool of twenty direct connections to Postgres. What is the max connection cap on our managed Postgres instance?

**Sam:** Wait: ten containers times twenty sockets is two hundred direct connections, and our managed Postgres instance caps out at one hundred! The minute traffic spikes and autoscaling adds container six, Postgres starts throwing 'too many clients' errors and returning HTTP 500 to reps trying to close deals!

**Clara:** Exactly! Autoscaling stateless web boxes without connection pooling actually DDoS-es your own database. Fix Three: route all app containers through managed PgBouncer in transaction pooling mode. And keep per-container pool sizes small so ten containers share thirty healthy Postgres sockets effortlessly.

### Act 5: Trap 4: Unindexed Filter & Sort Columns Failing At 100x Scale

**Clara:** Check four: I opened your Postgres migration file. You defined primary keys on every table, which is good. Now look at your five busiest queries: filtering quotes by account_id ordered by created_at descending, filtering by owner_user_id and status. And joining quote_items on quote_id. How many secondary indexes exist right now?

**Sam:** Zero! I honestly thought Postgres automatically created indexes on every foreign key column!

**Clara:** Postgres enforces foreign key integrity automatically, yet it NEVER auto-creates indexes on foreign keys. With four hundred thousand historical quote rows next year, every lookup forces a slow full table scan reading the whole disk. Fix Four: add composite B-tree indexes matching your top filter and sort paths, seed a staging copy with one hundred times your pilot row count. And prove via EXPLAIN ANALYZE that every hot query runs an Index Scan under fifteen milliseconds.

### Act 6: Trap 5: Synchronous 18-Second PDF Exports Freezing Web Workers

**Clara:** Check five: generating those branded multi-page PDF proposals. I see your POST slash quotes slash export route launches headless Chromium inline inside the HTTP request handler. How long does one twenty-page enterprise PDF take to render?

**Sam:** Around twelve to eighteen seconds, depending on how many pricing tables the rep attached. The button shows a spinner until the PDF downloads.

**Clara:** Watch what happens at four-thirty PM on quarter-end Friday. Fifteen reps click Export PDF in the same ten seconds. Fifteen headless browser processes explode container RAM, trigger Out-Of-Memory restarts, and freeze ALL HTTP workers so nobody can even log in or save a quote!

**Sam:** Anything slower than five hundred milliseconds does NOT belong inside an HTTP web handler! Fix Five: return HTTP 202 Accepted immediately, enqueue a pdf_export job onto a separate background worker queue with bounded concurrency, upload the finished PDF to private S3. And notify the rep when their download link is ready.

**Clara:** Spot on! Add exponential backoff retries and a dead-letter queue for malformed proposals so one broken logo image never loops a worker forever.

### Act 7: Trap 6: In-Memory Quote Drafts & Missing Load-Balancer Health Checks

**Clara:** Check six: stateful servers and zero-downtime deploys. Your quote builder is a four-step wizard. Where are unfinished step-two draft quotes stored while a rep hops onto a call with Legal, and where is your load balancer's slash health endpoint?

**Sam:** The AI saved multi-step wizard drafts in a server-side JavaScript Map in container memory, and there is no slash health route yet. If we push a quick bug fix or a container recycles during Q4 afternoon, every rep halfway through building a forty-line enterprise quote loses all their work!

**Clara:** Nothing ruins Sales trust faster than losing a fifty-line quote fifteen minutes before signature. Fix Six: persist every wizard step as a real draft row in Postgres so app containers remain one hundred percent stateless. And add a lightweight slash health endpoint that verifies database reachability in under fifty milliseconds.

### Act 8: Pass One Verdict: Conditional Hold: Six Reliability Fixes Required

**Clara:** Pass One verdict for QuoteDesk: Conditional Hold. The business value is fantastic and your auth and schema bones are solid, yet shipping as-is risks expired discounts, database connection crashes. And frozen PDF workers on the highest-stakes afternoon of the quarter.

**Sam:** Fair call, Clara. None of those six fixes require microservices or Kubernetes! Give me forty-eight hours to ship all six tickets and run a real load test at two hundred fifty concurrent reps.

**Clara:** Bring back EXPLAIN ANALYZE outputs on four hundred thousand rows, a ten-minute load test graph under PgBouncer, and proof that canceling a promo updates final quotes instantly. See you Thursday!

### Act 9: Pass Two Return: Verified Under 250-Rep Synthetic Quarter-End Load

**Clara:** Welcome back to Pass Two, Thursday morning! Show me your six fixes and the load-test proof.

**Sam:** Fix one: Redis price keys are now region-prefixed with a five-minute TTL, explicitly invalidated whenever Finance saves a price edit. And final quote locking queries live Postgres directly inside a transaction. Fix two: replaced the ORM loop with one eager SQL JOIN; territory dashboard queries dropped from two thousand four hundred down to two! Fix three: wired managed PgBouncer transaction pooling across all containers.

**Sam:** Fix four: added composite B-tree indexes on quotes and quote_items; EXPLAIN ANALYZE on four hundred thousand seeded rows shows Index Scan at nine milliseconds. Fix five: moved Chromium PDF exports to an async queue returning 202 Accepted with an isolated PDF worker pool writing to private S3. Fix six: moved wizard drafts to Postgres and wired slash health.

**Clara:** I am looking at your k6 load test simulating two hundred fifty reps creating quotes. And exporting fifty PDFs at once while you killed two running web containers mid-test. Zero HTTP 500s, p95 API latency sixty-two milliseconds, peak Postgres sockets twenty-four out of one hundred, and zero lost drafts!

### Act 10: Final Verdict: Approved For Q4 Launch & The Reliability Playbook

**Clara:** Stamp it: Approved for Q4 Production Launch! Notice what you did NOT need to survive quarter-end traffic: zero microservices, zero Kubernetes complexity, and zero extra databases. You simply climbed the cheapest rungs of the scaling ladder in order.

**Sam:** Every corporate builder pitching an operational app can copy this exact six-point checklist before review. Live DB verification on financial locks, zero N+1 loops, PgBouncer pooling. Composite indexes tested at 100x rows, async 202 queues for heavy exports, and stateless containers with slash health.

**Clara:** The full SRE stress-test prompt, EXPLAIN ANALYZE checklist, and Pass-Two evidence template are waiting in the companion Markdown guide. Test for four forty-five PM on quarter-end Friday, not quiet Tuesday mornings. See you in Episode Five of The ARB Room!
