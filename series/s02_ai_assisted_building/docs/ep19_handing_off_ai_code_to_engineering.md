# S02 Ep 19: Handing an AI Prototype to Engineering Cleanly

> **Series:** AI-Assisted Building & Context Engineering (Phase 4 · From Prototype to Corporate Production)  
> **Mental Model:** Delivering As-Built Blueprints  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Product Operations lead dumps a zip file of 140 unformatted AI-generated files into Slack asking Core Engineering to 'just put this in production by Friday.' Engineering pushes back for two months because nobody knows how it runs, what data it touches, or what shortcuts hide inside.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders toss messy un-tested prototype repos over the fence expecting engineers to productionize mystery code overnight, triggering justified defensive pushback.
- **Production Rule:** Deliver an As-Built Handoff Packet: crisp 1-page `SPEC.md`, `ARCHITECTURE.md` data & auth map, `.env.example` (zero secrets), passing acceptance test command, and an honest Known Shortcuts list.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Generate a clean Engineering Handoff Packet in HANDOFF.md containing: one-command local setup, data schema summary, auth boundaries, passing test results, and an honest list of every shortcut or TODO engineering should harden.
```

### Architecture / InfoSec Review Question

> Can a brand-new engineer clone this repository, understand its data and security model in ten minutes, and run all tests locally?

### Drop-In `AGENTS.md` Rule

- **S02-19:** Before handing off any repository to engineering, generate HANDOFF.md with local setup steps, schema/auth map, verified test results, .env.example, and an explicit Known Shortcuts section.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Slack Zip-File Handoff That Burned Bridges

**Sam:** A Product Ops lead built an internal workflow tool with an AI agent and zipped up one hundred forty files. She dropped the zip into Core Engineering's Slack saying: ninety percent done, can you ship this by Friday?

**Sam:** Core Engineering politely put it at the bottom of the backlog for two months. Why do senior engineers flinch so hard when business teams hand over AI-built prototypes?

**Clara:** Because the moment engineering deploys your code, they carry the two-AM pager for it forever. Handing someone mystery code with zero tests and hidden shortcuts feels like handing them an uninspected electrical box and walking away.

### Act 2: Delivering As-Built Blueprints

**Clara:** When a commercial building transfers to facilities management, the architect hands over clean As-Built Blueprints. Every shutoff valve is labeled, every circuit is mapped, and open items sit on a candid punch list. That same courtesy turns engineers from blockers into your biggest allies.

**Sam:** And here is the best part: if you followed Series Two, your AI agent can assemble eighty percent of that handoff packet in fifteen minutes.

**Clara:** Nothing earns a Staff Engineer's respect faster than radical clarity. Hand them a working validated flow, a clean Postgres schema with passing tests, and the exact three shortcuts you intentionally left to harden.

### Act 3: The Five-Item Engineering Handoff Packet

**Sam:** Walk me through the exact five files inside a gold-standard handoff repository.

**Clara:** Item one: SPEC.md plus real pilot numbers showing how many employees actually need this tool. Item two: a clean README with one-command local setup and a secret-free dot-env example file. Item three: a plain-English map of database tables and API auth checks.

**Clara:** Item four: your automated Given-When-Then tests running green right out of the box. And item five, the magic trust builder: an honest Known Shortcuts section listing what still needs enterprise hardening, like wiring corporate SCIM or load-testing exports.

### Act 4: The Right Framing: Validation, Not '90% Done'

**Sam:** Notice how simply retiring the phrase 'it is ninety percent done' transforms the meeting. Calling it a validated reference build with known hardening gaps invites engineering in as experts instead of treating them like a deployment button.

**Clara:** And give engineering full permission to keep your clean slices OR rewrite specific parts using your SPEC.md and tests as the exact blueprint. Zero ego, maximum launch speed.

**Sam:** Record one two-minute screen walkthrough clicking through the core flow and drop the link at the top of HANDOFF.md. Engineers love seeing the intended UX in two minutes.

**Clara:** A two-minute clip plus passing tests answers ninety percent of engineering's questions before the first kickoff call even begins.

### Act 5: The Ten-Minute Clone Test Before You Hand It Over

**Clara:** Before sending the repo link, ask your coding agent to run the Fresh-Clone Test. Confirm zero committed API keys, clean install, working synthetic seed data, and green tests from a blank folder.

**Sam:** When an engineer clones your repo during the kickoff call and sees passing tests in under five minutes, your project jumps straight to the top of the sprint board.

### Act 6: Your As-Built Handoff Prompt

**Clara:** Run this prompt before inviting engineering into your repo. Generate HANDOFF.md with one-command local setup, a secret-free env template, our schema and auth map, raw passing test results, and an honest list of known shortcuts to harden.

**Sam:** Clean blueprints, zero burned bridges. Next up is our Series Two finale, Episode Twenty: the complete 30-Minute Pre-Launch Builder Audit you can run before every single release.
