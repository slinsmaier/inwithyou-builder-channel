# S02 Ep 16: When to Throw a Prototype Away vs. Harden It

> **Series:** AI-Assisted Building & Context Engineering (Phase 4 · From Prototype to Corporate Production)  
> **Mental Model:** Cardboard Model vs. Steel Frame  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Strategy team builds a quick weekend AI mockup to test a new customer pricing flow. When leadership loves the demo, the team tries to duct-tape real billing, SSO, and compliance onto the fragile mockup instead of rebuilding cleanly, burning five weeks fighting hidden shortcuts.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Sunk-cost attachment tricks teams into stretching a weekend vibe-coded demo into a mission-critical production app, stacking patches over broken schemas and fake auth forever.
- **Production Rule:** Label every build upfront as either a Cardboard Discovery Model (built to learn in 48 hours and throw away) or a Steel-Frame Production App (spec-first, schema-first, SSO-first), and use a 3-signal rubric to decide whether to harden or restart cleanly.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit this prototype honestly against production corporate standards (SSO auth, normalized Postgres schema, row locks, automated tests, zero hardcoded secrets). Recommend whether to harden in place or keep SPEC.md and rebuild cleanly from scratch.
```

### Architecture / InfoSec Review Question

> Was this codebase built as a disposable discovery prototype or engineered on a durable production foundation from day one?

### Drop-In `AGENTS.md` Rule

- **S02-16:** Explicitly classify every repo as DISCOVERY PROTOTYPE or PRODUCTION APP in README.md; never promote a discovery prototype directly to production without passing the full architecture and security gate.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Duct-Taped Weekend Demo

**Sam:** Welcome to Phase Four: From Prototype to Corporate Production. A Strategy team built a super slick weekend AI demo to test a brand-new enterprise pricing workflow with three friendly customers.

**Sam:** Leadership loved it and said, awesome, launch it to all four hundred reps next month. Instead of starting clean, the team tried to duct-tape SSO, Postgres, and audit logs onto the weekend demo. Five painful weeks later, they still had bugs everywhere.

**Clara:** Throwing a prototype away is never a failure. A prototype's job is discovering what users actually want in forty-eight hours. Trying to live inside a cardboard model is how good ideas get crushed.

### Act 2: Cardboard Model vs. Steel Frame

**Clara:** When an architect shows a client a new headquarters lobby, they glue together a cardboard scale model in an afternoon. Nobody walks up to that cardboard model and says, great, pour concrete inside it and let four hundred employees move in.

**Sam:** Because in software, the cardboard model runs in Chrome and looks almost identical to steel. Executives see real buttons clicking and assume you are ninety percent done.

**Clara:** Solve that expectation gap on minute one: stamp a loud banner on every discovery mockup saying DISCOVERY PROTOTYPE · FAKE DATA · NOT FOR PRODUCTION. Protect your future self from accidental promotion.

### Act 3: Three Signals That Say Rebuild Cleanly

**Sam:** Say I already have a working AI prototype that stakeholders love. How do I decide in ten minutes whether to harden it in place or start a fresh repo?

**Clara:** Check three structural beams. Signal one: are the database tables flat, messy, or missing foreign keys? Signal two: was authentication bolted on in browser code instead of server SSO? Signal three: are there zero automated integration tests?

**Clara:** If two or more of those three beams are cracked, rebuild cleanly. With AI coding tools, rebuilding from your proven SPEC.md on a clean Postgres and SSO foundation takes three days instead of five weeks of wrestling legacy junk.

### Act 4: What You Always Keep When You Rebuild

**Sam:** Notice that throwing away the demo code wastes almost nothing. You keep every validated user workflow, every exact screen screenshot, every learned edge case, and your updated SPEC.md.

**Clara:** In the AI era, code is cheap to regenerate. Validated business clarity is the expensive asset. Keep the clarity and regenerate clean steel.

**Sam:** How do you tell an excited VP that we are keeping the design and rebuilding the foundation without sounding like we wasted a week?

**Clara:** Say: our forty-eight-hour prototype validated the exact workflow users want. Now we are pouring the permanent production foundation in three days so InfoSec clears launch fast.

### Act 5: When Hardening in Place Actually Works

**Sam:** On the flip side, when should a builder keep the repo and harden it in place?

**Clara:** When you followed Series Two from day one: you locked SPEC.md, poured normalized Postgres tables first, built thin slices with real server auth, and kept your codebase under twenty clean files. Then hardening is just adding edge-case tests, monitoring, and backup checks.

### Act 6: Your Honest Keep-or-Rebuild Audit Prompt

**Clara:** Before promising leadership a launch date on any prototype, open a fresh thread and ask this. Audit our prototype honestly against corporate standards: Postgres schema integrity, server SSO, and automated tests. Tell me directly whether we should harden in place or carry SPEC.md into a clean rebuild.

**Sam:** Cardboard models teach fast; steel frames carry real loads. Next in Episode Seventeen, we unpack running multiple AI coding agents in parallel without creating merge chaos.
