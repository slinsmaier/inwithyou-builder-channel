# S02 Ep 15: Git Commits as Safe Jobsite Checkpoints

> **Series:** AI-Assisted Building & Context Engineering (Phase 3 · Verification Without a CS Degree)  
> **Mental Model:** Photographing Each Inspection Stage  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

An Operations builder works for two straight days without making a single Git commit. On Thursday afternoon, a bold AI refactor breaks five working screens at once, and with no save point to rewind to, she loses twelve hours of clean work.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Non-technical builders treat Git as scary engineering ceremony, leaving hundreds of uncommitted edits sitting on disk until one bad AI prompt corrupts an entire afternoon of working code.
- **Production Rule:** Treat Git commits like video-game save points after every passing slice, experiment on short feature branches, and revert cleanly in two seconds whenever an AI edit wanders off track.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Check git status. If tests are green and our current slice is verified, stage only the files for this slice and create a clear plain-English commit message describing what changed and how we verified it.
```

### Architecture / InfoSec Review Question

> Is every feature built on a tracked Git branch with clean commit history and verified rollback capability rather than untracked local edits?

### Drop-In `AGENTS.md` Rule

- **S02-15:** Verify git status is clean before starting any risky refactor, commit after every passing vertical slice with a clear message, and never run destructive history rewrites on shared branches.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Twelve Hours Lost to One Unsaved Refactor

**Sam:** An Operations builder spent two great days wiring up an equipment checkout portal. Everything worked cleanly by Thursday afternoon, and she had not made a single Git commit the entire time.

**Sam:** Then she asked her coding agent to polish the layout across all screens. It refactored twelve files, broke login and search, and pressing Control-Z could not untangle twelve files at once. Twelve hours of clean work vanished.

**Clara:** Non-engineers often hear Git and picture cryptic terminal wizardry. Forget the jargon. Git is simply a rock-solid video-game save point system for your entire project folder.

### Act 2: Photographing Each Inspection Stage

**Clara:** At our jobsite, after every room passes inspection, you lock in a crisp time-stamped snapshot before the next crew enters. In software, that snapshot is one Git commit.

**Sam:** Wait. Suppose I commit right before asking the AI for a bold UI redesign. If the redesign turns ugly or breaks tests, I do not beg the AI to fix its own mess?

**Clara:** Never beg an agent to manually undo a bad twelve-file refactor. Just tell Git to discard uncommitted changes and rewind to your clean checkpoint in two seconds flat. Zero leftover junk, zero wasted tokens.

### Act 3: The Only Four Git Words You Need

**Sam:** Strip away the fifty advanced commands engineers debate. What are the only four Git concepts a corporate builder needs?

**Clara:** Just four words. Status shows which files changed since your last save point. Commit locks a permanent labeled snapshot of working code. Branch opens a parallel sandbox copy so your main app stays untouched while you experiment. And Revert cleanly undoes a bad change.

**Sam:** And you do not even have to memorize command flags. You tell your coding agent in English: open a fresh branch called add-csv-export, commit this verified slice, or discard uncommitted changes.

### Act 4: One Verified Slice Equals One Small Commit

**Clara:** Pair Git commits directly with our thin vertical slice rhythm. Finish one slice, see your acceptance tests pass green, run your sixty-second diff scan, and lock one crisp commit with a human-readable message.

**Sam:** Bonus win: SOC2 auditors and engineering leads love clean Git history. Every single feature has a timestamp, an owner, a plain-English reason, and proof that tests passed.

**Sam:** And push your branch to GitHub at the end of every work session. If your laptop dies tomorrow morning, every single verified slice is still safe in the cloud.

**Clara:** Clean commits plus a daily remote push turn Git into both your instant undo button and your automatic off-site backup.

### Act 5: Two Hard Safety Rules on Shared Branches

**Clara:** Add two bright-red Git guardrails to AGENTS.md. First, never push broken code directly to main; work on a feature branch. Second, never allow an agent to run git push force or destructive history rewrites on shared branches.

**Sam:** Force-pushing can overwrite a teammate's work and erase audit trails. Keeping main protected means even a wild agent session can never hurt production history.

**Clara:** Protected main branches also give your team a clean pull request checkpoint where one colleague can glance at your summary before code ships.

### Act 6: Your Checkpoint Habit Prompt

**Clara:** Make this your closing line after every verified slice. Confirm all tests pass green, check git status, commit only the files belonging to this slice with a clear plain-English message, and push to our feature branch.

**Sam:** That wraps Phase Three: Verification Without a CS Degree. Next in Episode Sixteen, we kick off Phase Four with a high-stakes builder call. You will learn exactly when to throw a prototype away versus harden it for production.
