# S02 Ep 13: Escaping Infinite AI Bug-Fix Loops

> **Series:** AI-Assisted Building & Context Engineering (Phase 3 · Verification Without a CS Degree)  
> **Mental Model:** Stop Patching Drywall Over a Leak  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Strategy manager spends three maddening hours telling an AI coding tool 'that still does not work' while watching it apologize, rewrite the same login file nine times, and leave behind a tangled pile of hacky patches.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** When builders reply 'still broken, fix it' without raw error evidence, coding agents guess blindly, stack band-aid patches on top of bad patches, and spiral deeper inside a polluted context thread.
- **Production Rule:** Enforce the Two-Strike Rule: after two failed fix attempts, revert the failed edits with Git, collect the exact raw error trace or failing test reproduction, open a fresh thread, and demand root-cause diagnosis before any new code.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Stop editing code. Read this exact error message and network status code. List the top three root-cause hypotheses and add one temporary log or failing test to prove which hypothesis is true before proposing a fix.
```

### Architecture / InfoSec Review Question

> When AI-generated fixes fail repeatedly, do you revert cleanly to a known-good Git commit and isolate root cause instead of shipping layered workarounds?

### Drop-In `AGENTS.md` Rule

- **S02-13:** Never apply more than two blind fix attempts to the same bug; stop editing, write a minimal failing reproduction test or inspect raw error traces, confirm root cause, and only then apply one clean fix.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Three-Hour Apology Spiral

**Sam:** Every single AI builder knows this nightmare. Something breaks, you type, hey, that still did not work. The agent replies, I apologize, I see the issue now, rewrites fifty lines, and it breaks in the exact same way.

**Sam:** A Strategy manager got trapped in that loop for three solid hours last week. Nine patches later, the login bug was still broken and three other screens had stopped loading. Why do agents spiral like that?

**Clara:** Because without raw evidence, the agent is guessing in the dark. Each failed patch leaves broken code and messy logs on the workbench, making guess number four even worse than guess number one.

### Act 2: Stop Patching Drywall Over a Leak

**Clara:** Picture water dripping down a hallway wall. Telling a contractor 'still wet, fix it' makes them slap a thicker coat of drywall mud and fresh paint over the stain. Five minutes later, water bleeds right back through.

**Sam:** So 'the Save button does nothing' is just the wet paint stain. The actual leaking pipe might be a 403 permission error, a missing database column, or a bad JSON field name.

**Clara:** Never send a vague complaint like 'it still fails' to a coding agent. Always hand it raw crime-scene evidence: the exact terminal stack trace, the exact HTTP status code from the browser Network tab, or the exact failing test output.

### Act 3: The Two-Strike Reset Rule

**Sam:** Give me a hard circuit breaker so I never burn three hours in a bug spiral ever again.

**Clara:** Adopt the Two-Strike Rule. Strike one: paste the raw error and let the agent try a clean fix. Strike two: if it still fails, stop editing immediately. Revert both failed attempts back to your last clean Git checkpoint.

**Clara:** Next, open a brand-new chat thread with zero failed baggage. Paste the exact raw error and the two files involved, and instruct the agent to diagnose first without editing code.

### Act 4: How to Grab Raw Evidence in Ten Seconds

**Sam:** Where does a non-engineer grab crime-scene evidence in ten seconds? Open Chrome DevTools, click the Network tab, click the failing button once, and copy the red line showing the exact URL, status code, and response body.

**Clara:** Pair that with the last twenty lines from your server terminal log. Handing those two snippets to a fresh AI thread turns a two-hour mystery into a thirty-second root-cause diagnosis.

**Sam:** And check the browser Console tab right beside Network. Red JavaScript errors tell the agent the exact file and line number where the screen crashed.

**Clara:** Never paraphrase an error message in your own words. Copy the exact red text verbatim so the agent sees the real clue immediately.

### Act 5: Prove the Bug With a Failing Test First

**Clara:** Want the fastest trick senior engineers use with AI tools? Tell the agent to write a tiny automated test that reproduces the exact bug and fails red first. Only after you see that red failure should it edit application code to make the test turn green.

**Sam:** Not only does that force the agent to understand the real bug, that test stays in your repo forever so the exact same bug can never sneak back.

### Act 6: Your Circuit-Breaker Prompt

**Clara:** Next time a bug survives two attempts, revert with Git, open a fresh thread, and send this. Stop editing code. Read this raw error trace, list the top three root-cause hypotheses, write a failing test proving which one is true, and wait for my go-ahead before fixing.

**Sam:** Two strikes, clean revert, fresh evidence, fast fix. Next in Episode Fourteen, we flip the AI into an adversarial home inspector and make it red-team its own code before InfoSec ever sees it.
