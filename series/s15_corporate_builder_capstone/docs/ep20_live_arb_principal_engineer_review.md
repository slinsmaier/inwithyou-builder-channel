# S15 Ep 20: Capstone Ch 20: Surviving Meridian's Live Architecture Review Board (6 Hard Questions)

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 4 · InfoSec, ARB, Chaos Testing, Observability & FinOps)  
> **Mental Model:** Aircraft Airworthiness Board Inspecting Load Margins, Redundancy & Emergency Manual Overrides  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

InfoSec signed off; now Sam steps before Meridian's Architecture Review Board! Clara plays the skeptical Principal Engineer firing the 6 hardest real-world enterprise ARB questions: monolith scaling, pgvector ceilings, NetSuite outages, LLM deprecation, rollback safety, and Day-2 ownership.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Responding to tough Principal Engineer ARB questions with vague optimism ('Cloud Run auto-scales!' or 'We will refactor later!') instead of concrete failure modes, numeric limits, and day-two ownership.
- **Production Rule:** Walk into ARB armed with crisp, quantitative answers to the 6 canonical enterprise design questions: (1) Monolith & PgBouncer concurrency math, (2) `pgvector` HNSW index ceiling & revisit trigger, (3) NetSuite API outage degradation, (4) Model deprecation portability via `gateway.py`, (5) Zero-downtime schema rollbacks, and (6) Clear Day-2 on-call ownership.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Act as a skeptical Principal Engineer on Meridian Global's Architecture Review Board: stress-test our Spend Hub across 6 dimensions (DB connection pooling, `pgvector` scale limits, NetSuite ERP outage recovery, LLM deprecation failover, destructive migration prevention, and Day-2 SRE ownership) and draft concise, evidence-backed ARB answers.
```

### Architecture / InfoSec Review Question

> What breaks first if Meridian acquires a 1,000-person European logistics firm next quarter and overnight document volume jumps 5x?

### Drop-In `AGENTS.md` Rule

- **S15-20:** Prepare quantitative, failure-mode-first answers for Architecture Review Boards covering connection pooling, database ceilings, upstream ERP outages, model swaps, rollback safety, and Day-2 ownership.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Step Inside The Live ARB Room: Clara Plays Meridian's Principal Engineer

**Clara:** Welcome to Chapter Twenty! InfoSec gave us our green light yesterday. Today, Sam sits live in Meridian's Architecture Review Board! I am putting on my skeptical Principal Engineer hat! Hold our mental model: An Aircraft Airworthiness Board Testing Load Margins, Engine Outages, And Manual Overrides! Sam, pitch clean and leave buzzwords outside!

**Sam:** Ready! Every decision sits backed by real numbers from Phases One through Three. Fire away with your toughest six architecture questions!

### Act 2: ARB Questions 1 & 2: Connection Pooling Storms & The pgvector Ceiling

**Clara:** Question One: Cloud Run auto-scales up to ten containers during quarter-end close; why will those containers not exhaust Postgres connections and crash? Question Two: you put `pgvector` inside our transactional database; when do vector index scans start starving Finance AP writes?

**Sam:** Answer One: every container connects exclusively through managed PgBouncer in transaction-pooling mode, capping active Postgres sockets cleanly while our `SET LOCAL` RLS resets per transaction! Answer Two: fifteen thousand PDFs equal roughly one hundred eighty thousand chunks! With HNSW indexing, Postgres handles two million chunks under thirty milliseconds, giving us eleven-times headroom, plus our explicit sixty-percent CPU revisit trigger to add a read replica!

### Act 3: ARB Questions 3 & 4: NetSuite 6-Hour Outage & Sudden Model Deprecation

**Clara:** Solid math! Question Three: NetSuite suffers a six-hour API outage overnight; do we silently miss fifty supplier invoices forever? Question Four: our LLM vendor deprecates our model snapshot on ninety days notice; how many sprints of rewrite pain does that trigger?

**Sam:** Answer Three: our nightly sync stores a durable `last_synced_at` watermark inside Postgres! If NetSuite goes dark, retries pause safely with backoff. Once NetSuite recovers, our catch-up job pulls every missed invoice cleanly, deduplicated by `UNIQUE external_invoice_id`! Answer Four: because every call flows through `gateway. py`, swapping models is ONE config line validated in three minutes against our sixty golden eval cases!

### Act 4: ARB Questions 5 & 6: Instant Kill Switch & Day-2 Ownership Handoff

**Clara:** Last two questions! Question Five: an upstream AI bug returns garbled drafts at two AM; can on-call kill AI without breaking Procurement's PDF vault or Finance's deterministic variance checks? Question Six: if Sam gets promoted in six months, who owns pager duty?

**Sam:** Answer Five: ONE runtime feature flag turns off LLM drafting in under sixty seconds with zero code deploy! Procurement still uploads PDFs to S3, Legal runs BM25 search, and nightly deterministic variance math never misses a beat! Answer Six: under Meridian's Hub-and-Spoke charter, once usage passes fifty daily staff, Core Platform Engineering co-owns pager duty via Chapter Twenty-Eight's handoff pack!

### Act 5: ARB Verdict: Unanimous Approval With Zero Architectural Rework!

**Clara:** Stepping out of roleplay: THAT is how a non-technical corporate builder earns unanimous Architecture Review Board sign-off on pass one! Notice Sam never pretended to know Linux kernel internals; Sam owned trade-offs, numeric headroom, graceful failure modes, and clear organizational handoff!

**Sam:** Both InfoSec AND the Architecture Review Board are officially cleared! Now we prove every resilience promise live under simulated fire in Chapter Twenty-One! Every single scaling limit, outage recovery watermark, and runtime kill switch sits documented cleanly in Git for the whole org!

### Act 6: Chapter 20 Locked: 6/6 ARB Stress Questions Answered With Hard Math

**Clara:** Chapter Twenty is locked! Meridian Spend Hub cleared the airworthiness board six-for-six with hard math and zero hand-waving! Next up in Chapter Twenty-One: running live 10x load tests, killing running containers mid-upload, and executing a real Point-In-Time Postgres backup restore drill!

**Sam:** Grab our complete 6-Question ARB Defense Cheat Sheet inside the Chapter Twenty study guide! See you in Chapter Twenty-One!
