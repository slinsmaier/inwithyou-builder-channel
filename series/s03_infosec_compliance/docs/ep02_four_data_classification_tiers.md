# S03 Ep 02: Public, Internal, Confidential, Restricted: Data Passports

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 1 · Data Passports & Classification)  
> **Mental Model:** Four Color-Coded Data Passports  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

An HR analyst uploads a clean training roster into an internal workshop app, not noticing one trailing column contains employee home addresses and performance ratings. That single column bumps the entire app from Tier 2 Internal up to Tier 4 Restricted and triggers an immediate compliance lockdown.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders import entire spreadsheet exports containing extra HR, financial, or customer fields 'just in case', accidentally dragging a simple internal tool into the highest regulatory compliance tier.
- **Production Rule:** Classify every table column against the four corporate tiers (Public, Internal, Confidential, Restricted) and strip any Restricted or Confidential column you do not strictly need before storing a single row.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Inspect every field in our database schema and CSV import spec. Classify each column as Public, Internal, Confidential, or Restricted, flag which single column sets our app's High-Watermark tier, and recommend fields we can drop to stay in a lower risk tier.
```

### Architecture / InfoSec Review Question

> What is the highest data classification tier present in any column or uploaded file of this system, and can you drop any sensitive columns before ingestion?

### Drop-In `AGENTS.md` Rule

- **S03-02:** Classify every schema column and file upload by corporate data tier (Public/Internal/Confidential/Restricted) in SPEC.md and reject unrequested high-tier columns at ingestion.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: One Trailing Column Triggered a Full Lockdown

**Sam:** An HR program manager built a simple internal workshop attendance tracker. She imported a standard Workday roster CSV, and ten minutes later Compliance locked the database down.

**Sam:** She only displayed names and departments on screen. Hidden in column eighteen of the raw CSV were home addresses and annual performance ratings. Why did one unused column trigger a full security alert?

**Clara:** Because every corporate security team follows the High-Watermark Rule. One single Restricted column sitting inside your database elevates the security requirements for the entire application, every backup, and every log file.

### Act 2: The Four Color-Coded Data Passports

**Clara:** Almost every large company classifies data into four simple passport tiers. Tier One is Public: press releases, public help docs, and marketing pages anyone on earth can read without harm.

**Sam:** Tier Two is Internal: employee directories, office lunch menus, team project trackers. Not meant for public Twitter, yet low damage if someone inside the company sees it.

**Clara:** Tier Three is Confidential: customer contact PII, unreleased pricing, M and A decks, and source code. Leaks hurt revenue and break contracts. Tier Four is Restricted: payroll, health records, credit cards, tax IDs, and encryption keys. Leaks trigger lawsuits and regulatory fines.

### Act 3: How Your Tier Dictates Your Review Speed

**Sam:** Notice the huge strategic trick here for non-technical builders. A Tier Two Internal app clears InfoSec in days with standard SSO and backups. A Tier Four Restricted app rightly demands legal privacy reviews, penetration testing, and quarterly access audits.

**Clara:** Before building anything, inspect every column carefully. Ask whether you can cut the one Tier Four field and solve ninety-five percent of the workflow cleanly inside Tier Two or Tier Three.

### Act 4: The CSV Dump Trap vs. Strict Allowlist Import

**Clara:** When you ask a coding agent to build a CSV importer, its default shortcut is storing the entire raw uploaded row as a JSON blob. Next month, when Workday adds a new sensitive column to its export, your app silently ingests it.

**Sam:** So instruct your agent to parse only an explicit allowlist of approved columns and discard every extra column in memory before anything touches your database.

**Clara:** Better yet, ask HR or RevOps for a dedicated minimal export view containing only those four columns from the start. Then sensitive fields never even cross the network to your app.

**Sam:** Fewer columns means simpler code, faster queries, and a lower compliance tier all at the exact same time.

### Act 5: Watch Free-Text Notes Boxes Too

**Clara:** One more customs warning: watch open Comments and Notes text boxes. Watch out even in a clean Tier Two tool. Busy employees will paste credit card numbers or medical notes into open text boxes unless you label them clearly and run basic pattern checks.

**Sam:** A simple helper hint under the input box, 'Do not paste SSNs, credit cards, or personal health info here', plus a regex check blocking card numbers saves real compliance fires.

**Clara:** Stamp your app's exact tier right inside the README header too. When an auditor opens the repo and sees Tier Two Internal verified on line two, review speed doubles.

### Act 6: Your Schema Classification Prompt

**Clara:** Run this check right after locking your schema. Classify every column in our database and CSV imports as Public, Internal, Confidential, or Restricted. Identify which column sets our High-Watermark tier, and list fields we can drop to lower risk.

**Sam:** Never smuggle a Tier Four column inside a Tier Two app. Next in Episode Three, we strip the legal jargon off the three big acronyms that scare every corporate builder: PII, PHI, and PCI.
