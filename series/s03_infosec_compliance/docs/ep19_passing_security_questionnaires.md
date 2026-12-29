# S03 Ep 19: Answering the 15 Classic InfoSec Intake Questions Cleanly

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 4 · Threat Modeling & Incident Readiness)  
> **Mental Model:** Pre-Filled Airport Customs Fast-Track Form  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Finance Ops builder opens a forty-row corporate InfoSec intake spreadsheet packed with intimidating terms like authn mechanism, data residency, RBAC granularity, and RPO/RTO. Halfway through guessing answers, she sends back vague replies that trigger three extra weeks of follow-up emails.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders leave security intake cells blank, write vague guesses like 'handled by cloud', or exaggerate controls not yet wired in code, triggering immediate follow-up holds.
- **Production Rule:** Translate every InfoSec intake form into four predictable clusters (Data & Privacy, Auth & Access, Infrastructure & Recovery, Vendors & AI), answer strictly from verified repo facts, and mark any missing gap transparently with a fix date.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Read our repository code, schema, and config files and draft crisp, strictly verified answers to the 15 classic corporate InfoSec intake questions. Flag any control that is NOT yet implemented in code as GAP instead of guessing.
```

### Architecture / InfoSec Review Question

> Are your questionnaire answers backed directly by live code, tests, and cloud settings you can demonstrate today?

### Drop-In `AGENTS.md` Rule

- **S03-19:** Never exaggerate or guess security questionnaire responses; derive every answer directly from verified repository code and cloud configs, labeling unimplemented controls explicitly as open gaps.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Forty-Row Spreadsheet That Freezes Builders

**Sam:** You finish building an awesome internal tool, file your launch request, and an email drops a forty-row InfoSec intake spreadsheet onto your desk. AuthN protocol, encryption ciphers, data residency, RBAC matrix, RPO and RTO.

**Sam:** Most non-technical builders panic and type vague guesses like 'handled by AWS' or 'standard login'. InfoSec immediately bounces the spreadsheet back with twenty follow-up questions and three weeks of delay.

**Clara:** Here is the reassuring secret. Whether a corporate security form has fifteen rows or eighty rows, almost every question falls into four repeating clusters. You have already mastered every single one across this series.

### Act 2: Cluster 1 & 2: Data Passports and Identity Locks

**Clara:** Cluster one covers Data and Privacy. Name your High-Watermark tier and state whether PII, PHI, or PCI enters. Pin the exact US or EU storage region, and state your automated retention clock. Four crisp sentences settle ten rows.

**Sam:** Cluster two covers Auth and Access. State corporate OIDC SSO via Okta or Entra, plus HttpOnly Secure cookies with fifteen-minute revocation. Add your four-role RBAC matrix with Default Deny and your automated 403 IDOR tests.

**Clara:** Notice how zero buzzwords appear there. Concrete facts like fifteen-minute expiry and four named roles save reviewers an hour of back-and-forth.

### Act 3: Cluster 3 & 4: Infrastructure Recovery and Vendors/AI

**Clara:** Cluster three covers Infrastructure and Recovery. State TLS in transit, AES-256 at rest, and a private database with zero public ports. Point to your append-only audit_events table. Finally, cite managed Point-in-Time Recovery backups giving a five-minute RPO and one-hour RTO.

**Sam:** Cluster four covers Vendors and AI. List your complete third-party Vendor Inventory with existing corporate DPAs and automated GitHub Dependabot scanning. Confirm enterprise Zero Data Retention AI endpoints with zero training, plus deterministic code gates capping any AI writes.

**Clara:** Look how clean that is. Four plain-English paragraphs cover ninety percent of the security rows every Fortune 500 intake team asks.

### Act 4: Never Exaggerate: How 'Honest Gap' Answers Win Faster

**Clara:** One rule matters more than every acronym combined: NEVER bluff a Yes on a security form. If SCIM sync or rate limiting is not wired yet, write clearly: Open Gap, planned before pilot launch, tracked in issue twelve. Reviewers grant fast conditional approvals to honest owners and freeze bluffers permanently.

**Sam:** Even better: make your coding agent read the actual repository before drafting answers. Give strict orders to verify every claim against live code and mark anything missing as GAP.

**Clara:** An honest gap with a real target date signals maturity. Reviewers often help you close it in ten minutes instead of rejecting your ticket.

### Act 5: Save Your Answers Once, Reuse on Every Future Review

**Sam:** What turns a good intake spreadsheet into an instant approval with zero follow-up emails?

**Clara:** Attach direct links to your passing 403 tests, schema summary, and Trust Center PDFs right beside your answers. When a reviewer clicks one link and sees live evidence, they mark Approved immediately without delay. Save that master sheet once and reuse it cleanly on every annual renewal and new stakeholder review.

### Act 6: Your Code-Verified Questionnaire Prompt

**Clara:** Next time an intake spreadsheet lands in your inbox, paste it alongside this prompt. Draft concise answers strictly verified against our live repo code and configs. Cite the exact file proving each control, and explicitly flag anything unimplemented as GAP.

**Sam:** Forty scary rows reduced to four calm clusters. Next up is our Series Three finale, Episode Twenty: assembling the Two-Page InfoSec Launch Packet that gets fast sign-off on the very first pass.
