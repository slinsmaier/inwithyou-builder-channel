# S16 Ep 25: Field Clinic 25: Keeping Your Team Working When OpenAI, Slack Or Salesforce Goes Down

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 4 · AI Security, Cost Blowups & Day-2 Survival)  
> **Mental Model:** Hybrid Car Switching Quietly To Its Gas Engine When The Battery Runs Dry Mid-Highway  
> **Target Runtime:** ~4.1 min

---

## 1. The Workplace Incident

No vendor has 100.00% uptime! When Slack, Salesforce, or your primary LLM suffers a 3-hour outage, naive internal apps freeze completely with white error screens. Clara and Sam show the 3 simple patterns keeping core work alive calmly.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Calling Slack, Salesforce, or an LLM with zero timeout inline on a critical save path so one slow vendor freezes every container and crashes your entire app.
- **Production Rule:** Protect every outbound vendor call with 3 simple walls: (1) Hard explicit HTTP timeouts (e.g., 5s for Slack/CRM, 20s for AI), (2) Decouple non-critical notifications/AI into async queues so core Postgres saves ALWAYS succeed, and (3) Wire graceful degradation banners + automatic secondary-model failover inside `gateway.py`.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Harden every outbound HTTP and LLM client in this app against third-party outages: enforce strict explicit timeouts (zero infinite waits), move Slack/email/CRM notifications off critical Postgres save paths into async Redis retries, add a 5-failure circuit breaker with secondary model fallback, and show a calm degraded-mode UI banner.
```

### Architecture / InfoSec Review Question

> If Slack or our primary LLM provider goes completely unreachable for 2 hours tomorrow, can staff still log in, save records, and search core Postgres data normally?

### Drop-In `AGENTS.md` Rule

- **S16-25:** Put strict timeouts, async retry queues, and graceful degraded-mode fallbacks around every external vendor API so one third-party outage never takes down core internal workflows.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why One Slow Slack Webhook Should NEVER Crash Your Financial App!

**Clara:** Welcome to Clinic Twenty-Five! Picture Tuesday at eleven AM: Slack or your LLM API suffers a major two-hour brownout! Watch what happens inside poorly built corporate apps! Because someone called `await send_slack_ping()` with zero timeout right inside the 'Approve Invoice' route. EVERY container hangs waiting on Slack until the entire app crashes with `504` errors!

**Sam:** Hold this mental model: A Hybrid Car Switching Smoothly To Its Backup Engine When. The Battery Dips Mid-Highway Instead Of Locking All Four Brakes At Seventy Miles An Hour! Three small patterns make your app nearly outage-proof!

### Act 2: Wall 1: Hard Explicit Timeouts On EVERY External Call (Zero Infinite Waits!)

**Sam:** Wall One fixes a sneaky default trap! Python's classic `requests. post()` has NO timeout by default, meaning if Salesforce silently drops packets, your web worker freezes forever! Enforce hard explicit timeouts on EVERY outbound client: five seconds for Slack or webhooks, twenty seconds for LLMs!

**Clara:** Add a tiny circuit breaker right beside it! If five consecutive calls to a vendor time out in sixty seconds, STOP waiting twenty seconds on call six! Trip open for two minutes so users get instant fallback instead of spinning wheels!

### Act 3: Wall 2: Decouple Side-Effect Notifications From Core Database Saves

**Clara:** Wall Two draws an iron wall between mandatory database saves and external vendor pings! When Finance clicks 'Flag Invoice,' commit the row cleanly in Postgres and return `200 OK` immediately! Drop the Slack notification and CRM update onto your Redis queue! If Slack is down for two hours, Redis patiently retries with exponential backoff and delivers every alert the minute Slack recovers. Meanwhile, Finance never lost one second of work!

**Sam:** That also protects Postgres completely, zero open database locks ever sit waiting on a stalled external server!

### Act 4: Wall 3: Graceful Degraded Mode & Calm User Banners (Zero Panic Tickets!)

**Sam:** Wall Three is Graceful Degraded Mode! Inside `gateway. py`, if your primary LLM trips its breaker, fail over automatically to your pre-evaluated regional backup model! And if BOTH cloud AI endpoints drop, flip gracefully to BM25 keyword search plus a calm amber banner saying. 'Uploads, approvals, and keyword search work normally; AI drafting is temporarily queued! '

**Clara:** Test your degraded mode once in staging by pointing Slack and AI URLs at a dead blackhole port! Confirm core screens still load under two hundred milliseconds! Never forget the silent killer during vendor outages: Retry Storms that turn a ten-minute vendor hiccup into an hour-long self-inflicted crash. When OpenAI or Salesforce slows down, naive retry loops hammer the struggling vendor ten times per second across fifty containers. Exhausting all your own database connections and bringing down even the unrelated screens of your internal app.

### Act 5: Result: While Rival Tools Melt Down, Your App Stays Calm And Useful

**Clara:** When half the industry posts sad outage banners during a big vendor hiccup, your internal users calmly keep saving data and searching contracts with zero lost work! Wire two simple safeguards into your shared outbound HTTP client on Day One: Exponential Backoff with Random Jitter plus a Circuit Breaker. After five consecutive timeouts in thirty seconds, trip the breaker open for sixty seconds, route non-urgent writes safely to your Postgres retry queue. Serve a calm yellow banner to users explaining that external sync is paused and queued automatically. Your core app stays fast and rock-solid while the vendor recovers.

**Sam:** Next up in Clinic Twenty-Six: running a ruthless fifteen-minute Security Self-Audit locally BEFORE you ever book a meeting with corporate InfoSec!

### Act 6: Clinic 25 Prescribed: Timeouts, Async Pings, Breakers & Degraded Banners!

**Clara:** Clinic Twenty-Five prescription locked! Build like a hybrid car: explicit timeouts, async vendor pings, circuit breakers, and calm degraded banners! See you in Clinic Twenty-Six!

**Sam:** Grab our External-API Circuit Breaker snippet inside the Clinic Twenty-Five study guide! See you in Clinic Twenty-Six!
