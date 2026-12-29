# S02 Ep 04: Writing AGENTS.md Standing Orders That Stick

> **Series:** AI-Assisted Building & Context Engineering (Phase 1 · Blueprint Before Concrete)  
> **Mental Model:** Jobsite Safety Rules Posted on the Wall  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Product team pastes a six-page company engineering wiki into their CLAUDE.md file. Because the file is bloated with generic slogans, the coding agent ignores the one buried line banning unauthenticated endpoints and ships an open admin route to staging.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders either skip AGENTS.md completely (repeating the same reminders in every chat) or dump ten pages of vague style prose that dilutes the agent's attention and gets ignored.
- **Production Rule:** Keep AGENTS.md short, concrete, and binary: stack boundaries, forbidden shortcuts, required verification commands, and escalation stops where the agent must ask a human first.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our AGENTS.md file. Flag any vague slogans that cannot be verified objectively, and tighten the list to under twenty concrete do-and-never-do rules with exact test commands.
```

### Architecture / InfoSec Review Question

> Which corporate security and data rules are permanently codified in the repository's agent instructions, and how are they enforced before merge?

### Drop-In `AGENTS.md` Rule

- **S02-04:** Keep AGENTS.md under two pages of concrete, testable rules covering stack defaults, forbidden shortcuts, mandatory verification commands, and human approval stops.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Six-Page Rulebook Nobody Followed

**Sam:** A Product Operations team wanted to be extra responsible, so they copied their entire six-page corporate engineering wiki straight into CLAUDE.md. Write clean code, think about scale, delight customers, stay secure.

**Sam:** Two hours later, their coding agent shipped a completely open admin endpoint to staging. One buried line on page five banned unauthenticated routes, and the agent sailed right past it.

**Clara:** Think of an actual construction site. Nobody reads a six-page binder taped to the fence. Every worker reads the bright safety sign bolted by the door: hard hats on, cut power before wiring, call inspector before concrete.

### Act 2: Jobsite Safety Rules vs. Corporate Slogans

**Clara:** Files like AGENTS.md, CLAUDE.md, or cursor rules load automatically into every single session. That makes every line expensive desk space. Every rule you put there must be binary and testable.

**Sam:** Give me a live before-and-after rewrite. How do I turn a vague corporate wish into a rule an AI agent actually obeys?

**Clara:** Delete write secure code. Write instead: never store tokens in localStorage, never build raw SQL strings, and require server-side role checks on every POST, PATCH, and DELETE route. One glance tells you pass or fail.

**Sam:** Notice how every one of those rules is written in plain English. You do not need to write code syntax to write an enforceable standing order.

### Act 3: The Four Sections of a High-Signal AGENTS.md

**Clara:** Keep your entire AGENTS.md under eighty lines split into four tight sections. Section one: Locked Stack and Paths. Tell the agent your exact database, auth provider, and folder layout so it never invents a second framework.

**Clara:** Section two: Forbidden Shortcuts. List the five to ten AI default traps you ban outright. Section three: Verify Commands. Give the exact test or lint command the agent must run and pass before claiming a task is finished.

**Sam:** And section four is Stop and Ask Gates. What belongs behind a mandatory human stop sign?

**Clara:** Four moments require the contractor to stop and ask you first. Changing database schema tables, adding any new vendor API, altering permission rules, and sending money or external emails.

### Act 4: Compound Learning: Grow Rules From Real Bugs

**Sam:** Should a builder spend two hours trying to imagine every possible rule on day one, or grow the file as they build?

**Clara:** Start with our baseline Architecture AGENTS.md pack from Series One, then grow it from real scars. Every time the agent makes a mistake you never want to see again, add one sharp line to AGENTS.md.

**Sam:** Say the agent formats European invoice dates in US month-day order. You fix that bug once, then add one rule: store all timestamps in UTC and format display dates via one shared helper.

**Clara:** Fix a chat bug once and it returns next Tuesday. Add one sharp line to AGENTS.md and that lesson becomes permanent across every teammate and every future thread.

### Act 5: Keep It Lean: Prune Quarterly

**Clara:** One discipline keeps AGENTS.md sharp over months: prune it whenever it crosses eighty lines. Move long reference tables or module deep dives into a docs folder and link to them only when needed.

**Sam:** Right, because AGENTS.md sits on the workbench for every single turn. Keep the wall sign short, and store the full blueprints in the filing cabinet.

### Act 6: The AGENTS.md Audit Prompt

**Clara:** If you already have an instruction file, run this audit prompt today. Read our AGENTS.md, flag every vague slogan that cannot be tested objectively, and tighten the file to under twenty crisp rules with exact verify commands.

**Sam:** Short wall sign, zero ignored safety gates. In Episode Five, we break the biggest rookie mistake in AI building: asking for the whole app at once instead of thin vertical slices.
