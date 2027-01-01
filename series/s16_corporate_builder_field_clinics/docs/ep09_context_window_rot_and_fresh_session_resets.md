# S16 Ep 09: Field Clinic 09: Recognizing Context-Window Rot & Running Clean Session Resets

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 2 · AI Coding IDE & Prompt Rescue Clinics)  
> **Mental Model:** Chef Wiping A Cluttered Cutting Board Clean Between Courses Instead Of Cooking On Old Scraps  
> **Target Runtime:** ~4.3 min

---

## 1. The Workplace Incident

Hour one with your coding agent feels brilliant; by message sixty it forgets your database schema, repeats old bugs, and ignores AGENTS.md! Clara and Sam teach the 3 warning signs of Context-Window Rot and the 60-second Handoff Note reset.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Staying inside one 90-message marathon chat thread packed with old stack traces, dead ideas, and reverted code until the model hallucinates constantly.
- **Production Rule:** Treat chat sessions as disposable while Git docs stay permanent: start a fresh thread for every distinct feature or bug, and whenever a chat hits 20+ turns or repeats an error, ask the agent to write a 10-line `HANDOFF.md` summary and switch to a clean chat.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before I start a fresh chat session, summarize our current work into a crisp 10-line handoff note: (1) Exact goal, (2) Files changed & committed, (3) Verified working state, (4) Exact next single task, and (5) Any hard constraints to preserve.
```

### Architecture / InfoSec Review Question

> Are our architectural decisions saved permanently inside `docs/` and `AGENTS.md` in Git rather than buried inside one builder's private chat history?

### Drop-In `AGENTS.md` Rule

- **S16-09:** Prevent context-window rot by capping sessions to one task per thread, saving durable decisions in Git files (`AGENTS.md`, `docs/`), and resetting via a crisp 10-line handoff note the moment repetition starts.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Your Brilliant AI Agent Suddenly Starts Acting Confused At Message 50

**Clara:** Welcome to Clinic Nine! Ever notice how your AI coding agent feels like a principal engineer during the first fifteen messages. Yet by message fifty-five it forgets your table names, resurrects deleted bugs, and ignores your instructions? You did NOT break the model! You hit Context-Window Rot!

**Sam:** Hold this mental model: A Chef Cooking Five Straight Meals On One Unwashed Cutting Board Piled High With Onion Peels And Old Sauces! Every old error log, rejected idea, and pasted screenshot still sits inside the model's attention window poisoning its next answer!

### Act 2: The 3 Unmistakable Symptoms That It Is Time To Reset Right Now

**Sam:** Watch for three unmistakable clinic symptoms! Symptom One: the model apologizes and suggests the EXACT same broken fix it tried ten minutes ago! Symptom Two: it stops obeying a clear rule sitting in `AGENTS. md`! Symptom Three: it edits a file name you renamed half an hour ago! The second ANY symptom flashes, STOP arguing with that thread!

**Clara:** Remember: every new message inside a bloated chat resends the ENTIRE noisy transcript back to the server, costing more tokens while producing worse code!

### Act 3: The 60-Second Clean Reset: Write A 10-Line Handoff Note & Open Fresh!

**Clara:** Execute our sixty-second Clean Reset ritual! First, make sure your working code is committed to Git! Second, ask the tired chat: 'Write a crisp ten-line handoff summary listing our goal, exact files changed, verified tests. The ONE next task. ' Third, open a brand-new clean chat, paste those ten lines plus `@AGENTS. md`, and watch IQ snap straight back to one hundred percent!

**Sam:** Opening a spotless fresh thread with ten sharp lines of truth often solves in ONE reply what a cluttered sixty-message thread failed to fix in forty minutes!

### Act 4: Rule Of Thumb: Chat History Is Ephemeral; Git Docs Are Permanent Memory!

**Sam:** Never store important design choices strictly inside chat history! Whenever you make a real choice, like currency format, rate-limit thresholds, or API fields, save two clean lines inside `docs/DECISIONS. md` or `AGENTS. md`! Chat threads stay disposable; Git files stay durable for EVERY teammate and EVERY future session!

**Clara:** Adopt this golden builder discipline: ONE feature or bug equals ONE focused chat thread! Ship it, commit it, close the chat, and start fresh! Know the exact three early warning signs that context-window rot has already started. Sign One: your agent apologizes twice in a row for breaking a line it fixed five minutes ago. Sign Two: it hallucinates an old variable name you deleted half an hour earlier. Sign Three: it starts rewriting unrelated helper files you never asked it to touch. The second you spot any one of those three signs, stop typing prompts immediately.

### Act 5: Pin Strictly The 3–4 Relevant Files Instead Of Dumping The Whole Repo

**Clara:** Pair clean resets with surgical file selection! Point your fresh chat straight at `AGENTS. md` plus the two or three files actually involved in today's task! Less clutter inside context means sharper reasoning every single turn! Run your sixty-second reset ritual right then. Ask the outgoing chat for a ten-line Markdown handoff listing the exact goal, last passing commit hash, failing command output, and the three files to read next. Open a spotless brand-new chat, paste those ten lines plus your `AGENTS. md`, and watch accuracy snap back to one hundred percent on the very first turn.

**Sam:** Now that your fresh sessions ship clean code fast, how do you actually review an AI Pull Request without reading five hundred lines of syntax? Clinic Ten shows you in five minutes!

### Act 6: Clinic 09 Prescribed: Spot Rot Early, Dump 10-Line Handoff & Start Fresh!

**Clara:** Clinic Nine prescription locked! Wipe the cutting board clean between courses: save decisions in Git, spot repetition early, and reset via a ten-line handoff! Next up in Clinic Ten: reviewing an AI Pull Request in five minutes without being a software engineer!

**Sam:** Grab our copy-paste 10-Line Session Reset prompt inside the Clinic Nine study guide! See you in Clinic Ten!
