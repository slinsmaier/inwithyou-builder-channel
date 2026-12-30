# S06 Ep 01: Git Branches, Commits & Pull Requests in Plain English

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 1 · Runways, Config & Pre-Flight Gates)  
> **Mental Model:** The Cockpit Flight Recorder & Parallel Test Runways  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A builder lets an AI coding agent rewrite 18 files straight on the main branch without commits or feature branches; when auth breaks five minutes later, there is no undo button and two days of working code vanish.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run AI coding sessions directly on main with zero commits until the end of the day, so one bad refactor corrupts working features with no clean way to revert.
- **Production Rule:** Protect the main branch from direct pushes, start every single task on a short-lived feature branch, commit small working checkpoints before every big AI prompt, and merge strictly through Pull Requests with passing CI checks.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before touching any code for this feature, create a clean feature branch from main, summarize our planned file edits, commit working slices cleanly as we go, and prepare a crisp Pull Request summary explaining changes, migrations, and tests.
```

### Architecture / InfoSec Review Question

> Is your production main branch protected against direct force-pushes so every single code change leaves a reviewed Pull Request audit trail for SOC2?

### Drop-In `AGENTS.md` Rule

- **S06-01:** Never push AI-generated code directly to main; protect main in GitHub, work on short-lived feature branches, commit small checkpoints before major prompts, and merge exclusively via reviewed Pull Requests.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Two Days Of Clean Code Erased By One Uncommitted AI Prompt

**Sam:** Welcome to Series Six: Cloud Ops, Git, CI/CD, Deployments, and FinOps! You built a great app, hardened security, and connected Salesforce. Now comes the runway: shipping real changes to live users safely without breaking Friday afternoon!

**Sam:** Last month I spent two full days building a clean approval dashboard straight on the main branch without saving a single Git commit. Then I asked my AI agent to tidy up our login layout. It rewrote eighteen files, broke Okta auth completely, and when I typed 'undo that!', it hallucinated even worse fixes. Two days of clean work vanished!

**Clara:** Welcome to Commercial Airport Operations and Air Traffic Control! In Series Six, Git is your cockpit Flight Recorder and parallel test runways, CI/CD is your automated pre-flight safety check, Rollbacks are go-around procedures. And FinOps is fuel burn telemetry. Master these eighteen rules and launching corporate apps feels calm and boring!

### Act 2: Commits, Branches & Pull Requests In 60 Seconds Flat

**Clara:** Forget memorizing fifty cryptic Git commands! Understand just three physical nouns. First, a Commit is a stamped snapshot in your Flight Recorder: exact timestamp, exact author, exact file changes. Second, a Branch is a parallel test runway copied cleanly from the main live runway so you can test wild edits without touching passengers!

**Sam:** And third, a Pull Request, or PR, is your official request to Air Traffic Control asking to merge your test runway back onto main! Notice a huge corporate bonus: SOC2 auditors literally check GitHub Branch Protection rules to prove zero single human or AI bot pushed unreviewed code straight to production!

### Act 3: The Two-Minute AI Checkpoint Habit (Never Lose Work Again)

**Sam:** How often should a builder make Git commits when pair-building with Cursor, Claude Code, or Antigravity?

**Clara:** Save a commit BEFORE every risky AI prompt and immediately AFTER every tiny working win! Got login working? Commit! About to ask the agent to refactor your table layout? Commit first! If the agent wrecks eighteen files five minutes later, you run ONE clean reset back to your saved checkpoint in two seconds flat. Zero panic, zero arguing with the AI to undo its mess!

**Sam:** And tell your AI coding agent to write clear, human commit messages explaining WHY a change happened. Like 'Enforce manager $1,000 cap in Postgres', instead of five useless commits all named 'fix stuff' or 'wip2'!

**Clara:** One last safety rule on main: NEVER run git push force on shared branches! If a merged PR breaks Staging, click GitHub's clean Revert button, which adds a brand-new undo commit while keeping your Flight Recorder completely intact.

### Act 4: AI Default Trap vs. Protected Branch Workflow

**Sam:** And keep every branch small, covering ONE thin vertical slice! A fifty-line Pull Request gets reviewed and approved by Engineering in ten minutes; a two-thousand-line megabranch sits untouched in review for two weeks!

**Clara:** Open GitHub Repository Settings right after creating any repo, enable Branch Protection on main, block direct pushes, and require passing CI checks plus one human approval.

**Sam:** Use clean, predictable branch names like feat/expense-cap or fix/s3-presign, and delete merged branches automatically in GitHub settings! Six months later your repo stays tidy instead of drowning in forty mystery branches named test-final-v3.

### Act 5: Turn On Your Flight Recorder From Commit One

**Sam:** Lock main, branch per slice, commit before every bold AI prompt, and merge cleanly through Pull Requests.

**Clara:** Your Flight Recorder is live. Next in Episode Two: why every serious corporate app flies across three totally separate runways, Dev, Staging, and Production!
