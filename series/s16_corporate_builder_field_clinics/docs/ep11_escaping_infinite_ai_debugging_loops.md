# S16 Ep 11: Field Clinic 11: Breaking Out Of Infinite AI Debugging Loops In 3 Steps

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 2 · AI Coding IDE & Prompt Rescue Clinics)  
> **Mental Model:** Pulling Over To Check The Actual Map Instead Of Turning Left Three Times In A Foggy Alley  
> **Target Runtime:** ~4.2 min

---

## 1. The Workplace Incident

We have all been trapped here: you paste an error, the AI says 'Aha! Fixed it!', the exact same error returns ten times in a row, and your code turns into mangled spaghetti. Clara and Sam prescribe the exact 3-Strike Circuit Breaker.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Pasting the same truncated error message 12 times while letting the AI randomly edit 8 files and install unnecessary libraries out of desperation.
- **Production Rule:** Enforce the 3-Strike Rule: after 2 failed fixes, STOP letting the AI guess code edits! (1) Revert messy guesses cleanly via Git, (2) Force pure diagnosis first ('Write ZERO code, add 3 diagnostic print/log lines or inspect the exact full traceback and state 3 hypotheses'), and (3) Verify the minimal reproducer in a fresh session.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
STOP editing application code. Do NOT propose a fix yet. Read the complete error stack trace below, list 3 distinct root-cause hypotheses ranked by probability, and propose ONE tiny read-only check or log statement to prove which hypothesis is actually true.
```

### Architecture / InfoSec Review Question

> When an AI coding agent struggles with a bug, do we stop it from installing random unapproved npm/pip packages just to make an error disappear?

### Drop-In `AGENTS.md` Rule

- **S16-11:** Enforce a strict 3-Strike Debugging Breaker: after 2 failed AI fixes, revert speculative edits, ban code changes until the model proves root cause with full trace evidence, and never let desperate loops install unvetted packages.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 'Aha! Now I See The Issue!' Loop That Burns Two Whole Hours

**Clara:** Welcome to Clinic Eleven! You know this painful loop by heart! An error pops up. You paste it to your AI IDE. It cheerfully replies: 'Aha! Now I see the exact problem! ' It rewrites fifty lines, and the EXACT same error pops right back up! Ten tries later, your agent starts installing weird random packages and deleting working code out of sheer panic!

**Sam:** Hold this mental model: Stopping The Car In A Foggy Alley To Turn On The Dome. Light And Read The Real Map Instead Of Flooring The Gas Through Three More Wrong Turns! Enforce our strict Three-Strike Breaker!

### Act 2: Step 1: After Strike Two, Revert Messy Guesses & Ban Code Edits!

**Sam:** Step One fires automatically the instant Fix Two fails! STOP pasting errors! First, revert the two messy failed edits cleanly back to your last green Git commit so layers of broken band-aids vanish! Second, tell the agent in bold: 'DO NOT EDIT ANY CODE YET! Diagnosis ONLY! '

**Clara:** When you ban code edits temporarily, the model stops rushing to guess patches and actually reads the entire file, environment variables, and real network response!

### Act 3: Step 2: Feed Full Raw Evidence & Demand 3 Ranked Root-Cause Hypotheses

**Clara:** Step Two gives the doctor real X-rays! Most builders paste ONLY the bottom single error line (`TypeError: undefined`), starving the model of clues! Paste the COMPLETE raw traceback, HTTP status code, and exact command run! Then ask: 'List three distinct hypotheses for why this happened, and give me ONE read-only diagnostic check proving which one is actually true! '

**Sam:** Eight times out of ten, that single diagnostic check exposes something wonderfully simple. A missing environment variable, a wrong port, or a stale browser cache, without rewriting a single function!

### Act 4: Step 3: If Still Stuck, Isolate A 10-Line Minimal Reproducer In A Fresh Model!

**Sam:** What if one model STILL misses the root cause? Open a spotless fresh thread using a DIFFERENT frontier model family, paste ONLY your proven facts and the ten failing lines. Watch a fresh pair of eyes nail the exact bug on turn one!

**Clara:** One huge security bonus: NEVER let a looping AI install brand-new unvetted npm or Python packages just trying to silence a compiler warning! Check `package. json` and `requirements. txt` whenever you escape a loop! When you hit Strike Three and open a spotless fresh thread with a different frontier model, give it pure evidence instead of your old theories. Paste only four things: the exact command you ran, the complete raw stack trace, the exact thirty lines of surrounding source code, and what you already ruled out. Never paste the noisy fifty-message history from the stuck session, or you will immediately poison the fresh model with the same bad assumptions.

### Act 5: Lock Every Escaped Loop Into One Permanent Offline Regression Test

**Clara:** Once evidence proves the exact cause, allow ONE surgical fix, confirm zero stray packages were added, lock one unit test covering that exact edge case, and commit cleanly! Ask the fresh model to write one read-only diagnostic script or one minimal isolated unit test that reproduces the exact error in two seconds. Once a tiny test reproduces the bug reliably on command, ninety percent of stubborn debugging loops collapse in a single clean fix. You leave with both a fixed app and a permanent regression test.

**Sam:** Speaking of testing: how do non-coders ruthlessly break their own app BEFORE demoing to the boss? Clinic Twelve hands you six lethal five-minute smoke tests!

### Act 6: Clinic 11 Prescribed: Strike 2 -> Revert, Ban Code, Prove Root Cause!

**Clara:** Clinic Eleven prescription locked! Stop flooring the gas in the dark: after two failed fixes, revert guesses, read the real map with full tracebacks, and fix surgically! Next up in Clinic Twelve: six non-coder QA smoke tests catching ninety percent of AI bugs locally!

**Sam:** Grab our Diagnosis-Only Rescue Prompt inside the Clinic Eleven study guide! See you in Clinic Twelve!
