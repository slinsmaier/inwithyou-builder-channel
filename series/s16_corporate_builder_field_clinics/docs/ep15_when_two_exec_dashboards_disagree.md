# S16 Ep 15: Field Clinic 15: Solving 'Why Does Finance's Revenue Differ From Sales's Dashboard?'

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 3 · Data, Integration & Legacy ERP Clinics)  
> **Mental Model:** Two Airport Clocks Showing Different Times Because One Uses Local Time And One Uses UTC  
> **Target Runtime:** ~4.3 min

---

## 1. The Workplace Incident

Monday morning QBR panic: Sales reports $12.4M Q3 revenue while Finance reports $11.8M! Before rebuilding any dashboard, Clara and Sam run a 15-minute 4-Point Reconciliation Triage exposing the exact grain, timezone, or filter mismatch.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Quickly patching one BI chart filter to force the numbers to match Finance this Monday without fixing the duplicated metric definitions underneath.
- **Production Rule:** Reconcile conflicting dashboards cleanly in 15 minutes across 4 exact axes: (1) Cutoff timezone (UTC vs Pacific), (2) Status & refund inclusion (booked vs invoiced vs net of credits), (3) Accidental fan-out JOIN multiplying rows, and (4) Move the agreed formula permanently into one Git-reviewed dbt Gold Semantic model.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Compare these two SQL queries producing conflicting Q3 revenue totals ($12.4M vs $11.8M): diff their timestamp timezones, WHERE status/refund exclusions, and JOIN cardinality (checking for 1:N row fan-out), then propose one canonical `dbt` Gold metric definition.
```

### Architecture / InfoSec Review Question

> Are Finance, Sales, and our AI reporting agents reading revenue from one certified Gold metric definition, or three independent BI chart formulas?

### Drop-In `AGENTS.md` Rule

- **S16-15:** Debug conflicting dashboards systematically across Timezone, Status/Refund filters, Join fan-out, and Refresh lag, then consolidate the agreed formula permanently into one tested Gold Semantic Layer.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Welcome To Block 3: The Classic Monday QBR $600K Dashboard Fight

**Clara:** Welcome to Block Three: Data, Integration, and Legacy ERP Clinics! Every corporate builder has survived this brutal Monday QBR freeze! Sales flashes a glossy chart showing 12. 4 million dollars in Q3 revenue! Finance opens their spreadsheet showing 11. 8 million! Instantly the CEO stops trusting BOTH decks!

**Sam:** Hold this mental model: Two Airport Wall Clocks Showing Different Hours Simply Because One Runs On Local Time And One Runs On UTC! Ninety-five percent of executive metric fights come down to four quick forensic checks!

### Act 2: Checks 1 & 2: Timezone Cutoffs & Status/Refund Inclusion Rules

**Sam:** Run Checks One and Two first! Check One, Timezone Cutoff: did Sales filter September thirtieth in California Pacific time while Finance cut off at midnight UTC? One quarter-end evening deal shifts six figures across quarters! Check Two, Status and Credits: did Sales count closed-won bookings while Finance deducted cancelled renewals and credit memos?

**Clara:** Half the time nobody even wrote buggy SQL! Two teams simply attached the exact same label, 'Revenue,' to two totally different business definitions!

### Act 3: Checks 3 & 4: The Silent Join Fan-Out Bug & Refresh Sync Lag

**Clara:** Now run Check Three, the sneakiest SQL bug in corporate BI! Run ONE tiny query comparing `COUNT(*)` against `COUNT(DISTINCT invoice_id)`! If one invoice joined against three payment rows, SQL silently tripled that customer's revenue! Check Four: compare each dashboard's `last_synced_at` stamp to confirm one table did not simply miss last night's batch run!

**Sam:** Pro move: NEVER compare two twelve-million-dollar grand totals! Subtract the two customer lists, grab ONE single customer ID that disagrees, and trace that single row in ninety seconds! Lock one final executive habit before ending the QBR reconciliation call: assign a single named Metric Owner for every board-level KPI inside your company metric catalog. When Revenue Recognized belongs explicitly to the VP of Finance and Qualified Pipeline belongs explicitly to RevOps, teams stop creating competing shadow formulas in local BI workbooks. Accountability kills dashboard drift permanently.

### Act 4: The Permanent Cure: Rename Clearly & Lock One Gold Semantic Model

**Sam:** Now apply the permanent cure! Never band-aid one chart quietly! First, give distinct concepts explicit names: `gross_bookings_usd` versus `net_recognized_revenue_usd`! Second, move the exact Finance-approved SQL into ONE versioned `dbt` Gold table so Sales BI, Finance BI, and AI copilots query the EXACT same column!

**Clara:** Add one automated `dbt` test asserting zero duplicate invoice IDs and exact parity with the ERP ledger so metric drift dies permanently! Let us walk through the exact two-minute executive rescue script when Sales and Finance clash live in the Monday QBR. Do not guess which number is right on the spot. Say calmly, 'Both screens are pulling real records, just with different cutoff definitions. Give me twenty minutes after this call to run our four-point reconciliation check across timezone, credit memos, join cardinality, and sync lag. By noon both teams will share one certified SQL metric view. '

### Act 5: Stamp Every Executive Chart With Metric Name, Definition & Sync Time

**Clara:** Stamp every executive chart subtitle cleanly with its exact metric definition and last sync timestamp! Zero ambiguity, zero QBR ambush! After you reconcile the exact gap down to the penny, lock the winning SQL definition inside your version-controlled `metrics/` folder with a human-readable owner, refresh timestamp. Plain-English formula tooltip right on both dashboards. Next quarter, nobody burns two hours debating whose spreadsheet won because both charts read one governed source of truth.

**Sam:** Speaking of messy corporate data: what if your company's core ERP is a 1998 system with ZERO REST APIs, exporting only nightly SFTP CSV drops? Let us tame it cleanly in Clinic Sixteen!

### Act 6: Clinic 15 Prescribed: Check 4 Axes, Trace 1 Row & Lock 1 Gold Formula!

**Clara:** Clinic Fifteen prescription locked! Sync the clocks across Timezone, Status, Join Fan-Out, and Refresh Lag, trace one single row, and lock one certified Gold definition! See you in Clinic Sixteen for legacy ERPs!

**Sam:** Grab our 15-Minute Dashboard Reconciliation SQL snippet inside the Clinic Fifteen study guide! See you in Clinic Sixteen!
