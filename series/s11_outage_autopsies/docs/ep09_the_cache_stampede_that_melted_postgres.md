# S11 Ep 09: The 9:00 AM Redis Cache Stampede That Melted Production Postgres in 40 Seconds

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Caching, Traffic Spikes & Stampedes)  
> **Mental Model:** NTSB Black-Box Investigation of 10,000 Shoppers Rushing One Cashier When a Sale Sign Drops  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

Every Monday at 9:00 AM, a company-wide All-Hands link sends 6,000 employees to the Internal KPI Hub at the exact same minute. All heavy dashboard Redis keys were cached with an identical 60-minute TTL at 8:00 AM. At 9:00:00 AM, the hot key expires and 6,000 app requests miss Redis simultaneously, firing 6,000 identical 4-second SQL aggregations straight into Postgres and knocking out the database in 40 seconds. Clara and Sam decode Thundering Herds.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Caching expensive dashboard queries in Redis with identical fixed TTLs and naive read-through code so every concurrent request slams Postgres simultaneously the second the key expires.
- **Production Rule:** Combine three anti-stampede shields: (1) add random +/-15% TTL Jitter so keys never expire in lockstep, (2) use a Single-Flight mutex/lease so only ONE worker recomputes a cold key while others wait 100ms or read stale data, and (3) refresh hot corporate keys proactively via Stale-While-Revalidate or background pre-warming.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Harden our Redis caching layer for high-concurrency dashboard spikes: add random TTL jitter, implement single-flight request coalescing (one DB query per expired key), add stale-while-revalidate fallback, and verify behavior under 500 concurrent requests hitting one cold key.
```

### Architecture / InfoSec Review Question

> If our hottest Redis key expires during a company All-Hands spike or Redis restarts empty, what single-flight or stale-fallback shield stops thousands of identical queries from crashing Postgres?

### Drop-In `AGENTS.md` Rule

- **S11-09:** Protect every hot Redis key against cache stampedes: add random TTL jitter, coalesce cold-key recomputation behind a single-flight lock (only 1 DB query runs), and serve stale-while-revalidate during background refreshes.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box 09:00:00 AM: One Key Expires and Takes Down All-Hands

**Clara:** Welcome to Autopsy Nine! Today we examine a wild paradox! Adding a Redis cache made an internal KPI portal blazingly fast all week, yet triggered a total database crash forty seconds into Monday All-Hands.

**Sam:** Black-box timestamp: Monday nine AM sharp! The CEO drops the link to the Q4 Company KPI Dashboard into the global All-Hands chat. Six thousand employees click it inside ten seconds! Normally Redis serves that heavy four-second aggregation in two milliseconds. Except the hourly cache key expired at exactly nine zero zero zero zero!

**Clara:** Recomputing that dashboard query took four seconds. All six thousand clicks landed inside that gap, saw an EMPTY Redis key, and slammed six thousand identical heavy queries into Postgres at once!

### Act 2: The Mental Model: 10,000 Shoppers Rushing One Cashier at Once

**Clara:** Picture our mental model: Six Thousand Black Friday Shoppers Rushing ONE Cashier Because Someone Took the Price Sign Down! Engineers call this a Cache Stampede, or Thundering Herd. Your database only needed to compute that KPI total ONCE! Instead, six thousand identical app workers panic simultaneously, crush Postgres, time out BEFORE anyone writes the fresh answer back to Redis, and keep the cache permanently empty!

**Sam:** Look at the sibling mistake too: every dashboard tile was pre-warmed at eight AM with an identical fixed `TTL = 3600` seconds! So EVERY hot key on the screen expired in lockstep at the exact same millisecond!

### Act 3: Forensic Evidence: Naive Read-Through Caching With Zero Lock

**Sam:** Look at those three textbook lines every AI coding tool writes when you ask for Redis caching! Check Redis; if missing, run `heavyQuery()` on Postgres; save back with `EX 3600`! With one tester clicking refresh on localhost, it works flawlessly. With six thousand employees clicking during that four-second rebuild window, all six thousand pass `if (!val)` together!

**Clara:** Remember: a routine cloud Redis maintenance restart wipes memory clean too! Without stampede protection, a ten-second Redis failover instantly melts your primary Postgres database!

### Act 4: The 3-Layer Stampede Shield: Jitter, Single-Flight & Stale Fallback

**Clara:** Defeat stampedes forever with three tiny shields! Shield One is TTL Jitter: never set flat `3600` seconds! Set `3600` plus a random jitter between minus and plus fifteen percent so keys expire smoothly across fifteen minutes instead of one simultaneous cliff!

**Sam:** Shield Two is Single-Flight Coalescing! When six thousand requests hit one cold key, a fast Redis lock lets ONLY ONE worker walk down to Postgres! The other five thousand nine hundred ninety-nine wait cleanly for that single fresh answer! Shield Three is Stale-While-Revalidate: keep the slightly older value alive while ONE background worker refreshes it quietly so users wait ZERO milliseconds!

### Act 5: Pre-Warming Known Corporate Traffic Cliffs

**Sam:** For ultra-hot executive KPIs or All-Hands dashboards, go one step further! Run a proactive background job every fifteen minutes that refreshes the Redis key BEFORE it ever expires. Users NEVER trigger a database miss in the first place!

**Clara:** To prove your shield works in staging, flush one test key, fire five hundred concurrent HTTP requests at that route, and check your SQL counter! You must see ONE single query run on Postgres, not five hundred!

### Act 6: Lockstep Cliff vs. Smooth Single-Flight Caching

**Sam:** Remember this core architecture truth: a cache is an accelerator, never a safety crutch for unindexed queries! Always test how your database behaves when Redis starts completely empty!

**Clara:** Six thousand users asking the exact same question should NEVER trigger more than ONE query to Postgres.

### Act 7: Autopsy Closed: Jitter TTLs, Coalesce Cold Misses, Serve Stale

**Sam:** Add random TTL jitter, gate cold-key rebuilds behind a Single-Flight lock, serve stale-while-revalidate during background refreshes, and verify one-query coalescing under concurrent load!

**Clara:** Grab our Case 09 Stampede Defense Checklist in the guide. Next in Autopsy Ten, we open the black box on hidden white-text prompt injection! Buried inside a vendor PDF, it tricked an AI procurement agent into emailing away confidential pricing.
