# S16 Ep 08: Field Clinic 08: 'My AI Coding Agent Keeps Breaking Code That Worked Yesterday!'

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 2 · AI Coding IDE & Prompt Rescue Clinics)  
> **Mental Model:** Rock Climber Clipping A Fresh Safety Bolt Every Ten Feet Instead Of Climbing Unroped  
> **Target Runtime:** ~4.2 min

---

## 1. The Workplace Incident

You asked your AI IDE to change ONE button color and suddenly login, PDF upload, and billing totals all broke! Clara and Sam prescribe the exact 3-step Safety-Rope Workflow that eliminates silent AI regressions forever.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Working for 4 hours straight in one giant uncommitted AI session with zero automated tests so one messy prompt destroys 6 working features at once.
- **Production Rule:** Adopt the 3-Step Safety-Rope Habit: (1) Commit cleanly to Git right after EVERY working feature, (2) Lock 1 automated smoke test per feature before starting the next, and (3) Instruct the agent explicitly which files it may touch and demand `git diff --stat` before accepting.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before modifying any files for this request, list the exact 1–3 files you plan to edit, confirm existing tests pass first, make strictly minimal scoped changes, and re-run our full test suite showing zero regressions.
```

### Architecture / InfoSec Review Question

> Does our build workflow commit small verified increments with automated regression checks rather than giant unreviewed AI rewrites?

### Drop-In `AGENTS.md` Rule

- **S16-08:** Commit after every verified working step, write one regression test per shipped journey, explicitly bound which files an AI coding agent may edit, and re-run tests before accepting any diff.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Classic AI IDE Nightmare: Ask For 1 Color Change, Lose 3 Features!

**Clara:** Welcome to Block Two, AI Coding IDE Rescue! Every builder using Cursor, Antigravity, or Claude Code hits this exact meltdown in Week One! You spend two hours getting login and PDF upload working cleanly. Then you ask the agent to tweak ONE header color, and suddenly login throws error five hundred and PDF upload vanishes!

**Sam:** Hold this mental model: A Rock Climber Clipping A Fresh Steel Safety Bolt Every Ten Feet Instead Of Free-Soloing Three Hundred Feet Unroped! When your coding agent slips, a safety rope catches you in two seconds flat!

### Act 2: Habit 1: Clip A Tiny Git Commit After EVERY Working Feature (Instant Undo!)

**Sam:** Habit One saves more tears than anything else in software! Never build for three straight hours without saving a Git checkpoint! The exact second ONE small feature works cleanly, ask your agent to commit it with a clear message like 'Add working renewal filter'! If the next prompt goes wild, ONE undo command snaps you straight back to solid rock in two seconds!

**Clara:** Never beg a confused AI three times to fix what it just broke! Revert cleanly to your last green Git checkpoint, narrow your prompt, and try fresh!

### Act 3: Habit 2: Lock One Automated Smoke Test Per Shipped Feature

**Clara:** Habit Two installs automatic tripwires! AI coding models cannot remember whether login still works unless an automated test checks it! Every time you finish a core workflow, tell your agent. 'Write ONE fast offline test verifying this journey works. Run the whole test suite after EVERY future edit! ' Now if a header tweak accidentally breaks login, pytest screams red in three seconds!

**Sam:** Best part for non-engineers: you never have to write pytest syntax yourself! You simply specify the plain-English behavior and refuse to accept ANY change until all tests pass green!

### Act 4: Habit 3: Fence The Blast Radius & Inspect `git diff --stat` First!

**Sam:** Habit Three stops wandering edits dead! Tell your agent explicitly: 'List which files you plan to touch BEFORE writing code, edit ONLY the header component. Do NOT touch auth or database files! ' Afterward, inspect `git diff --stat`! If changing a button color touched fourteen backend files, reject it immediately!

**Clara:** Coding models love being overly helpful and 'tidying up' unrelated files! A crisp one-line file fence keeps every edit surgical, tiny, and predictable! Here is the single habit that turns fragile AI coding into calm factory assembly: write a three-test Smoke Wire on Day One before you build Screen Two. Test One verifies health and login redirect. Test Two runs your core database write and asserts the exact row lands safely. Test Three confirms User B gets blocked with HTTP 403 when requesting User A's record. Run that five-second command after every single AI edit.

### Act 5: The Calm 5-Minute Loop That Ships 10x Faster With Zero Drama

**Clara:** Practice this four-step rhythm until it feels automatic: fence one tiny task, check `git diff --stat`, run all automated tests, and clip a clean Git commit! You stop playing frustrating bug whack-a-mole and start shipping smoothly every single afternoon! If an AI agent breaks one of those three tests while polishing CSS, never ask it to keep patching blindly over the rubble. Run `git checkout` or `git diff` immediately to revert the stray file, tighten your file fence prompt to a single target file, and retry cleanly. Ten seconds of rollback saves three hours of untangling silent regressions.

**Sam:** And when a long chat thread starts forgetting rules even WITH safety bolts, you have hit Context-Window Rot! Let us cure that in Clinic Nine!

### Act 6: Clinic 08 Prescribed: Small Commits, Auto Tripwires & File Fences!

**Clara:** Clinic Eight prescription locked! Clip frequent Git bolts, guard every feature with automated tests, and fence which files your agent may touch! Next up in Clinic Nine: recognizing Context-Window Rot and executing spotless fresh-session resets!

**Sam:** Grab our copy-paste File-Fence Prompt inside the Clinic Eight study guide! See you in Clinic Nine!
