# S16 Ep 14: Field Clinic 14: Turning Every Production Bug Into A Surgical 1-Line AGENTS.md Rule

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 2 · AI Coding IDE & Prompt Rescue Clinics)  
> **Mental Model:** Commercial Airline Pilot Checklist Keeping Strictly The 12 Switches That Prevent Crashes  
> **Target Runtime:** ~4.3 min

---

## 1. The Workplace Incident

Many teams paste 8 pages of vague philosophy into AGENTS.md and wonder why coding agents ignore half of it! Clara and Sam show how to prune bloated instruction files into crisp, testable 1-line rules born directly from real bugs.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Writing a 600-line philosophical `AGENTS.md` full of vague wishes ('Write clean scalable code!') that bloats context and gets ignored by coding models.
- **Production Rule:** Keep repo `AGENTS.md` files under ~120 lines of sharp, verifiable imperatives, whenever an AI agent makes a real mistake (e.g., using `FLOAT` for dollars or skipping `SET LOCAL`), add ONE concrete `NEVER X; ALWAYS Y` line paired with a CI linter check so the mistake dies forever.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit my repository's `AGENTS.md` file: cut vague fluff ('write clean maintainable code'), compress duplicate rules under 120 lines, and convert the last 3 bugs our AI introduced into crisp `NEVER X; ALWAYS Y` standing orders plus matching CI lint checks.
```

### Architecture / InfoSec Review Question

> Are our repository `AGENTS.md` rules backed by automated CI enforcement (linters, tests) rather than relying solely on the LLM remembering long prose?

### Drop-In `AGENTS.md` Rule

- **S16-14:** Keep `AGENTS.md` concise (<120 lines), concrete (`NEVER X; ALWAYS Y`), born from real observed AI mistakes, and paired with automated CI linters whenever possible.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why 600-Line Philosophical AGENTS.md Files Get Silently Ignored By Models

**Clara:** Welcome to Clinic Fourteen, closing out Block Two! Teams fall in love with `AGENTS. md`, `CLAUDE. md`, and `. cursorrules`, and then accidentally ruin them! They paste six hundred lines of vague corporate essays saying 'Write clean, maintainable, scalable code! ' Models skim right past bloated philosophy and repeat the exact same bugs!

**Sam:** Hold this mental model: A Cockpit Emergency Card Listing ONLY The Twelve Concrete Switches That Actually Prevent Crashes, ZERO Essays About The Joy Of Flying! Crisp surgical rules stick; bloated novels rot!

### Act 2: The Exact Formula That Models Obey: 'NEVER [Exact Trap]; ALWAYS [Exact Pattern]'

**Sam:** Use ONE razor-sharp binary formula for every rule you ever add: `NEVER [Exact Trap]; ALWAYS [Exact Pattern]`! Compare 'Handle money carefully' against `NEVER use FLOAT for money; ALWAYS store BIGINT cents + ISO currency`! An AI coding tool can check the binary rule instantaneously with near-perfect compliance!

**Clara:** Every time a coding agent makes a painful mistake once. Say forgetting `CONCURRENTLY` on a Postgres index or returning `200 OK` on an API error, add ONE binary line right inside `AGENTS. md`! Your repo literally gets smarter after every single bug!

### Act 3: Pair High-Stakes Rules With Deterministic CI Linters (Zero Relying On Memory!)

**Clara:** Now add the pro-level double lock! `AGENTS. md` guides the AI agent up front so it writes right the first time ninety-five percent of the time. For the five percent when a model still slips, a five-line CI linter or pytest check catches it automatically before merge! Guide with `AGENTS. md`; enforce with CI!

**Sam:** And once a month, spend five minutes pruning `AGENTS. md`! Delete rules for retired libraries, merge duplicates, and keep your repo root instructions lean, punchy, and strictly under one hundred twenty lines! Keep a real example ready for your next code review. Suppose an AI agent accidentally left a debug print statement logging raw customer emails into production stdout. Do not write a three-paragraph lecture about privacy principles. Add one razor-sharp line under Security in `AGENTS. md`: 'Never log email, SSN, IBAN, or auth headers; pass all logs through `scrub_pii()`. ' Every future agent obeys that rule on Turn One.

### Act 4: Scope Subfolder Rules Cleanly (`web/AGENTS.md` vs `api/AGENTS.md`)

**Sam:** Growing repo? Split folder-specific rules cleanly! Keep universal laws at root (`AGENTS. md`), put React accessibility rules inside `web/AGENTS. md`, and put Postgres RLS patterns inside `api/AGENTS. md`! Agents load ONLY the rules relevant to the folder they are editing!

**Clara:** Keep ONE single source of truth in `AGENTS. md` and point `CLAUDE. md` or `. cursorrules` right to it so you never maintain three drifting copies! Here is the easiest test to tell a great `AGENTS. md` rule from useless prose bloat. Read the line out loud and ask. 'Can an automated linter or a junior reviewer verify yes or no in five seconds? ' 'Write clean maintainable code' fails immediately because nobody can check it. 'Never return raw SQL exception text in HTTP 500 JSON responses' passes instantly because any code search verifies it cold.

### Act 5: Block 2 Complete: Your AI Coding Workflow Is Now Calm, Fast & Repeatable!

**Clara:** Block Two is complete! You just transformed chaotic vibe coding into a calm, repeatable corporate engineering workflow! Schedule one ten-minute pruning ritual on the first Friday of every month. Open `AGENTS. md`, delete any rule already enforced automatically by your CI linter, and merge duplicate lines into crisp one-sentence invariants. Keep the root file strictly under sixty lines so every coding agent loads the whole rulebook at full attention on every single prompt.

**Sam:** Next up in Block Three: Data, Integration, and Legacy ERP Rescue Clinics, starting with Clinic Fifteen when Finance's revenue dashboard flatly disagrees with Sales!

### Act 6: Clinic 14 Prescribed: Short Binary Rules, Monthly Pruning & CI Double Locks!

**Clara:** Clinic Fourteen prescription locked! Keep `AGENTS. md` like a crisp cockpit emergency card: under one hundred twenty binary lines backed by CI linters! See you in Block Three, Clinic Fifteen!

**Sam:** Grab our `AGENTS. md` Pruning Audit prompt inside the Clinic Fourteen study guide! See you in Clinic Fifteen!
