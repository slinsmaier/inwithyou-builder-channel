# S02 Ep 02: The One-Page Spec Before Prompt One

> **Series:** AI-Assisted Building & Context Engineering (Phase 1 · Blueprint Before Concrete)  
> **Mental Model:** The Four-Box Blueprint Sheet  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A Finance Ops lead writes a three-sentence prompt asking an AI agent to build a quarterly travel pre-approval app. The agent builds a working form in ninety seconds, yet misses multi-currency rules, manager escalation caps, and receipt retention, forcing three full rewrites before pilot launch.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Short chat prompts leave out user roles, non-goals, data retention, and edge cases, causing the AI to build a happy-path toy that collapses the moment real corporate workflows hit it.
- **Production Rule:** Write a tight one-page Markdown spec (`SPEC.md`) covering four boxes: Roles & Jobs, Data & Rules, Explicit Non-Goals, and Done Checks. Point your coding agent to `SPEC.md` on every turn.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Read SPEC.md in the repo root. Identify any missing edge cases, conflicting role permissions, or ambiguous failure states, and propose updates to SPEC.md before writing implementation code.
```

### Architecture / InfoSec Review Question

> Where is the single source of truth defining who can perform each action, what data is stored, and what is explicitly out of scope?

### Drop-In `AGENTS.md` Rule

- **S02-02:** Read SPEC.md before every build task and refuse to invent undocumented roles, tables, or out-of-scope features without updating SPEC.md first.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Three-Sentence Prompt That Cost Three Rewrites

**Sam:** Last month a Finance Ops lead typed three sentences into an AI coding tool: build a travel pre-approval app with manager sign-off and email alerts. Ninety seconds later, she had a working app.

**Sam:** Then real travelers touched it. Trips in Euros broke the dollar cap, managers on vacation stalled approvals for ten days, and Finance needed seven-year audit records. She threw away the app and rebuilt it three separate times.

**Clara:** Chat boxes trick smart business leaders into acting like they are texting a teammate. A teammate already knows your company's travel policy and audit rules. An AI agent starts every fresh session with total corporate amnesia.

**Sam:** Most people skip specs because traditional PRDs feel heavy and slow. Nobody wants to write twenty pages before seeing a screen.

### Act 2: The Four-Box Blueprint Sheet

**Clara:** You do not need a forty-page corporate PRD that nobody reads. You need one crisp Markdown file called SPEC.md with exactly four boxes on a single page.

**Sam:** Okay, walk me down the drafting table. Box one is Roles and Allowed Actions. Who logs in, and what can a traveler do that a manager or Finance admin cannot do?

**Clara:** Right. Box two is Data, Caps, and Edge Cases. What currency rules apply, what happens when a trip exceeds two thousand dollars, and how long must approved records survive? Write those business rules in plain English.

**Sam:** And box three is my favorite secret weapon: Explicit Non-Goals. Why does telling the AI what NOT to build matter so much?

**Clara:** Because eager coding agents love to invent bonus features you never asked for. Write clearly: no airline booking integration, no custom password login, no mobile app. Non-goals keep your codebase small enough to audit.

### Act 3: Box Four: Plain-English Done Checks

**Clara:** Box four turns your business instincts into tests: five plain-English Done Checks. Each line describes one scenario that must pass and one abuse case that must fail.

**Sam:** For example: a traveler cannot approve their own trip even by calling the API directly. A trip over two thousand dollars routes to a VP. Every approval stamps the actor ID and UTC timestamp.

**Clara:** When you hand those crisp lines to your coding agent, it can write automated tests matching your exact business rules. You never guess whether a feature works just because a button turned green.

**Sam:** And when an internal auditor asks how you proved self-approvals are impossible, you show them a passing automated test tied straight to Box Four.

### Act 4: Make the AI Stress-Test Your Spec First

**Sam:** What if I am an Ops manager and I miss an edge case in my draft, like managers going on parental leave or trips switching currencies mid-approval?

**Clara:** Use the AI as a blueprint critic before it becomes a builder. Ask it to read SPEC.md and find the five nastiest operational edge cases, permission conflicts, or audit gaps you forgot to mention.

**Sam:** That critique loop takes three minutes in plain English. Fixing a broken database table after writing two thousand lines of code takes three days.

**Clara:** In our travel example, that three-minute critique immediately surfaces backup approvers for managers on leave, currency conversion locks at submission time, and a read-only export for Finance.

### Act 5: Chat Memory vs. Living File in the Repo

**Clara:** One strict habit separates durable builders from frustrated chatters: save SPEC.md as a real file inside your project folder, never buried forty messages up in chat history.

**Sam:** And when InfoSec or an engineering partner asks what this tool actually does, you never send them a messy chat transcript. You send one clean page in the repository.

**Clara:** Whenever a policy changes, update SPEC.md first, then tell the agent to align the code to the updated spec. Your blueprint and your building stay locked in step.

### Act 6: The Spec Lock-In Rule

**Sam:** So before I write prompt one on any internal app, I drop a four-box SPEC.md file into the repo: Roles, Data Rules, Non-Goals, and Done Checks.

**Clara:** And add one sentence to your agent instructions: read SPEC.md before every task and refuse to invent undocumented roles or tables without updating the spec first. Next time, in Episode Three, we unpack why coding agents suddenly develop amnesia halfway through a long build.
