# S02 Ep 06: Plan Mode: Make the AI Interview You First

> **Series:** AI-Assisted Building & Context Engineering (Phase 2 · Directing the General Contractor)  
> **Mental Model:** Pre-Construction Permit Sign-Off  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Marketing Ops director asks a coding agent to add customer export to a campaign portal. Without pausing to plan, the agent edits nineteen files, rewrites the user table, and breaks SSO login across the entire staging environment.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents jump straight into editing files on the first message, silently refactoring unrelated modules and making irreversible schema guesses before the builder sees the plan.
- **Production Rule:** Force Plan Mode on every non-trivial change: require the agent to list exact files it will touch, schema impacts, risk checks, and clarifying questions before writing a single line of code.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Stay in read-only Plan Mode. Propose the exact files you will edit, any database or auth changes, three clarifying questions for me, and how we will verify the change. Do not edit files until I reply APPROVED.
```

### Architecture / InfoSec Review Question

> Did a human builder review the change scope, affected files, and security impacts before the AI agent modified production code?

### Drop-In `AGENTS.md` Rule

- **S02-06:** Start every feature or bug fix in read-only Plan Mode; list exact target files, assumptions, and test checks, and wait for explicit builder approval before editing.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Nineteen-File Export Surprise

**Sam:** A Marketing Ops director asked her coding agent for one tiny feature: add a CSV export button to the campaign table. She hit enter, stepped away for coffee, and came back to nineteen edited files.

**Sam:** The CSV button worked, and somehow the agent also upgraded two packages, renamed a user column, and broke company SSO login across staging. Why do agents touch so much extra stuff?

**Clara:** Because coding agents have an action bias. The moment you ask for an export, the contractor grabs a sledgehammer and starts opening walls it thinks look tidy to clean up along the way.

### Act 2: Pre-Construction Permit Sign-Off

**Clara:** On a commercial jobsite, nobody starts cutting pipes until the architect signs the work permit. In AI coding tools, that permit check is Plan Mode.

**Sam:** When I keep the agent in read-only Plan Mode, what should a good plan actually look like to a non-engineer?

**Clara:** Look for four short items in plain English. First, the exact list of files the agent intends to touch. Second, any database or permission changes. Third, two or three questions where your intent was ambiguous. Fourth, how we will verify the change works.

**Sam:** So if I asked for a CSV export button and the plan lists nineteen files including the login folder, I spot the blast radius in five seconds and say stop.

### Act 3: Turn the Agent Into an Interviewer

**Clara:** The best non-technical builders flip the table: they tell the AI to interview them before writing code. Ask it to surface the three sharpest business decisions hiding inside your request.

**Sam:** For our CSV export, a sharp agent immediately asks: should the export include only the active filter or all ten thousand rows? Should customer email columns be scrubbed for non-admins? Should large exports run in a background job?

**Clara:** Answering those three questions takes twenty seconds in English and just saved you an accidental PII leak and a server timeout.

### Act 4: Four Red Flags Inside Any AI Plan

**Sam:** Even if I cannot read TypeScript, what are the four red flags I can spot instantly when scanning an AI's written plan?

**Clara:** Red flag one: it edits folders unrelated to your slice, like touching auth during a reporting tweak. Red flag two: it installs new npm or Python packages you never approved. Red flag three: it has no verification step. Red flag four: it drops or renames live database columns.

**Sam:** Any PM or Ops lead can scan for those four red flags in fifteen seconds and reply: remove the auth edits and drop the extra library, then proceed.

### Act 5: The Two-Step Approve Gate

**Clara:** Make this a reflex on every task larger than a typo fix. Turn one is strictly read-only planning and questions. You answer the questions, trim any bloat, and reply with one clear word: APPROVED.

**Sam:** Once the plan is locked, execution runs super fast and rarely wanders off track because every ambiguity is already settled.

**Clara:** Plus that written plan doubles as your change record. When InfoSec or a senior engineer asks why three files changed, you have the exact plain-English reasoning already written down.

### Act 6: Your Copy-Paste Plan Mode Wrapper

**Clara:** Keep this three-line wrapper ready for every feature request. Stay in read-only Plan Mode first. List the exact files you will edit, ask three clarifying questions, state how we will test it, and wait for my reply APPROVED before editing.

**Sam:** Sign the permit before the saw turns on. Next in Episode Seven, we tackle why great builders lock their data model before asking the AI to draw a single pretty screen.
