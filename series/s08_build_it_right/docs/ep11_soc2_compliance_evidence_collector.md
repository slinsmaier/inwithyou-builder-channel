# S08 Ep 11: Blueprint 11: Automated SOC2 & ISO 27001 Compliance Evidence Collector

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Finance & Operations Blueprints)  
> **Mental Model:** The Notary Camera Stamping Sealed Vault Envelopes Every Night  
> **Target Runtime:** ~4.8 min

---

## 1. The Workplace Incident

Every October, Engineering and IT burn three miserable weeks hunting down 180 manual screenshots of GitHub branch protection, Okta MFA logs, and AWS backup settings for SOC2 auditors. Clara and Sam architect an automated Compliance Evidence Collector: deterministic zero-token nightly API collectors, SHA-256 tamper-evident hash manifests, WORM Object Lock S3 vaults, least-privilege read-only tokens, real-time control drift alerts, and a scoped read-only Auditor Portal.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run manual screenshot hunts once a year, grant an evidence collector full read-write admin keys across GitHub and AWS, store mutable evidence files on normal disks, and let external auditors browse all company data.
- **Production Rule:** Use deterministic stdlib collectors authenticated with strictly read-only scoped tokens to snapshot control states nightly, write raw JSON + SHA-256 digests into WORM S3 Object Lock buckets, flag control drift (e.g. disabled MFA or unlocked main branch) inside 24 hours, and expose an auditor-only portal strictly scoped to the active audit period.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold our Automated SOC2 Evidence Collector: normalized Postgres tables (controls, evidence_runs, artifact_manifests, drift_alerts, auditor_grants) with ON DELETE RESTRICT, deterministic nightly collectors using strictly read-only GitHub/Okta/AWS tokens (zero write permissions), WORM S3 Object Lock artifact storage with SHA-256 integrity hashes, daily drift alerts on failing controls, and a time-boxed read-only Auditor Portal.
```

### Architecture / InfoSec Review Question

> How do you prove to an external CPA auditor that nobody silently edited last month's evidence JSON before audit week, and can the collector's own API keys modify production GitHub or AWS settings?

### Drop-In `AGENTS.md` Rule

- **S08-11:** Build compliance evidence collectors strictly on read-only least-privilege API tokens and deterministic nightly schedules: seal every artifact with a SHA-256 hash inside WORM Object Lock storage, alert on control drift within 24 hours, and scope external auditor access strictly to the audit window.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Killing The Three-Week October Screenshot Panic

**Clara:** Welcome to Episode Eleven of Build It Right! Today we architect an internal tool that saves Engineering, IT, and Compliance hundreds of painful hours every single year. An Automated SOC2 and ISO 27001 Evidence Collector.

**Sam:** Every October our SOC2 Type Two auditor sends a spreadsheet asking for one hundred eighty proofs. GitHub branch protection settings, Okta MFA enforcement, AWS RDS encryption flags, and quarterly access reviews! Engineers lose three weeks taking dated browser screenshots, only to discover someone accidentally turned off branch protection in April!

**Clara:** Picture our mental model: An Automated Notary Camera Stamping Sealed Vault Envelopes Every Night At Midnight! You never scramble once a year to reconstruct April's settings. Every single night, deterministic software photographs live API states, seals them with tamper-proof hashes, and alerts you the morning ANY lock slips open!

### Act 2: Layer 1: Zero-Token Deterministic Collectors & Read-Only Keys

**Sam:** First security law! A collector touching GitHub, Okta, AWS, and Jira could become a nightmare target if it held write keys! What exact permissions should it get?

**Clara:** Zero write scopes, EVER! Provision dedicated read-only service roles. GitHub metadata-read only (never source-code push), AWS SecurityAudit managed read-only policy, and Okta read-only org-report token! And run every nightly check in pure deterministic Python standard library code with ZERO LLM tokens and zero hallucinated summaries!

**Sam:** And what if Jira is down for maintenance at midnight while GitHub, Okta, and AWS succeed? Never abort the whole collection run! Save the three passing controls cleanly, retry Jira with exponential backoff, and flag Jira as INCOMPLETE until collected.

### Act 3: Layer 2: WORM Object Lock Vaults & SHA-256 Tamper-Evident Manifests

**Sam:** Auditors always ask: 'How do I know an engineer did not quietly edit last April's JSON file yesterday to fake a passing control? '

**Clara:** Two bulletproof proofs! First, write every raw vendor API response plus collection timestamp straight into an AWS S3 bucket configured with Object Lock in WORM mode (Write Once. Read Many) for seven years! Not even an AWS root admin can overwrite or delete a locked object before expiry. Second, store each object's SHA-256 hash chained to the previous run inside an append-only Postgres artifact_manifests table with ON DELETE RESTRICT!

### Act 4: Layer 3: Continuous 24-Hour Control Drift Detection

**Sam:** Notice the massive business upgrade over static screenshots! If an engineer disables GitHub branch protection during an emergency hotfix on April third. Forgets to turn it back on, our midnight evaluator flags CONTROL DRIFT within twenty-four hours and opens a linked Jira remediation ticket automatically!

**Clara:** External SOC2 auditors LOVE seeing an automated drift alert on April third paired with a closed remediation proof on April fourth! That proves your continuous controls actually operate all year.

**Clara:** Map each automated collector ONCE to a control_mappings table covering SOC2, ISO 27001, and PCI! Collecting GitHub branch protection once automatically satisfies three separate compliance audits every year.

### Act 5: Layer 4: Time-Boxed Read-Only Auditor Portal & Zero PII Bloat

**Clara:** When audit season starts, NEVER email giant zip files! Issue external auditors a time-boxed. Read-only login scoped strictly by Postgres RLS to their exact audit window (for example, Jan 1 through Dec 31). Their assigned SOC2 criteria, auto-expiring thirty days after report issuance!

**Sam:** Collect strictly minimal metadata too: pull user ID, active status, and MFA boolean from Okta, NEVER home addresses or HR notes! Zero accidental PII inside auditor downloads.

**Clara:** Log every single artifact an external CPA views or downloads inside audit_events! You always hold a crystal-clear chain of custody showing exact evidence delivery timestamps.

### Act 6: AI Default Trap vs. Continuous WORM Evidence Vault

**Sam:** Verify three automated offline tests in CI before launch. A simulated unprotected branch triggers FAIL plus drift alert, a tampered mock file mismatches its SHA-256 manifest digest loudly. An auditor session for 2026 cannot query 2025 evidence rows under Postgres RLS!

**Clara:** Three miserable weeks of manual engineering scramble collapse into ten calm minutes clicking Export Audit Packet!

### Act 7: Final Sign-Off: Read-Only, Tamper-Proof, Continuous Compliance

**Sam:** Read-only nightly API collectors, WORM Object Lock buckets with SHA-256 manifests, twenty-four-hour drift alerts. A time-boxed read-only Auditor Portal! Every envelope sealed automatically.

**Clara:** Grab our Blueprint Eleven study guide! Next in Blueprint Twelve: a Meeting Transcript-to-Salesforce CRM Sync Copilot that updates deal notes cleanly without hallucinating pipeline fields!
