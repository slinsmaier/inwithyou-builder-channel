# S16 Ep 17: Field Clinic 17: Migrating A Mission-Critical 40-Tab Excel Monster To Postgres Cleanly

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 3 · Data, Integration & Legacy ERP Clinics)  
> **Mental Model:** Moving Family Valuables Out Of Overstuffed Cardboard Boxes Into Numbered Steel Drawers  
> **Target Runtime:** ~4.2 min

---

## 1. The Workplace Incident

Every enterprise has THAT terrifying 80MB shared spreadsheet tracking pricing, headcount, or inventory where one accidental sort corrupts six months of history! Clara and Sam map the calm 4-step Excel-to-Postgres migration that keeps Finance happy.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Forcing Finance analysts to give up Excel overnight OR importing raw messy spreadsheet tabs straight into flat SQL tables with hidden formula bugs intact.
- **Production Rule:** Execute the calm 4-Step Migration: (1) Separate input data tabs from formula logic tabs and reference lookups, (2) Model normalized Postgres tables + pure Python/SQL calculation formulas, (3) Run a 2-week Parallel Parity check proving exact penny-for-penny match with the old workbook, and (4) Keep a 1-click 'Export To Excel' button while flipping the old master workbook read-only.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Plan a zero-drama migration for our 40-tab Finance Excel workbook into PostgreSQL + web app: separate raw inputs, lookup dimensions, and derived formulas into normalized SQL tables + unit-tested Python math, design a penny-for-penny parallel parity test script, and include clean read-only Excel export for ad-hoc analyst modeling.
```

### Architecture / InfoSec Review Question

> Have we proven penny-for-penny mathematical parity between our new Postgres calculation engine and the legacy Excel workbook across the last 2 closed quarters before retiring the sheet?

### Drop-In `AGENTS.md` Rule

- **S16-17:** Migrate critical corporate spreadsheets by separating inputs, lookups, and formulas into normalized Postgres + tested code, proving penny-for-penny parallel parity first, and offering clean Excel export rather than banning analysts from spreadsheets.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Every Fortune 500 Has 'Master_Pricing_FINAL_v19_DONT_TOUCH.xlsx'

**Clara:** Welcome to Clinic Seventeen! Admit it: your department runs a terrifying eighty-megabyte spreadsheet named something like `Master_Pricing_FINAL_v19_DO_NOT_SORT. xlsx`! Three people edit it simultaneously, macros crash every Friday, and zero audit trail tracks who changed cell `G42`! Yet Finance panics the second anyone suggests deleting Excel!

**Sam:** Hold this mental model: Moving Priceless Tax Receipts Out Of Overstuffed Soggy Cardboard Boxes Into Locked, Numbered Steel Drawers, While Still Handing Analysts Clean Photocopies Whenever They Want! Never declare war on Excel; move the SYSTEM OF RECORD cleanly into Postgres!

### Act 2: Step 1: Dissect The 40 Tabs Into Strictly 3 Buckets (Inputs, Lookups, Formulas)

**Sam:** Step One shrinks a scary forty-tab monster down to crystal clarity in two hours! Every spreadsheet tab belongs to ONE of three buckets! Bucket One: human input rows (deals, budgets, headcount) become normalized Postgres tables with `CHECK` constraints! Bucket Two: static reference tabs (tax rates, FX tables, SKUs) become versioned SCD Type Two dimension tables! Bucket Three: fragile `VLOOKUP` and `IF` chains become unit-tested Python or SQL formulas!

**Clara:** Watch this happen almost every single time. Translating forty Excel tabs into clean SQL almost ALWAYS uncovers two silent formula bugs that had been quietly miscalculating totals for eighteen months!

### Act 3: Step 2: Run A 2-Week Penny-For-Penny Parallel Parity Proof!

**Clara:** Step Two wins Finance over permanently: run a two-week Parallel Parity Proof! Load the exact last two closed quarters into your new Postgres app. Run an automated diff script comparing EVERY SINGLE output line penny-for-penny against the old Excel file! Every penny must either match 100 percent OR trace to an explicit documented legacy Excel bug that Finance signs off on fixing!

**Sam:** The afternoon your Controller sees ten thousand rows reconcile to the exact cent with full audit timestamps showing WHO edited every number. They will beg you to retire the spreadsheet!

### Act 4: Step 3 & 4: Ship A 1-Click 'Download Excel' Button & Lock The Old File Read-Only!

**Sam:** Step Three is pure psychology gold! Analysts love Excel for quick ad-hoc what-if modeling! Give them a fast one-click 'Export Clean Excel' button right inside your web app! Now Postgres owns master entry, permissions, backups, and version history, while analysts still run scratch pivot tables freely whenever they want!

**Clara:** Step Four seals the cutover: after two clean parallel weeks, set `Master_Pricing_FINAL_v19. xlsx` strictly to readonly archive so nobody accidentally types fresh data into the dead workbook! Remember the human side of retiring a beloved forty-tab Excel monster. Usually one veteran finance analyst built that workbook over four years, and their reputation rests on never missing a close deadline. Never insult the spreadsheet in public. Invite that analyst as Lead Co-Designer on Day One, walk through every hidden macro tab together. Put their name at the top of the Penny Parity sign-off sheet.

### Act 5: What You Just Gained Overnight: Concurrency, Audit Logs & Zero Formula Rot

**Clara:** Fifty staff now collaborate simultaneously with zero file-lock popups, every single cell edit carries an immutable Okta user ID and timestamp. Downstream BI and AI tools finally get clean relational SQL! Keep the old Excel workbook running in parallel read-only shadow mode for strictly two full monthly closes. During Close One, reconcile every single penny mismatch and document any legacy Excel formula bugs you uncovered along the way. The afternoon Close Two hits one hundred percent automated penny parity in three seconds flat, that analyst will proudly help you lock the old workbook into read-only archive.

**Sam:** Wait, what happens during that migration when you discover the old sheet has 'Acme Corp', 'ACME LLC', and 'Acme Inc. ' as three separate vendors? Let us cure dirty human data in Clinic Eighteen!

### Act 6: Clinic 17 Prescribed: Dissect Tabs, Prove Penny Parity & Keep Excel Export!

**Clara:** Clinic Seventeen prescription locked! Move truth into steel Postgres drawers, prove penny-for-penny parity, keep one-click Excel export, and archive the old workbook readonly! See you in Clinic Eighteen!

**Sam:** Grab our Excel-to-Postgres Dissection Worksheet inside the Clinic Seventeen study guide! See you in Clinic Eighteen!
