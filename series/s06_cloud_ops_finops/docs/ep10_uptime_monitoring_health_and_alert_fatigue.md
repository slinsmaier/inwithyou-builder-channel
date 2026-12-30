# S06 Ep 10: Uptime Monitoring, Health Checks & Alert Fatigue

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 2 · Fearless Releases, Monitoring & Recovery)  
> **Mental Model:** The Cockpit Warning Panel That Only Rings For Real Fire  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

An internal app configures 45 noisy CPU and memory Slack alerts that chime all day until everyone mutes the channel, completely missing the real 5xx outage that leaves 800 employees stuck on a blank screen for two hours.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders either launch with zero external uptime probes (learning about outages from angry Slack DMs) OR wire dozens of noisy low-signal CPU/warning alerts that cause total alert fatigue.
- **Production Rule:** Monitor every production app using the Four Golden Signals (Latency, Traffic, Errors, Saturation), split fast liveness (/healthz) from DB-checked readiness (/readyz), run external synthetic uptime checks every 60 seconds, and page humans ONLY on actionable user pain with a linked runbook.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Wire clean production monitoring for our app: implement separate /healthz (process alive) and /readyz (fast SELECT 1 Postgres + Redis check) endpoints, configure external 60-second synthetic uptime probes, and define strictly 4 actionable alerts (5xx rate > 1%, p95 latency > 1.5s, DLQ depth > 0, and DB storage > 80%) each linked to a 1-paragraph runbook.
```

### Architecture / InfoSec Review Question

> How will your team discover a silent outage within two minutes without relying on employees complaining in Slack, and how do you avoid noisy alert fatigue?

### Drop-In `AGENTS.md` Rule

- **S06-10:** Monitor production apps on the Four Golden Signals with separate /healthz and /readyz endpoints, 60-second external uptime probes, and strictly actionable alerts (5xx spike, p95 latency, DLQ depth, saturation) linked to a runbook.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Muted #alerts Channels & Learning About Outages From Angry DMs

**Sam:** Every corporate app team falls into one of two broken monitoring extremes! Extreme one: zero uptime monitoring at all, so you discover your app crashed when the Finance VP messages you two hours later asking why nothing loads. Extreme two: you wire forty-five noisy alerts for every tiny CPU bump and slow query until everyone mutes #app-alerts and misses the REAL fire anyway!

**Clara:** Think about an aircraft cockpit! There are two hundred gauges available on the maintenance screen. Yet the loud red master warning bell ONLY rings when an engine catches fire or cabin pressure drops! Every corporate app needs that exact disciplined warning panel built on four timeless numbers.

### Act 2: The Four Golden Signals: Measure Real User Pain, Not Random Noise

**Clara:** Forget fifty cryptic server graphs! Watch the Four Golden Signals. Signal one: Latency, specifically p95 latency showing how fast the slowest five percent of real clicks finish. Signal two: Traffic, requests per minute so you notice if traffic suddenly drops to zero at ten AM on Monday! Signal three: Errors, the percentage of HTTP 5xx server failures. Signal four: Saturation, how full your Postgres disk, connection pool, or DLQ queue is getting before hitting one hundred percent!

**Sam:** Aha! If CPU jumps to eighty percent for thirty seconds while every user click STILL returns HTTP 200 in ninety milliseconds, nobody is hurting! Page humans strictly on SYMPTOMS of real user pain, like 5xx errors above one percent for three minutes or p95 latency above two seconds. Plus early saturation warnings like Postgres disk hitting eighty percent!

### Act 3: Liveness (/healthz) vs. Readiness (/readyz) & External Synthetic Probes

**Sam:** Earlier we added a slash health endpoint. Wait: why do senior engineers split health checks into TWO routes, slash healthz and slash readyz, plus an outside ping monitor?

**Clara:** Watch this clever safety trick! Slash healthz checks strictly 'Is this container process alive and responding?' If Postgres blinks for five seconds, you do NOT want your cloud killing and rebooting all ten healthy web containers in a restart storm! Meanwhile, slash readyz runs a fast ten-millisecond SELECT 1 against Postgres and Redis so the load balancer holds new traffic off any box not yet ready! Pair both with an external sixty-second uptime probe from outside your cloud so you catch broken DNS or expired TLS certificates instantly!

### Act 4: The Golden Anti-Fatigue Law: Every Alert Must Link To A Runbook

**Sam:** Enforce ONE strict rule before adding any Slack or PagerDuty alert. Every alert MUST include a clickable link to a five-line runbook telling on-call what to check first! If nobody knows what action to take when an alert fires, delete the alert or turn it into a quiet dashboard chart!

**Clara:** When your #ops-alerts channel stays completely silent for two weeks and then chimes ONCE saying '5xx error rate 4.2% on QuoteDesk · Runbook link attached', everyone jumps on it inside sixty seconds!

**Sam:** Split alerts cleanly into two buckets. Critical Pages like live 5xx outages that wake someone up now. Versus Next-Morning Warnings like disk at seventy-five percent that wait politely in Slack until nine AM!

**Clara:** Hold a quick five-minute alert review on the first Monday of every month. If any alert fired three times with zero action needed, tighten its threshold or delete it immediately!

### Act 5: Build A Quiet Cockpit That Catches Real Fires Fast

**Sam:** Monitor the Four Golden Signals, split healthz from readyz, run external sixty-second probes, and fire strictly actionable runbook-linked alerts!

**Clara:** Your red warning light just chimed cleanly inside two minutes. Now how do you open production logs, trace that exact failing click without leaking PII, and pinpoint the root cause in ninety seconds? Next in Episode Eleven!
