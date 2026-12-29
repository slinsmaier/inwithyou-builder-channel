# S02 Ep 20: The 30-Minute Pre-Launch Builder Audit

> **Series:** AI-Assisted Building & Context Engineering (Phase 4 · From Prototype to Corporate Production)  
> **Mental Model:** Final Certificate of Occupancy  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

Before rolling an AI-built internal tool out to 250 employees on Monday morning, an Operations director runs one calm 30-minute audit across four gates and catches a missing backup schedule and an un-rate-limited export route before a single user logs in.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Excited teams push straight from 'looks great in staging' to full company rollout, skipping final verification of auth, backups, rollback drills, and cost caps until Monday morning traffic exposes them.
- **Production Rule:** Run the 30-Minute Four-Gate Builder Audit before every launch: Gate 1 Blueprint & Diffs (SPEC + AGENTS + clean Git), Gate 2 Security Red-Team (SSO + IDOR 403 + zero secrets), Gate 3 Stress & Recovery (2K seed rows + backups + rollback), Gate 4 Handoff & Cost Caps.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Run our final 30-Minute Production Readiness Audit across four gates: (1) SPEC.md alignment and passing tests, (2) hostile security check for IDOR/secrets/rate limits, (3) pagination and backup/rollback readiness, and (4) LLM/cloud spend caps and HANDOFF.md. Output a GO / NO-GO scorecard.
```

### Architecture / InfoSec Review Question

> Can you walk us through your pre-launch readiness scorecard proving security, durability, cost controls, and rollback are verified?

### Drop-In `AGENTS.md` Rule

- **S02-20:** Before every production release, execute the Four-Gate Production Readiness Audit and block launch on any red security, durability, or cost-cap finding.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Calm Friday Audit That Prevented a Monday Outage

**Sam:** Welcome to Episode Twenty, our finale for AI-Assisted Building and Context Engineering. Picture an Operations director on Friday afternoon, three days before rolling a new internal tool out to two hundred fifty employees.

**Sam:** Instead of crossing her fingers, she spends thirty calm minutes running one structured four-gate audit. She catches a missing daily database backup toggle and an un-rate-limited CSV export, fixes both in ten minutes, and enjoys her weekend.

**Clara:** Every commercial building needs one final document before employees walk through the front doors: the Certificate of Occupancy. Today we pull all twenty episodes together into your reusable thirty-minute launch audit.

### Act 2: Gate 1 & Gate 2: Blueprint Integrity and Hostile Security

**Clara:** Minutes zero to seven: Gate One, Blueprint and Code Hygiene. Confirm SPEC.md matches what the app actually does, your AGENTS.md guardrails sit in the repo, zero silent mock data exists, and every Given-When-Then acceptance test passes green on a clean Git branch.

**Sam:** Minutes eight to fifteen: Gate Two, Hostile Security Check. Open a fresh read-only thread and run our five-attack red-team sweep.

**Clara:** Confirm corporate SSO handles identity and every record route returns 403 on cross-user tampering. Check for zero private keys in browser code or Git history, parameterized SQL, and active rate limits.

### Act 3: Gate 3 & Gate 4: Real Pressure, Recovery & Cost Caps

**Clara:** Minutes sixteen to twenty-three: Gate Three, Pressure and Recovery. Verify pagination and exports against two thousand ugly synthetic rows. Confirm automated database backups are turned on, health checks return 200, and you know the exact one-click rollback step.

**Sam:** Minutes twenty-four to thirty: Gate Four, Cost and Continuity. Confirm monthly budget alerts and per-user LLM token caps are active, verify HANDOFF.md runs cleanly from a fresh clone, and list any known shortcuts transparently.

### Act 4: Go vs. No-Go: Zero Guessing on Launch Day

**Clara:** Make the decision binary. A minor UI spacing tweak can ship next week. Any red mark on security, data durability, or unbounded cost is an automatic NO-GO until fixed and re-tested.

**Sam:** Step back and look at how far you have come without memorizing a single coding language. You write crisp specs, govern context, direct parallel crews, scan diffs in sixty seconds, red-team your own code, and ship with confidence.

**Sam:** Even better: run this thirty-minute audit with one teammate clicking through the staging app while you watch silently. Fresh hands spot confusing buttons in ten seconds.

**Clara:** Silent user testing catches what builders go blind to. Pair five minutes of silent observation with our four-gate scorecard and you are ready to launch.

### Act 5: Your Complete Builder Toolkit in One Repo

**Clara:** Every corporate project you ever build with AI rests on those four living plain-English files: SPEC.md for intent, AGENTS.md for standing orders, TESTS.md for automated proof, and HANDOFF.md for clean partnership.

**Sam:** Grab the complete twenty-rule Series Two AGENTS.md pack and all twenty study guides free in the description link below, and drop them straight into your next repo.

### Act 6: Your Final Launch-Gate Prompt

**Clara:** Before every single launch, open a fresh thread and paste this finale prompt. Run our Four-Gate Production Readiness Audit across Spec and Tests, Hostile Security, Scale and Backups, and Cost Caps plus HANDOFF.md, and print an honest GO or NO-GO scorecard.

**Sam:** You now command the Architect's Drafting Table. Up next in Series Three, we enter Corporate InfoSec, Privacy, and Compliance through our Airport Customs mental model. You will handle SOC2, PII, and security questionnaires calmly.
