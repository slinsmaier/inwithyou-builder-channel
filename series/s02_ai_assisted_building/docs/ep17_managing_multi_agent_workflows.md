# S02 Ep 17: Parallel Agents Without Merge Chaos

> **Series:** AI-Assisted Building & Context Engineering (Phase 4 · From Prototype to Corporate Production)  
> **Mental Model:** Separate Crews, Separate Floors  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

An Ops builder launches three AI coding agents simultaneously in the same folder to finish a dashboard faster. Two agents edit the exact same router and database schema at once, creating a tangled merge mess that takes an afternoon to untangle.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run two or three AI agents concurrently against the same working folder or overlapping core files, causing silent file overwrites, conflicting schema edits, and nasty merge conflicts.
- **Production Rule:** Assign each parallel agent strictly disjoint file zones (e.g., Agent A on CSV export, Agent B on documentation/tests) inside isolated Git branches or worktrees, and merge sequentially with full test runs between merges.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before running parallel work, split these tasks into strictly non-overlapping file ownership zones. Confirm which files are locked shared interfaces so no two agents edit the same file simultaneously.
```

### Architecture / InfoSec Review Question

> When multiple AI coding sessions work concurrently, how do you isolate branches and enforce sequential test verification before merging to main?

### Drop-In `AGENTS.md` Rule

- **S02-17:** Never run concurrent edits against overlapping files in one workspace; assign strictly disjoint file ownership zones on separate branches and run the full test suite on every merge.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Three-Agent Traffic Jam

**Sam:** Modern coding tools let you spin up three or four background AI agents at once. So an Operations builder thought, awesome, Agent One builds the CSV export, Agent Two builds manager alerts, and Agent Three polishes the settings page.

**Sam:** Ten minutes later, all three agents had edited the exact same database schema and navigation file. Agent Three silently overwrote Agent One's routes, tests exploded in bright red, and she spent four hours untangling the wreckage.

**Clara:** Parallel AI agents multiply your speed only when their boundaries never collide. Without clear lanes, three fast agents just create three times the drywall dust in the exact same hallway.

### Act 2: Separate Crews, Separate Floors

**Clara:** Picture running two subcontractor crews on a real building site. You never put the tile setters and the painters inside the same small bathroom at noon. You put tile setters on floor one and painters on floor two.

**Sam:** So in a software repository, what actually makes two tasks safe to run in parallel?

**Clara:** Zero file overlap. Before launching two agents, ask for each task's file list. If both tasks touch the database schema, the auth middleware, or the shared app router, run them one after the other instead.

### Act 3: Best Tasks to Run in Parallel vs. Strictly Sequential

**Sam:** Give me three safe parallel pairs that corporate builders can run every day with almost zero risk of merge pain.

**Clara:** Pair one: one agent builds a vertical slice while a second read-only agent runs a security red-team audit or researches vendor API limits. Pair two: one agent builds the backend endpoint while another writes the user guide and FAQ docs. Pair three: two completely separate report exports living in their own isolated files.

**Sam:** And remember the real speed limit is never how fast five agents type. It is how many sixty-second diff reviews your human brain can actually verify cleanly.

### Act 4: Lock Shared Contracts First, Merge One by One

**Clara:** Follow a strict three-beat rhythm. First, lock the shared spine sequentially: schema, auth, and shared types go into main first. Second, spin up isolated branches or worktrees for disjoint tasks. Third, merge Branch A, run the full test suite, then rebase and merge Branch B.

**Sam:** For most non-technical builders, capping yourself at two parallel agents maximum, one builder plus one verifier or writer, beats five chaotic agents every single day of the week.

**Sam:** You mentioned worktrees a second ago. What is a Git worktree in plain English for a non-engineer?

**Clara:** A worktree just opens a second branch inside its own separate folder on your machine. Agent A works in folder one and Agent B works in folder two without ever overwriting each other's files.

### Act 5: The Read-Only Verifier Superpower

**Clara:** The single cleanest multi-agent pattern in corporate building is the Builder plus Verifier duo. Agent One writes code inside one branch. Agent Two stays strictly read-only, reviewing diffs against SPEC.md and hunting security holes.

**Sam:** Zero merge conflicts by definition, because only one crew holds a hammer while the second crew holds a clipboard.

**Clara:** Steady two-lane progress with passing tests always ships faster than five noisy agents fighting over one schema file.

### Act 6: Your Parallel Lane-Check Prompt

**Clara:** Before spinning up parallel threads, ask this first. Split these tasks into strictly disjoint file ownership zones, flag any shared schema or router files we should finish sequentially first, and give me a one-by-one merge order.

**Sam:** Separate floors, zero drywall collisions. Next in Episode Eighteen, we unpack controlling token burn and choosing the right model tier so your AI coding bill stays lean and predictable.
