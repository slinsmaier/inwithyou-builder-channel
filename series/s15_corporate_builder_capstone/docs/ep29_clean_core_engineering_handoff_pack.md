# S15 Ep 29: Capstone Ch 29: The Clean Core Engineering Handoff Pack (Zero Over-The-Wall Resentment)

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 5 · Launch, Red-Team Bash, Live Ops & Engineering Handoff)  
> **Mental Model:** Handing Over A Commercial Building With Full As-Built Blueprints, Labeled Breaker Panels & Spare Keys  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Every VP of Engineering dreads inheriting undocumented AI prototypes from business teams! Clara and Sam deliver a textbook Core Engineering Handoff Pack, local 1-command onboarding, clean Architecture Decision Records, on-call runbooks, and crisp Product-vs-Platform shared ownership.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Tossing a fragile prototype with zero tests, zero local setup docs, and hidden tribal knowledge over the wall to Engineering expecting them to own pager duty overnight.
- **Production Rule:** Execute a clean 2-week Shadow-and-Reverse-Shadow handoff backed by 5 artifacts: 1-command local Docker onboarding (`make dev` running offline in <5 min), Architecture Decision Records (`docs/adr/`), alert-linked Runbooks, green 6-Gate CI + 65 Golden Evals, and an explicit Product-vs-Platform RACI dividing roadmap ownership from infra/on-call.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Assemble Meridian Global's Core Engineering Handoff Pack (`docs/HANDOFF_PACK.md`): verify 1-command offline local setup (`make dev && make test`), generate 5 concise Architecture Decision Records (Monolith, Single Postgres + `pgvector`, `FORCE RLS`, Deterministic Reconciliation, ZDR AI Gateway), link all 5 alert runbooks, and define our clean Sam-vs-Core-Eng RACI.
```

### Architecture / InfoSec Review Question

> Can a brand-new platform engineer clone `meridian-spend-hub`, run every offline unit and RLS test locally in under 15 minutes, and trace why every major architecture choice was made?

### Drop-In `AGENTS.md` Rule

- **S15-29:** Hand graduated apps to Core Engineering with 1-command offline local setup, concise Architecture Decision Records (ADRs), alert-linked runbooks, green CI evals, and a 2-week shadow/reverse-shadow transition.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why VPs Of Engineering Normally Dread 'Business-Built AI Apps'

**Clara:** Welcome to Chapter Twenty-Nine! Ask any VP of Engineering their worst nightmare! A business team builds a hot AI prototype and signs up two hundred internal users. Then they toss an undocumented repo over the wall yelling "Congrats, you own two-AM pager duty Monday!" That single move poisons builder-engineering trust for years!

**Sam:** Hold this mental model: Handing Over A Completed Commercial Building With Full As-Built Blueprints, Every Breaker Labeled Clearly, And A Guided Walkthrough! Today we graduate Meridian Spend Hub with zero friction!

### Act 2: The 5-Item Handoff Pack That Makes Senior Engineers Smile On Day 1

**Sam:** Our Core Engineering Handoff Pack rests on five concrete artifacts right inside Git! First: one-command local onboarding (`make dev && make test`) spinning up Docker Postgres, Redis, mock Okta, and offline AI in under five minutes! Second: five crisp Architecture Decision Records explaining WHY we chose a Monolith, single Postgres `pgvector`, `FORCE RLS`, deterministic math, and regional ZDR routing!

**Clara:** Those five short Architecture Decision Records are pure gold! Six months later, when a new engineer wonders 'Why did we put `pgvector` inside Postgres instead of spinning up Pinecone?' they read ADR-002 in sixty seconds, see the atomic `FORCE RLS` guarantee and our two-million-chunk revisit threshold, and never break a vital invariant by accident!

### Act 3: The 2-Week Shadow & Reverse-Shadow Transition (Zero Cold Drops!)

**Clara:** Execute the transition cleanly across two calm weeks! Week One, Shadow: Sam and our pilot engineer lead deploys, DLQ checks, and weekly eval runs while our incoming Platform squad shadows live! Week Two, Reverse-Shadow: Platform engineers run a real canary deploy, a staging PITR restore, and one golden eval addition while Sam sits quietly in the co-pilot seat!

**Sam:** Every single snag a fresh engineer hits during Week One gets fixed straight in `README. md` the same afternoon until clone-to-green-tests takes under fifteen minutes! Watching a fresh platform engineer clone the repo, boot Docker Postgres, and pass sixty-five offline evals in fifteen minutes proves our handoff pack truly works!

### Act 4: Crisp Product-Vs-Platform RACI (Sam Stays Product Owner, Eng Owns Ops!)

**Sam:** Notice we never vanish completely! Our one-page RACI divides duties cleanly! Sam stays Product Owner managing Procurement, AP, Legal priorities, CFO savings tracking, and curating new Golden Eval cases! Core Platform Engineering owns Terraform, on-call SLOs, Postgres upgrades, and security patches! InfoSec and Legal co-review `policy. yaml` edits!

**Clara:** Look at the reaction from Meridian's VP of Engineering! She tells the CEO directly: 'If every internal team delivered `FORCE RLS`, six CI gates, ADRs, and sixty-five golden evals like Sam's squad, we would double company velocity overnight!'

### Act 5: Now Sam Has Bandwidth To Scale Meridian's Next High-ROI Workflow!

**Clara:** That clean graduation is the ultimate corporate builder multiplier! Spend Hub runs durably under Platform SLOs, while Sam's golden template repo now powers Meridian's next internal AI initiative in half the time!

**Sam:** One final Phase Five milestone remains before our CFO Board Pitch! In Chapter Thirty, we prove external SOC2 and ISO 42001 auditors can verify Meridian Spend Hub in ten calm minutes with zero spreadsheet panic!

### Act 6: Chapter 29 Locked: 15-Min Onboarding, 5 ADRs & Clean Core Eng Co-Ownership!

**Clara:** Chapter Twenty-Nine is locked! Full as-built blueprints, labeled breaker panels, fifteen-minute local setup, and two-week reverse-shadowing graduated Spend Hub into Core Engineering with genuine pride! Next up in Chapter Thirty, closing Phase Five: exporting ten-minute SOC2 and ISO 42001 audit evidence automatically straight from Git and Postgres!

**Sam:** Grab our Core Engineering Handoff Pack, 5 ADR templates, and RACI matrix inside the Chapter Twenty-Nine study guide! See you in Chapter Thirty!
