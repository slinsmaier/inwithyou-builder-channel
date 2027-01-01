# S15 Ep 22: Capstone Ch 22: Zero-PII Structured Logs, Trace IDs & High-Signal On-Call Alerts

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 4 · InfoSec, ARB, Chaos Testing, Observability & FinOps)  
> **Mental Model:** Aircraft Cockpit Flight Recorder Tracking Every Switch With Zero Passenger Names Printed On Tape  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

When a Frankfurt buyer says 'My contract upload failed ten minutes ago,' how does on-call pinpoint the exact root cause in 60 seconds without ever dumping confidential pricing or PII into Datadog or Cloud Logging? Clara and Sam wire Meridian's clean 3-pillar observability stack.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Scattering unstructured `print()` or `console.log(req.body)` calls that dump supplier bank IBANs and contract pricing into shared log buckets, while setting 40 noisy CPU alerts everybody mutes.
- **Production Rule:** Emit structured JSON logs propagating one `trace_id` across Browser -> API -> Postgres -> Redis Worker -> AI Gateway, attach an automated PII/secret redactor before log emission, and configure exactly 5 high-signal SLO alerts (5xx burn rate, p95 latency, DLQ growth, daily AI spend spike, and `POLICY_DENY` security events).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Implement Meridian Global's structured observability middleware (`governance/telemetry.py`): generate/propagate `X-Trace-Id` across HTTP requests and Redis background jobs, emit structured JSON logs with automated regex/field scrubbing stripping IBANs, emails, and raw contract text, expose a `trace_id` error code in user UI banners, and define 5 actionable alert rules.
```

### Architecture / InfoSec Review Question

> If an on-call engineer searches production logs to debug a failed PDF upload, is it guaranteed that zero supplier bank IBANs, employee emails, or raw contract paragraphs appear in log search?

### Drop-In `AGENTS.md` Rule

- **S15-22:** Emit PII-scrubbed structured JSON logs carrying a single end-to-end `trace_id` across web, queue, and AI layers, and alert strictly on user-facing symptoms, DLQ growth, spend spikes, and security blocks.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Raw console.log() Creates Both Blindness AND Privacy Breaches

**Clara:** Welcome to Chapter Twenty-Two! Watch one of the sneakiest ways otherwise secure apps fail privacy audits! A helpful builder prints `logger. info(request_payload)` while debugging! Suddenly confidential German pricing clauses, supplier bank IBANs, and employee emails sit in plain text inside shared cloud logs for ninety days!

**Sam:** Hold this mental model: An Aircraft Cockpit Flight Recorder Tracking Every Exact Switch, Timestamp, And Pressure Reading With ZERO Passenger Names Or Private Conversations Printed On Tape! Today we wire Meridian's zero-PII observability!

### Act 2: One Distributed trace_id Linking Browser Click To Background Worker

**Sam:** When any user clicks a button in Meridian Spend Hub, Layer Two generates one short unique `trace_id` like `tr_9f4a21`! That exact ID flows through FastAPI logs, travels inside our Redis PDF job payload, and tags our AI Gateway receipt. It even displays calmly on any amber user error banner as `Support Ref: tr_9f4a21`!

**Clara:** Now picture Friday afternoon! A Frankfurt buyer messages support: 'Upload failed, Ref `tr_9f4a21`!' On-call pastes ONE string into log search and views the full stitched timeline in five seconds! They see 180ms presigned upload, ClamAV clean, encrypted PDF OCR timeout, and clean DLQ quarantine. Total diagnosis: under sixty seconds!

### Act 3: Automated PII & Secret Scrubbing Middleware (Tested In CI!)

**Clara:** Never rely on humans remembering not to log sensitive fields! We wrap Python's JSON logger inside an allowlist serializer plus an automated PII redactor! Log lines emit ONLY numeric metrics, UUIDs, status codes, and event names, while regex scrubbers automatically replace any stray email address, IBAN, or bearer token with `[REDACTED]`!

**Sam:** Our CI test deliberately passes a fake German IBAN and contract clause through error handlers and asserts zero sensitive bytes ever reach stdout! That automated log-hygiene test guarantees no future pull request ever leaks customer data into Datadog or Cloud Logging!

### Act 4: Kill Alert Fatigue: Wire Strictly 5 High-Signal Actionable Alerts

**Sam:** Nothing ruins production ops faster than alert fatigue! When Slack fires forty trivial warnings a day about sixty-percent CPU blips, everyone mutes the channel and misses the real outage! Meridian configures strictly FIVE high-signal alerts tied straight to real user pain or security!

**Clara:** Alert One: HTTP `5xx` error rate exceeds one percent for five minutes. Alert Two: dashboard p95 latency passes five hundred milliseconds. Alert Three: Dead-Letter Queue grows above five stuck contracts. Alert Four: daily AI gateway spend hits eighty percent of cap. Alert Five: ANY `POLICY_DENY` injection attempt! And EVERY alert includes a direct one-click link to its exact troubleshooting runbook! Keeping alerts tightly tied to user pain ensures on-call engineers act in seconds rather than muting Slack!

### Act 5: A Live Health Dashboard That Even Non-Engineers Understand At A Glance

**Clara:** Finally, pin ONE clean five-panel operations cockpit showing API uptime, Postgres pool utilization, Redis queue depth, AI token burn, and overnight `dbt` test status! Both Sam AND Meridian's VP of Engineering can check system health in five seconds every morning!

**Sam:** Zero blind spots, zero leaked customer data in logs, and zero noisy alert spam! Every morning at standup, business owners and platform engineers look at the exact same five green health lights!

### Act 6: Chapter 22 Locked: Zero-PII Flight Recorder, Trace IDs & 5 Actionable Alerts

**Clara:** Chapter Twenty-Two is locked! Meridian's zero-PII flight recorder stitches every browser click through workers and AI calls cleanly with five actionable alerts! Next up in Chapter Twenty-Three: shipping database changes and new releases safely with zero-downtime Expand-And-Contract migrations and one-click rollbacks!

**Sam:** Grab `telemetry. py` and our 5-Alert SLO config inside the Chapter Twenty-Two study guide! See you in Chapter Twenty-Three!
