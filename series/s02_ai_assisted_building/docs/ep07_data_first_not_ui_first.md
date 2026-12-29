# S02 Ep 07: Data Model First, Pretty Screens Second

> **Series:** AI-Assisted Building & Context Engineering (Phase 2 · Directing the General Contractor)  
> **Mental Model:** Pouring Plumbing Before Drywall  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Sales Ops team spends four days perfecting a gorgeous deal-desk React dashboard with an AI tool before defining the database tables. When they finally add multi-tier approvals and historical audit snapshots, every single screen breaks and takes two weeks to rewrite.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI builders jump straight into prompting visual layouts and colors, letting the agent invent flat, denormalized browser objects that collide violently with real enterprise reporting and audit needs.
- **Production Rule:** Lock your 3 to 6 core business nouns, relationships, status transitions, and audit columns in plain English before generating any UI component.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before building any UI screen, design our PostgreSQL tables in plain English: list the core nouns, foreign keys, allowed status states, and audit columns. Wait for my approval before scaffolding screens.
```

### Architecture / InfoSec Review Question

> Are your core entities normalized with enforced foreign keys and immutable audit timestamps, or were database tables bolted on after the UI?

### Drop-In `AGENTS.md` Rule

- **S02-07:** Define and obtain builder sign-off on the normalized database schema, foreign keys, and status enum transitions before generating frontend UI components.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Gorgeous Dashboard Built on Sand

**Sam:** A Sales Ops team spent four days prompting an AI tool until their new deal-desk dashboard looked gorgeous. Warm typography, slick status pills, drag-and-drop cards. Executives loved the screenshots.

**Sam:** Then they connected real Postgres tables for multi-step legal approvals and historical price snapshots. Almost every screen broke because the frontend assumed one flat deal object with a single status text field.

**Clara:** That is painting drywall before laying the plumbing pipes. Paint is fun to admire on day one, and heartbreaking to smash open with a crowbar on day five.

### Act 2: Pouring Plumbing Before Drywall

**Clara:** Non-engineers hear the phrase data modeling and assume it requires advanced math. It is actually just listing the real business nouns on your drafting table and drawing lines showing how they connect.

**Sam:** Okay, for that Sales deal-desk app, what are the core business nouns before we design a single screen?

**Clara:** Just four crisp nouns: Customers, Quotes, Quote Line Items, and Approval Decisions. Notice Approval Decisions gets its own separate table so one quote can have three sequential sign-offs from Sales, Finance, and Legal without overwriting history.

**Sam:** And suddenly Finance's audit question, who approved that twenty percent discount on Tuesday, becomes a single clean query instead of an emergency rewrite.

### Act 3: Three Questions That Lock Any Data Model

**Sam:** What three plain-English questions should I answer before letting an AI scaffold screens?

**Clara:** Question one: what are our three to six core nouns, and can one parent own many children? Question two: what exact status states can a record move through, like Draft to Pending to Approved or Rejected?

**Clara:** Question three: what records must never be hard-deleted? For anything involving money, compliance, or approvals, require soft archive timestamps and immutable decision logs from hour one.

**Sam:** Locking allowed status states also stops three different screens from saving approved, Approved, and OK as three separate text strings that break every executive report and dashboard filter.

**Clara:** Put that status enum straight into the database column constraint so no broken screen or hasty AI edit can ever insert garbage text.

### Act 4: Flat Spreadsheet Object vs. Normalized Tables

**Sam:** Here is what surprised me the first time I locked tables before UI: the AI actually builds the frontend screens faster and cleaner afterward.

**Clara:** Because every column name, data type, and status enum is already fixed in stone. The agent stops guessing field names across six files and generates matching forms, API routes, and tables automatically.

### Act 5: Review the Schema in Plain English

**Sam:** Wait. If the agent prints a hundred lines of PostgreSQL schema code, how do I verify it without reading raw SQL?

**Clara:** Tell the agent to explain every table in a plain-English Markdown table plus three realistic sample rows. Look at the sample rows like a spreadsheet. If a real business scenario does not fit cleanly into those columns, fix the table right now.

**Sam:** Every Ops and Finance lead already knows how to spot a missing column on a spreadsheet in ten seconds. Asking for sample rows turns raw SQL into your native language.

### Act 6: The Data-First Prompt

**Clara:** Run this prompt before generating your first button. Design our core Postgres tables in plain English with foreign keys, allowed status transitions, audit columns, and three sample rows per table. Wait for my approval before scaffolding any UI screen.

**Sam:** Pour the plumbing first and every screen snaps into place. Next in Episode Eight, we show you how to read an AI code diff in sixty seconds even if you have never written a line of code.
