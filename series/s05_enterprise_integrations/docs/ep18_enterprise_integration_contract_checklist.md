# S05 Ep 18: The Enterprise Integration Contract Checklist (S05 Capstone)

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 3 · Legacy Bridges, iPaaS & Governance)  
> **Mental Model:** The Signed Bilateral Customs Treaty  
> **Target Runtime:** ~5.2 min

---

## 1. The Workplace Incident

Two corporate teams connect their apps over casual Slack messages with zero written contract, causing months of finger-pointing whenever fields drift, rate limits fire, or month-end totals miss by $12,000.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders connect two production corporate systems informally without signing off on field ownership, service accounts, rate limits, idempotency, DLQ replay, or daily reconciliation, creating unmaintainable glue that fails audits.
- **Production Rule:** Commit a 1-page INTEGRATION_CONTRACT.md for every external system before writing code, locking down all four pillars: Identity & Auth, Transport & Pacing, Integrity & Recovery, and Ownership & Tie-Out.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Generate a 1-page INTEGRATION_CONTRACT.md for our new external system bridge covering all 18 Series 05 rules across four pillars: (1) System-of-Record field map and API style/version, (2) scoped service account + Secrets Manager + sandbox interlocks, (3) rate limits, cursors, HMAC webhooks, Outbox + deterministic idempotency keys, and (4) DLQ alert/replay UI + daily reconciliation count + shared owner alias.
```

### Architecture / InfoSec Review Question

> Show me your signed 1-page Integration Contract naming the System of Record per field, service account scopes, retry/DLQ recovery path, and daily reconciliation check.

### Drop-In `AGENTS.md` Rule

- **S05-18:** Before coding any external SaaS, CRM, or ERP integration, commit a 1-page INTEGRATION_CONTRACT.md locking down field ownership, scoped service account auth, pinned adapter schema, pacing/idempotency/outbox controls, DLQ replay, and daily reconciliation.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Congratulations: You Just Built An Armored Postal Network

**Clara:** Welcome to Episode Eighteen, the Capstone of Series Five: Enterprise Integrations! Across seventeen episodes, we walked through every corner of the Armored Postal Network: REST vs. Bulk APIs, service accounts, 429 jitter backoff, cursor tokens, HMAC webhooks, Outbox tables, Salesforce, NetSuite, SFTP, Workato, DLQ replay UIs, adapters, and safe simulators.

**Sam:** Now let us pack ALL eighteen rules onto ONE single page every corporate builder can paste straight into Git before connecting two systems. The One-Page Integration Contract, our Signed Bilateral Customs Treaty!

### Act 2: Pillar 1 & Pillar 2: Ownership, Auth & Pacing Locked On Paper

**Clara:** Pillar one is Scope, Ownership. And Auth: write down which system is System of Record for each field. Whether the bridge lives in approved iPaaS or Git-versioned code, the exact pinned API version behind your single-file Adapter. And the dedicated least-privilege service account stored in your Secrets Manager.

**Sam:** Pillar two is Transport and Pacing. Confirm Bulk APIs for anything over one thousand rows, cursor loops with a five-minute updated_at watermark overlap. Bounded outbound concurrency honoring Retry-After headers with jittered backoff. And zero personal employee tokens anywhere!

### Act 3: Pillar 3 & Pillar 4: Integrity, Recovery & Daily Proof

**Clara:** Pillar three is Integrity: every inbound webhook checks raw-body HMAC, five-minute freshness, and Postgres UNIQUE event_id. Every critical outbound write uses a Postgres Transactional Outbox paired with a deterministic persisted idempotency key or vendor UPSERT. Every SFTP bridge uses dot-tmp atomic renames and SHA-256 hashes. Pillar four is Operations and Tie-Out: DLQ depth alerts, an audited Replay UI, a daily count and exact-cents reconciliation check. And a shared team owner alias like revops-alerts@company.com!

**Sam:** Plus our three-layer testing proof: CI passes on offline chaos fixtures, Staging runs against real Sandboxes with live-key boot interlocks. And non-prod alerts sink safely into an internal mailbox!

### Act 4: Drop The 18-Rule Series 05 AGENTS.md Pack Into Your Repo

**Sam:** Remember: you do not need to memorize all eighteen rules! Grab our companion Series Five AGENTS.md Guardrails Pack from the repo. And drop it straight into your project root so your AI coding agent checks every single integration trap BEFORE writing a line of sync code!

**Clara:** Walk into an Architecture Review Board holding a signed one-page Integration Contract backed by offline chaos tests and a daily tie-out bot. And Engineering stops worrying about shadow glue forever.

**Sam:** Already have three messy scripts running at work today? Do not rewrite all three overnight! Pick your highest-risk finance or CRM sync this Monday, run our eighteen-point checklist against it, move it off personal logins onto a scoped service account. And add a five-line daily Slack count tie-out first!

**Clara:** Small incremental wins beat giant rewrites every single time. One scoped service account and one daily tie-out cut ninety percent of silent operational risk in a single afternoon!

**Sam:** Keep that signed one-page Integration Contract right inside your repo's docs folder next to SPEC.md! Whenever a new engineer or auditor joins the project six months later, they understand every external bridge in two minutes flat.

### Act 5: Series 05 Complete: Next Stop: Cloud Ops, CI/CD & FinOps

**Sam:** Eighteen episodes down! Your apps now talk safely across Salesforce, NetSuite, Workday, Slack, SFTP, and Workato on armored rails.

**Clara:** Where do all these hardened apps actually launch, deploy, monitor, and control cloud bills without shocking Finance? Next up in Series Six: Commercial Airport Operations, covering Git, CI/CD, Cloud Ops, and FinOps. See you on the runway!

**Sam:** Share that one-page Integration Contract with both the sending team and the receiving admin before writing code. Five minutes of alignment on paper beats five weeks of debugging mystery midnight sync bugs!
