# S04 Ep 04: Facts vs. Dimensions Without BI Consultant Jargon

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 1 · Operational Tables vs. Analytical Archives)  
> **Mental Model:** Receipts (Events) vs. Reference Cards (Who & What)  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

When a company renames its 'Enterprise West' sales region to 'North America Strategic', an internal app that typed the region string directly onto fifty thousand invoice rows suddenly splits Q3 history across two mismatched chart bars.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders let AI coding agents cram mutable descriptive labels (like department_name, region_label, or vendor_category) directly onto event rows as raw strings instead of linking a clean reference dimension table.
- **Production Rule:** Separate tall, numeric Event tables (Facts: orders, approvals, logins) from wide, descriptive Reference tables (Dimensions: customers, products, departments, calendar dates) linked by foreign keys.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Classify every table in our reporting schema as either a Fact (tall numeric business event) or Dimension (descriptive reference entity). Replace repeated mutable text labels on Fact tables with foreign keys pointing to Dimension tables.
```

### Architecture / InfoSec Review Question

> When Finance reorganizes cost centers or renames regions next quarter, can you update one reference table cleanly without rewriting fifty thousand historical event rows?

### Drop-In `AGENTS.md` Rule

- **S04-04:** Separate numeric event Fact tables from descriptive reference Dimension tables using foreign keys so renaming a region, product, or department updates cleanly in one place.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Region Rename That Broke Twelve Q3 Charts

**Sam:** Every January, corporate leadership announces a quick reorg. Last winter, 'Enterprise West' got renamed 'North America Strategic'. Instantly, twelve charts inside an internal Ops app shattered into two separate bars for the exact same team.

**Sam:** Why did renaming one sales region force engineers to run a scary update across fifty thousand past invoice rows?

**Clara:** Because the app stamped changeable labels directly onto receipts instead of linking a clean reference card. In analytics, separating those two concepts is called Facts versus Dimensions.

### Act 2: Receipts (Events) vs. Reference Cards (Who, What & Where)

**Clara:** Drop all consultant jargon. A Fact table is a tall stack of business receipts: verbs and numbers you sum or count, like invoices, payouts, support tickets, or logins. Every row holds amounts, quantities, timestamps, and tiny ID pointers.

**Sam:** And a Dimension table is your drawer of crisp reference cards: the nouns you slice and filter by, like Customers, Employees, Products, Cost Centers, and Calendar Dates.

**Clara:** Here is the two-second rule you will never forget. Listen to any executive question: 'Show me Total Spend BY Department BY Quarter.' Everything before the word BY lives in a Fact table. Everything after the word BY lives in a Dimension table.

### Act 3: Why Engineers Call This a Star Schema

**Sam:** Wait: is THAT all a Star Schema is? One Fact receipt table sitting in the middle with Customer, Product, Region, and Date reference cards pointing inward like star rays?

**Clara:** Yes! That is literally the entire BI textbook in thirty seconds. When leadership renames 'Enterprise West' to 'North America Strategic', you edit ONE single cell on the Region dimension card. Every single chart across five years of invoices updates cleanly in one millisecond.

**Sam:** Plus every BI tool like Tableau, Power BI, and Looker expects a Star Schema, so dashboards run super fast with zero confusing joins.

### Act 4: The Secret Weapon Nobody Builds: A Calendar Date Table

**Clara:** One dimension table surprises non-engineers every single time: dim_date, a simple 3,650-row Calendar table covering ten years. Why bother when Postgres already has built-in timestamps?

**Sam:** Because real companies have weird fiscal years starting February first, custom 4-4-5 retail weeks, and regional bank holidays! Storing fiscal_quarter and is_business_day once in dim_date stops fifty charts from writing buggy date math.

**Clara:** Whenever Finance asks for daily revenue per working day excluding US and German holidays, one simple join to dim_date answers it cleanly in two seconds. Zero custom date bugs across twelve different charts.

### Act 5: Keep Fact Tables Narrow and Dimension Tables Descriptive

**Sam:** Even inside a small internal Postgres app, this simply means storing region_id and vendor_id on my invoices table instead of typing vendor names as raw strings, right?

**Clara:** Exactly! Clean normalized tables in your app map effortlessly into Facts and Dimensions when Data Engineering connects your warehouse later. Zero messy rewrites, zero duplicated spellings like 'Acme' versus 'ACME Corp', and zero split bars after a January reorg. Your schema stays calm, consistent, and executive-ready even as your entire company scales.

### Act 6: Your Star Schema Check Prompt

**Clara:** Run this check before finalizing any reporting schema. Label every table in SCHEMA.md as Fact or Dimension. Replace repeated mutable text labels on Fact tables with foreign keys to Dimension tables, and confirm fiscal quarter grouping uses one shared calendar lookup.

**Sam:** Wait: what if updating a reference card OVERWRITES history you actually needed to keep, like what price we quoted a client back in Q2? Next in Episode Five, we unpack Slowly Changing Dimensions and historical snapshots so past quarters stay untouched.
