# S15 Ep 27: Capstone Ch 27: Surviving Meridian's First Live Incident & Blameless Postmortem

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 5 · Launch, Red-Team Bash, Live Ops & Engineering Handoff)  
> **Mental Model:** Commercial Flight Crew Executing A Printed Emergency Checklist Calmly Instead Of Panicking  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Week Three after GA: at 9:14 AM CET, Frankfurt's upstream AI provider suffers a degraded model rollout causing malformed extraction JSON and a spike in DLQ jobs. Clara and Sam walk live through Meridian's 5-step Incident Playbook: contain in 60s, communicate calmly, fail over via gateway, and write a blameless postmortem.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Panicking in Slack during a live outage, guessing randomly at code edits in production, going silent on executive stakeholders, and blaming an individual instead of fixing systemic gaps.
- **Production Rule:** Execute Meridian's printed 5-Step Incident Playbook: (1) Alert fires on DLQ > 5, (2) Assign 1 Incident Commander + flip AI kill-switch/pause in 60s keeping core Vault + Math 100% online, (3) Post a calm 3-line status update to buyers, (4) Fail over Frankfurt `gateway.py` to secondary EU ZDR model validated against golden evals, and (5) Publish a blameless 1-page postmortem within 48 hours.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Draft Meridian Global's live Incident Response Playbook (`docs/INCIDENT_RUNBOOK.md`) and a 1-Page Blameless Postmortem template: define explicit Incident Commander and Comms roles, 60-second AI feature-flag containment steps preserving core PDF/variance availability, EU ZDR secondary failover verification, and concrete engineering action items.
```

### Architecture / InfoSec Review Question

> During a real upstream AI outage in Frankfurt, how quickly can on-call contain bad outputs, keep core Procurement and Finance workflows running, and communicate truthfully to users?

### Drop-In `AGENTS.md` Rule

- **S15-27:** Respond to live incidents with one Incident Commander, 60-second feature-flag containment preserving deterministic core workflows, calm periodic user updates, verified failover, and a blameless postmortem.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: 9:14 AM CET: Alert Three Fires! Frankfurt DLQ Jumps Past 5 Stuck Contracts

**Clara:** Welcome to Chapter Twenty-Seven! Every real production system eventually hits its first live hiccup! Week Three after global launch, at 9:14 AM Frankfurt time, Alert Three pings on-call: `Frankfurt DLQ Depth > 5`! Eleven newly uploaded German supplier PDFs just failed schema validation in five minutes! Zero panic!

**Sam:** Hold this mental model: A Commercial Flight Crew Pulling Out Their Printed Emergency Checklist Calmly Instead Of Guessing Switches Under Stress! Every single safeguard we engineered in Phases Two through Four is about to pay massive dividends right now!

### Act 2: Minutes 1–3: Name 1 Commander, Check Trace ID & Flip Containment Flag!

**Sam:** Minute One: we open `#inc-001` and name ONE Incident Commander so two engineers never step on each other! Minute Two: on-call pastes one DLQ `trace_id` into our zero-PII JSON logs. They spot the exact culprit instantly: our primary Frankfurt LLM endpoint began returning truncated HTTP `502` responses!

**Clara:** Minute Three: on-call pauses ONLY EU AI extraction via our runtime feature flag! Watch our graceful degradation shine! German buyers still upload PDFs in 180 milliseconds and Legal still runs BM25 search! Finance AP keeps resolving nightly deterministic variances, and zero malformed JSON ever touches a confirmed rate card!

### Act 3: Minutes 4–14: Calm User Comms, EU Secondary Failover & Clean Replay!

**Clara:** Minute Four: post ONE calm, transparent banner inside the EU app and Procurement Slack! Tell buyers truthfully: 'Uploads work normally; AI drafts are briefly queued while we switch Frankfurt endpoints, next update in fifteen minutes!' Never go silent when staff spot delays!

**Sam:** Minute Eight: our secondary Frankfurt ZDR model ALREADY passed sixty-five golden evals last month! On-call flips ONE config line in `gateway. py`, resumes EU workers, and replays all eleven DLQ jobs cleanly! By 9:28 AM, fourteen minutes total, all eleven German contracts finish with zero lost files!

### Act 4: Within 48 Hours: The 1-Page Blameless Postmortem (Fix Systems, Never People!)

**Sam:** Within forty-eight hours, we publish a crisp one-page Blameless Postmortem covering five clear facts! We list exact timeline, fourteen-minute delay with zero data loss, upstream `502` root cause, and every safeguard that worked cleanly. Then we commit TWO concrete system improvements!

**Clara:** Improvement One: add an automated circuit breaker inside `gateway. py` failing over to our pre-verified EU backup model automatically after five consecutive upstream `502` errors! Improvement Two: expose a one-click 'Replay DLQ' button in our admin panel! Both land cleanly in Git by Friday! Every real incident should leave Meridian permanently stronger, faster, and more resilient than the morning it broke! That is genuine operational craft!

### Act 5: Why Handling Incident One Calmly Multiplies Executive Confidence

**Clara:** Here is a counterintuitive truth of enterprise leadership: executives do not expect zero vendor hiccups, they judge how calmly and truthfully your team handles the FIRST one! Meridian's VP of Procurement actually messages the CFO praising how smoothly the fourteen-minute failover worked!

**Sam:** With real production resilience proved under fire, let us tackle the organizational adoption engine and builder guild in Chapter Twenty-Eight! Now our operational foundation is battle-tested under live European traffic! Calm incident discipline protects both uptime and executive trust simultaneously!

### Act 6: Chapter 27 Locked: 14-Min Recovery, Zero Data Loss & Blameless Postmortem

**Clara:** Chapter Twenty-Seven is locked! Meridian handled its first live upstream outage calmly in fourteen minutes with zero lost PDFs, transparent updates, and a permanent automated failover upgrade! Next up in Chapter Twenty-Eight: preventing enterprise shelfware by embedding Spend Hub straight into Procurement, AP, and Legal habits!

**Sam:** Grab our 1-Page Blameless Postmortem template and Incident Checklist inside the Chapter Twenty-Seven study guide! See you in Chapter Twenty-Eight!
