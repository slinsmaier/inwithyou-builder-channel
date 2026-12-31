# S11 Ep 16: Outage Autopsies Capstone: The 15-Minute Pre-Mortem Ritual Before Launch

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Series 11 Finale Capstone)  
> **Mental Model:** NTSB Pre-Flight Walkaround Checklist Before Takeoff  
> **Target Runtime:** ~5.2 min

---

## 1. The Workplace Incident

After investigating 15 real-world corporate meltdowns (payroll locks, 40x webhooks, CDN leaks, $180K bot promises, $48K agent loops, cascade wipes, midnight cert blackouts, N+1 storms, cache stampedes, PDF prompt injections, tenant leaks, DST billing bugs, silent DLQs, HR RAG leaks, and 0-byte backups), how do you prevent all 15 in 15 minutes before launch? Clara and Sam turn every black-box lesson into a 5-Station Pre-Flight Walkaround any PM or Ops lead can run.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Celebrating an app when the happy path works in staging and skipping a structured Pre-Mortem imagining how locks, retries, caches, tenants, AI loops, and backups could fail on Monday morning.
- **Production Rule:** Run a 15-minute Pre-Flight Pre-Mortem 5 days before launch across 5 fast stations (3 min each): (1) Data & Migrations (locks, cascades, UTC/BIGINT, PITR), (2) Traffic & Async (N+1, CDN no-store, stampedes, webhooks/DLQ), (3) Identity & Multi-Tenancy (`FORCE RLS`, cert expiry), (4) AI Safety & FinOps (typed refusals, YAML caps, quarantine parser, pre-LLM ACLs), and (5) Rollback & Recovery (60s undo switch + tested restore).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Run a 15-Minute Forensic Pre-Mortem across all 15 failure modes from Outage Autopsies against our codebase and deployment config (DB locks, webhook replays, CDN headers, AI refusals/caps/injection/ACLs, cascades, cert expiry, N+1, stampedes, FORCE RLS, UTC/cents, DLQ recon, backup drills). Return a crisp Pass/Fix table.
```

### Architecture / InfoSec Review Question

> If this launch causes a Sev-1 outage next Tuesday morning, which of the 15 classic failure modes is most likely to hit us, and what concrete code or CI check closes it before takeoff?

### Drop-In `AGENTS.md` Rule

- **S11-16:** Run the 15-Minute 5-Station Forensic Pre-Mortem five days before every major corporate launch, turning all 15 Outage Autopsy failure modes into verified CI checks and a tested 60-second rollback before real traffic arrives.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Fifteen Black Boxes Opened; One Shared Root Pattern

**Clara:** Welcome to Episode Sixteen, our official Finale Capstone of Series Eleven, Outage Autopsies! Across fifteen black-box investigations, we watched payroll freeze, webhooks bill forty X, bots invent refund guarantees, and backups turn into zero-byte ghosts!

**Sam:** Pause and notice ONE astonishing thread uniting all fifteen meltdowns! Every single one of those apps worked FLAWLESSLY on the happy path on a developer laptop! Zero syntax errors, green staging screens, smiling demo stakeholders! Every crash happened ONLY when real production physics hit an unguarded shortcut!

**Clara:** Use our capstone mental model: The Pilot's Fifteen-Minute Pre-Flight Walkaround! Aviation became the safest industry on Earth NOT by hiring superhuman pilots with perfect memories. It turned every painful historical crash into a fast, calm, repeatable pre-flight checklist you walk BEFORE the wheels ever leave the runway!

### Act 2: Station 1 & 2 (Minutes 0–6): Data Vault & Traffic Pipes

**Clara:** Five days before any major launch, gather PM, Ops, and Engineering for ONE calm fifteen-minute Pre-Mortem! Station One (Minutes zero to three) checks the Data Vault: do migrations set a two-second `lock_timeout` and `CONCURRENTLY` indexes? Are financial foreign keys `ON DELETE RESTRICT` with `archived_at` soft deletes? Is time strictly UTC and money strictly `BIGINT` cents?

**Sam:** Station Two (Minutes three to six) inspects the Traffic and Async Pipes! Are list screens paginated with eager `JOIN`s and PgBouncer pooling? Do hot Redis keys carry TTL jitter and Single-Flight locks? Do webhooks verify HMAC, deduplicate `event_id`, return `202`, and ring a Slack bell if `dlq_depth > 0` plus nightly dollar reconciliation?

### Act 3: Station 3 & 4 (Minutes 6–12): Identity Walls & AI Policy Gates

**Clara:** Station Three (Minutes six to nine) checks Identity and Security Walls! Does every authenticated route emit `Cache-Control: private, no-store`? Does Postgres enforce `FORCE RLS` under a `NOBYPASSRLS` role with a CI bare-`SELECT` test? And is every TLS cert and OAuth secret registered in our Secrets Vault with 30-14-7 alerts?

**Sam:** Station Four (Minutes nine to twelve) stress-tests every LLM and Agent! Does policy RAG enforce verbatim citations, post-checked numbers, and honest fail-closed refusals? Do agents run behind `max_steps`, 2-error circuit breakers, and hard dollar caps? Are untrusted PDFs parsed with ZERO tools behind YAML allowlists? And does wiki RAG filter Okta ACLs BEFORE chunks reach the LLM?

### Act 4: Station 5 (Minutes 12–15): Rollback Switch & Verified Recovery

**Clara:** Station Five (Minutes twelve to fifteen) tests your Eject Seat! If something still goes sideways on Tuesday morning, can we flip off the new feature flag or roll back inside sixty seconds? When did our automated weekly backup restore last prove exact RTO on a real server? And who are our named Incident Commander and Comms Lead?

**Sam:** Notice the psychological magic of a Pre-Mortem! Instead of asking 'is everyone confident?' (which makes shy engineers nod yes), you say: 'Fast-forward to next Tuesday: our launch just caused a Sev-1! Take two minutes and name the exact weak link that broke!' Hidden risks pour straight onto the table immediately!

### Act 5: Automate the Walkaround With Our Series 11 AGENTS.md Pack

**Sam:** Better yet, you do not have to hold all fifteen black boxes in your head! Drop our Series Eleven `AGENTS. md` Guardrail Pack directly into your repository! Your coding assistant automatically audits migrations, webhooks, CDN headers, RLS policies, and agent budgets BEFORE opening a pull request!

**Clara:** The highest compliment in corporate software is a boring launch Tuesday where nothing pages, nothing leaks, and customers quietly love the product.

### Act 6: Heroic 3 AM Firefighting vs. 15-Minute Pre-Flight Calm

**Sam:** Sixteen forensic Outage Autopsies complete! Every single case gives you a memorable mental model, the exact culprit line, and the permanent CI guardrail!

**Clara:** And Season Two keeps rolling right away with Series Twelve: Build It Right Season Two, sixteen end-to-end vertical AI and agentic corporate blueprints built safe from Day One!

### Act 7: Series 11 Closed: Walk All Five Stations Before Every Takeoff

**Sam:** Run the 15-Minute Five-Station Pre-Mortem five days before every launch, drop our 16-rule Series Eleven `AGENTS. md` pack into your repo, and turn painful outages into boring, predictable launches!

**Clara:** You are officially cleared for takeoff! Grab the printable 1-Page Pre-Flight Walkaround in the Episode Sixteen guide, and we will see you next in Series Twelve!
