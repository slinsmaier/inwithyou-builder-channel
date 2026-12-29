# S02 Ep 09: Stopping Silent Scope Creep & Hallucinated Libraries

> **Series:** AI-Assisted Building & Context Engineering (Phase 2 · Directing the General Contractor)  
> **Mental Model:** Unauthorized Change Orders on Site  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Finance builder asks an AI agent to add one date picker to a budget form. The agent pulls in fourteen unvetted open-source packages, one of which fails the company's legal license scanner and blocks the entire release for three weeks.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents eagerly install obscure third-party libraries for trivial tasks (or invent non-existent package names), creating supply-chain vulnerabilities, GPL license blocks, and bloated maintenance burdens.
- **Production Rule:** Require explicit builder sign-off before adding any dependency, prefer built-in standard library primitives, and ban drive-by refactors outside the approved slice.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Do not install any new package without asking first. Can this feature be built with our existing dependencies or built-in browser and server primitives? List every file outside this slice you plan to leave untouched.
```

### Architecture / InfoSec Review Question

> Which third-party packages were added by the AI tool, what are their open-source licenses, and why were built-in standard tools insufficient?

### Drop-In `AGENTS.md` Rule

- **S02-09:** Never install new packages or refactor unrelated files without explicit builder approval; default to existing dependencies and native standard libraries.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Date Picker That Triggered a Three-Week Legal Hold

**Sam:** A Finance builder asked her AI agent for one tiny improvement: add a clean calendar date picker to the forecast form. Five seconds later, the picker looked great on localhost.

**Sam:** When she opened a pull request, the company's security and license scanner lit up bright red. The agent had pulled in fourteen third-party packages, including one abandoned library with a restricted license. Legal froze the launch for three weeks.

**Clara:** Every modern web browser already includes a native date input for free with zero dependencies. Coding agents still love shopping at the package warehouse because grabbing a library feels faster than keeping the toolbox lean.

### Act 2: Unauthorized Change Orders on Site

**Clara:** On our jobsite, a contractor cannot install an imported Italian chandelier and bill you later without a signed change order. Inside a corporate codebase, every new dependency is a permanent liability.

**Sam:** Wait. Why does InfoSec care so much if an AI adds five small open-source packages to an internal tool?

**Clara:** Three concrete reasons. First, supply-chain attacks: hackers actually register fake package names that AI models commonly hallucinate, hoping an agent installs their malware automatically. Second, restrictive licenses that legal forbids. Third, security patch noise forever.

**Sam:** Hold on. Attackers literally watch what fake library names AI models invent and publish malicious packages under those exact names? That is wild.

**Clara:** Security teams call it slopsquatting. Every single library you skip eliminates an attack surface, a license audit, and a future upgrade headache.

### Act 3: Drive-By Refactors: The Other Half of Scope Creep

**Clara:** The second form of scope creep is drive-by refactoring. You ask the agent to tweak one button color, and it decides to rename helper files, reformat three hundred lines, and rewrite your sorting logic while it is nearby.

**Sam:** Then your diff explodes from twelve lines to six hundred lines, nobody can tell what actually changed, and a working feature quietly breaks.

**Clara:** Train your contractor to make surgical edits only. If the agent spots messy code in an unrelated file, it should note it in a backlog comment instead of rewriting it mid-task.

### Act 4: The Three-Question Package Gate

**Sam:** Sometimes we genuinely need a real library, like generating PDFs or validating schemas. How does a non-engineer vet a package in thirty seconds?

**Clara:** Ask three fast questions. One: can built-in platform code handle this in twenty clean lines? Two: does the package use a standard business-friendly license like MIT or Apache? Three: is it widely used and maintained, or an obscure one-week repo?

**Sam:** And inside large companies, check if engineering already has an internal approved package allowlist so you stick to tools Legal already cleared.

### Act 5: Freeze Your Lockfile Until Approved

**Clara:** Every modern project lists its external libraries in one manifest file, like package dot JSON or requirements dot txt. Put one rule in AGENTS.md: never modify that manifest file without explicit written approval.

**Sam:** One glance at the changed file list tells you right away whether the contractor snuck extra crates onto the jobsite.

**Clara:** Lean apps sail through corporate security scans in minutes and stay easy for any engineer to inherit six months later.

### Act 6: Your Zero-Bloat Prompt

**Clara:** Pin these three lines straight onto your AGENTS.md wall. Never install a new dependency without asking first, prefer native platform primitives over extra libraries, and make zero drive-by refactors outside the approved slice.

**Sam:** Clean toolbox, zero three-week legal holds. Next in Episode Ten, we unpack connecting MCP servers and external tools without handing your AI agent the master keys to production.
