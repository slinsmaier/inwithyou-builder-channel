# S15 Ep 19: Capstone Ch 19: Meridian's 1-Page InfoSec & DPO Evidence Packet (Pass On Round One)

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 4 · InfoSec, ARB, Chaos Testing, Observability & FinOps)  
> **Mental Model:** Pre-Cleared Customs Dossier With Every X-Ray, Stamp & Signed Permit Clipped In Exact Order  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Phase Four begins! Most corporate AI projects stall for 8 weeks in Security and Privacy review because builders show up with slideware instead of verifiable artifacts. Clara and Sam assemble Meridian's crisp 1-Page InfoSec & DPO Evidence Packet so CISO and Data Protection sign off in 30 minutes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Walking into a Security and DPO review two days before launch with only a pitch deck, forcing CISO staff to hunt through Slack for 6 weeks asking where data lives and how offboarding works.
- **Production Rule:** Ship a crisp 1-Page InfoSec & DPO Evidence Packet linking directly to 6 verifiable Git/CI artifacts: `docs/ARCHITECTURE.md`, Data Classification + Threat Model, green CI RLS/RBAC/injection test logs, signed ZDR + EU residency vendor addenda, CycloneDX SBOM report, and our AI System Registry entry.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Generate Meridian Global's 1-Page InfoSec & DPO Evidence Packet (`docs/INFOSEC_PACKET.md`) indexing exact proof links for our 6 security gates: 5-Layer data-flow map, Restricted/Confidential field handling, green CI proof for Postgres `FORCE RLS` + 60s Okta revoke + YAML injection blocks, Frankfurt ZDR subprocessor addendum, permissive-only SBOM output, and DPO Limited-Risk EU AI Act determination.
```

### Architecture / InfoSec Review Question

> Rather than promising our controls work, which exact green CI test output and signed vendor addendum prove subsidiary isolation, zero LLM training, and 60-second employee offboarding today?

### Drop-In `AGENTS.md` Rule

- **S15-19:** Prepare a 1-page InfoSec and DPO Evidence Packet linking directly to verifiable Git docs, signed ZDR addenda, SBOM scans, and live CI security test logs before requesting corporate launch sign-off.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Welcome To Phase 4: Why Slideware Stalls InfoSec For 8 Weeks

**Clara:** Welcome to Phase Four of our Meridian Global Capstone! Across Phases One through Three, we built an enterprise-grade Spend Hub. Now comes the gate where eighty percent of corporate builder apps stall for two months: InfoSec and Data Privacy review! Why do most builders get stuck? They book a meeting holding only a glossy PowerPoint promising 'We follow security best practices!'

**Sam:** Hold this mental model: A Pre-Cleared International Customs Dossier With Every X-Ray, Stamp, And Signed Permit Clipped In Exact Order! Security engineers do not hate builders; they hate guessing! Hand them verifiable proof up front, and watch doors fly open!

### Act 2: Evidence Items 1 & 2: Data-Flow Diagram + Live CI Isolation Proof

**Sam:** Our entire InfoSec Evidence Packet fits cleanly on ONE scannable Markdown page inside `docs/INFOSEC_PACKET. md` linking to six hard artifacts! Artifact One: our Chapter Five architecture diagram showing exact storage buckets, Frankfurt vs US borders, and zero browser secrets. Artifact Two: a direct link to last night's green GitHub Actions run proving `FORCE RLS` cross-entity blocks, `403` RBAC isolation, and 60-second Okta session revocation!

**Clara:** Notice how linking live green CI logs flips the room dynamic instantly! Instead of interrogating Sam with skepticism, the InfoSec lead clicks straight into `test_rls_isolation. py`, verifies our `NOBYPASSRLS` Postgres role, and checks off ten questionnaire rows in ninety seconds flat!

### Act 3: Evidence Items 3 & 4: Signed ZDR Subprocessor Contracts + Clean SBOM

**Clara:** Artifacts Three and Four handle supply-chain and legal vendor risk cleanly! Artifact Three attaches Procurement's signed Zero Data Retention enterprise addendum for our cloud AI provider PLUS our green `test_eu_gateway_pin` log proving German prompts never touch US endpoints! Artifact Four attaches Gate Three's CycloneDX Software Bill of Materials confirming zero viral copyleft GPL licenses and zero unpatched critical CVEs!

**Sam:** We pair that with our full-repo `gitleaks` report proving zero API tokens, database passwords, or NetSuite keys ever entered Meridian's Git history!

### Act 4: Evidence Items 5 & 6: YAML Policy Gate + DPO Privacy & Works Council Memo

**Sam:** Artifacts Five and Six speak directly to our European Data Protection Officer and German Works Council! Artifact Five links straight to `policy. yaml` plus our ten blocked prompt-injection tests proving AI cannot send external emails or touch NetSuite! Artifact Six attaches our plain-English DPO Privacy Memo proving strictly B2B supplier data, zero employee performance scoring, and clean Frankfurt residency!

**Clara:** Pro move from seasoned corporate architects: send that one-page packet forty-eight hours in advance! Reviewers read asynchronously, bring only two minor clarifications to the call, and spend the meeting approving rather than discovering!

### Act 5: Live Verdict: Conditional Green Light In 28 Minutes Flat!

**Clara:** Watch what happens inside Meridian's Tuesday review! Because every risk was engineered on Day One instead of taped on at launch, InfoSec, DPO, and Legal move fast! They grant earned approval in twenty-eight minutes with ONE crisp condition: prove a live backup restore drill and kill-switch test before opening to users!

**Sam:** InfoSec even asks permission to share Meridian's `INFOSEC_PACKET. md` across the company as the gold-standard template for every future internal AI team! That single one-page evidence habit turns Security from an eight-week blocker into an energized launch partner!

### Act 6: Chapter 19 Locked: InfoSec & DPO Cleared On Pass One With Live Proof

**Clara:** Chapter Nineteen is locked! Our pre-cleared customs dossier earned InfoSec and DPO sign-off on pass one in under thirty minutes! Next up in Chapter Twenty: walking Meridian Spend Hub live into the Architecture Review Board to answer the six toughest Principal-Engineer stress questions!

**Sam:** Download Meridian's exact 1-Page `INFOSEC_PACKET. md` template inside the Chapter Nineteen study guide! See you in Chapter Twenty!
