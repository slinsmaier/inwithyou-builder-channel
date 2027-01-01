# S15 Ep 32: Capstone Ch 32: Unlocking V2 Safely (Duplicate SaaS Radar, ERP Drafts & Zero Bloat)

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 6 · Boardroom ROI, V2 Roadmap & Master 25-Hour OS)  
> **Mental Model:** Adding A Approved Second Wing To A Solid Building Without Removing Load-Bearing Columns  
> **Target Runtime:** ~6.2 min

---

## 1. The Workplace Incident

Success creates its own danger: after Meridian's board win, ten departments flood Sam with forty feature requests! Clara and Sam apply ruthless V2 scoping to capture the remaining $1.0M duplicate SaaS leak and safe NetSuite draft writebacks while preserving every V1 security invariant.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Saying 'yes' to all 40 post-launch executive wishes at once or relaxing `policy.yaml` to let AI push autonomous payments straight into NetSuite.
- **Production Rule:** Rank V2 strictly by hard-dollar ROI and operational risk: ship (1) Okta/SSO license utilization sync catching Meridian's final $1.0M duplicate SaaS seat leak deterministically, (2) NetSuite *draft* credit-memo creation strictly behind human AP approval + idempotency keys, and (3) keep autonomous wire execution permanently in the Non-Goals wall.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design Meridian Global's V2 Architecture Addendum (`docs/V2_SPEC.md`): integrate read-only Okta/IdP seat-usage sync into Postgres + dbt Gold marts to expose duplicate SaaS licenses across 12 entities, add human-approved NetSuite *draft* dispute writeback with `Idempotency-Key` and audit trail, check all Chapter 02 scaling revisit triggers, and preserve zero autonomous payout walls.
```

### Architecture / InfoSec Review Question

> Now that V2 introduces our very first outbound write call into NetSuite, what guarantees that neither a buggy retry nor a hijacked AI agent can ever post a live bank payout?

### Drop-In `AGENTS.md` Rule

- **S15-32:** Evolve successful V1 apps into V2 through strict ROI ranking and Architecture Addenda; gate every new outbound ERP write behind draft-only API scopes, human approval, idempotency keys, and re-verified security tests.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Second-System Trap: How Success Quietly Ruined Great V1 Apps

**Clara:** Welcome to Chapter Thirty-Two! Right after a big boardroom victory hits the most dangerous moment in software architecture: the Second-System Trap! Suddenly ten vice presidents ping Sam asking for forty brand-new features, custom ERP replacements, and 'Can the AI just auto-pay small vendor bills?'

**Sam:** Hold this mental model: Adding A Clean, Engineered Second Wing To A Rock-Solid Building Without Ever Knocking Out A Single Load-Bearing Column! Every new V2 capability must clear the EXACT same spec, threat model, and eval bar as V1! Disciplined V2 evolution protects everything that earned CFO and InfoSec trust in the first place!

### Act 2: V2 Pillar 1: Catching The Final $1.0M Duplicate SaaS Leak Deterministically

**Sam:** Remember Chapter One's third cash-leak bucket: one million dollars in duplicate regional SaaS seats across twelve countries! Notice how cleanly V2 attacks it with ZERO AI hallucination risk! We add one read-only nightly Okta app-assignment sync pulling inactive seat counts straight into Postgres and joining them inside our `dbt` Gold mart against active software contracts!

**Clara:** Instantly Procurement sees three separate Meridian subsidiaries paying full retail for identical project-management tools with forty percent inactive seats! Pure deterministic SQL uncovers the final million-dollar consolidation win cleanly!

### Act 3: V2 Pillar 2: Safe NetSuite Draft Writebacks (NEVER Live Payouts!)

**Clara:** V2 Pillar Two saves Finance AP five hours every week by pushing approved dispute credit memos straight into NetSuite! Watch our iron security discipline on Meridian's very first outbound ERP writeback! First: our NetSuite OAuth service account holds ONLY `create_draft_credit_memo` scope, with ZERO permission to release bank wires! Second: ONLY a human Finance AP click invokes the write, NEVER an LLM tool! Third: every call sends a database-backed `Idempotency-Key` so retries never create duplicate memos!

**Sam:** And we keep automated bank wires permanently inside our Non-Goals wall! NetSuite's treasury controls stay right where external auditors want them! Separating draft memo preparation from final treasury posting gives Finance AP huge speed gains with zero added payout risk!

### Act 4: Checking Our Chapter 02 Numeric Revisit Triggers Before Spending On Infra

**Sam:** Before V2 ships, someone naturally asks 'Now that twelve countries run live, should we migrate to microservices yet?' Check our exact Chapter Two numeric thresholds! Peak Postgres CPU sits at twenty-four percent versus our sixty-percent trigger! Vector chunks sit at two hundred forty thousand versus two million! Peak PDF queue sits at forty-two jobs per minute versus five hundred!

**Clara:** Telemetry rules over hype! Our boring Modular Monolith still carries massive headroom, keeping cloud bills tiny and feature delivery blazing fast! Refusing premature complexity saves Meridian hundreds of thousands in unnecessary engineering overhead!

### Act 5: Updating Docs, Threat Model & Golden Evals Inside The Exact Same V2 PR

**Clara:** Because V2 adds ONE new outbound scope (`create_draft_credit_memo`), we update `docs/ARCHITECTURE. md` in the exact same PR and run a crisp fifteen-minute delta review with InfoSec! No starting from scratch, zero compliance drift!

**Sam:** V2 ships via zero-downtime canary deploys in three calm weeks, pushing Meridian's verified savings past one point four million dollars annualized!

### Act 6: Chapter 32 Locked: Sharp V2 Shipped, Draft-Only ERP & Zero Bloat!

**Clara:** Chapter Thirty-Two is locked! Our second wing captured Meridian's final million-dollar leak without removing a single load-bearing security column! Next up in Chapter Thirty-Three: cloning Meridian Spend Hub into a reusable Golden Starter Template powering Meridian's 30-Day Corporate Builder Guild! That turns one successful project into a repeatable enterprise playbook!

**Sam:** Grab our V2 Architecture Addendum and Draft-Only ERP Writeback checklist inside the Chapter Thirty-Two study guide! See you in Chapter Thirty-Three!
