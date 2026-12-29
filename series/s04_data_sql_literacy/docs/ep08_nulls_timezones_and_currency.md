# S04 Ep 08: NULLs, Timezones & Currency Rounding: Silent Math Killers

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 2 · Reading & Probing SQL Without Being an Analyst)  
> **Mental Model:** Empty Blanks, Global Clocks & Penny Ledgers  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A global SaaS dashboard reports average customer discount as 20 percent instead of 5 percent because SQL AVG() silently skipped 750 customers whose discount column was NULL instead of zero, while UTC midnight pushed late California deals into next quarter.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders let SQL `AVG()` ignore NULL rows silently, compare dates without explicit corporate timezone conversion, and store money as floating-point decimals (`FLOAT`) that drift by pennies across thousands of invoices.
- **Production Rule:** Wrap nullable numeric fields with `COALESCE(col, 0)` when blanks mean zero, store all timestamps in UTC (`TIMESTAMPTZ`) and convert explicitly at report boundaries, and store money strictly in integer cents (`BIGINT`) or exact `NUMERIC(12,2)`.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our schema and reporting SQL for three silent math killers: (1) nullable columns inside AVG/SUM/NOT IN missing COALESCE, (2) timestamp filters missing explicit UTC-to-business-timezone conversion, and (3) any FLOAT column storing currency instead of BIGINT cents or NUMERIC.
```

### Architecture / InfoSec Review Question

> Are all timestamps stored in UTC with explicit reporting timezone rules, all currency stored without floating-point drift, and NULLs handled explicitly in averages?

### Drop-In `AGENTS.md` Rule

- **S04-08:** Store timestamps strictly as TIMESTAMPTZ (UTC), store money strictly as BIGINT cents or exact NUMERIC (never FLOAT), and explicitly handle NULL values with COALESCE in all analytics math.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: How NULL Turned a 5% Average Discount Into 20%

**Sam:** Picture one thousand customer contracts. Two hundred fifty received a twenty percent discount. The other seven hundred fifty paid full price, so their discount column was left blank, NULL. What does SQL's AVG function report for average discount?

**Sam:** Instead of five percent across all thousand customers, SQL calmly outputs TWENTY percent! The VP of Sales panics thinking reps gave away the store. Why did SQL ignore 750 full-price customers?

**Clara:** Because in databases, NULL never means zero. NULL means missing or unknown. SQL's AVG function skips NULL rows completely from both numerator and denominator, quietly shrinking your sample size by seventy-five percent.

### Act 2: Killer 1: NULLs & The One-Word Shield Called COALESCE

**Clara:** Whenever a blank genuinely means zero, like discount, refund amount, or bonus paid, wrap it in one clean SQL word: COALESCE. Writing COALESCE(discount, 0) tells Postgres: if discount is blank, substitute zero before taking the average. Instantly twenty percent drops back to the true five percent.

**Sam:** Wait: what about customer satisfaction survey scores where half the customers never replied? There, leaving NULL blank is RIGHT because non-respondents did not rate us zero stars!

**Clara:** Exact business judgment! Blank discount equals zero, use COALESCE. Unanswered survey score equals unknown, leave NULL and report response rate alongside the average. Never let an AI guess which business meaning you intended.

### Act 3: Killer 2: The Midnight UTC Quarter-Close Trap

**Sam:** Now for Killer Two: timezones. A California enterprise rep closes a two-hundred-thousand-dollar deal at six PM Pacific Time on September thirtieth, the last day of Q3. Why did the Finance dashboard put that deal into Q4 instead?

**Clara:** Because six PM Pacific Time is one AM on October first in UTC, Coordinated Universal Time! Every database MUST store raw timestamps in UTC using TIMESTAMPTZ so global events stay in exact chronological order. Then, at the reporting layer, convert explicitly to Finance's official corporate close timezone before grouping by day or quarter.

### Act 4: Killer 3: Floating-Point Pennies & Currency Conversion Dates

**Clara:** Killer Three hits international apps and financial sums: storing money as FLOAT. In computer binary math, zero point one plus zero point two literally equals zero point three zero zero zero zero zero zero four! Across ten thousand invoices, floating-point drift makes your ledger fail penny reconciliation.

**Sam:** So store money strictly as integer BIGINT cents or exact NUMERIC, and save the three-letter currency code like EUR or USD. Also snapshot the exchange rate on the sale date so Euro swings never rewrite past USD totals!

**Clara:** Exact integer math plus frozen exchange rates guarantees your app ledger ties out to the last penny during Finance close.

### Act 5: Three Quick Checks Before Trusting Any Financial Chart

**Sam:** Before any quarterly dashboard hits a VP's inbox, run three quick checks. Check how blanks enter averages, verify which clock draws midnight quarter cutoffs, and confirm money lives in exact cents with frozen exchange rates.

**Clara:** Those three checks catch more real-world accounting bugs than any fancy BI visualization library ever will, saving you from awkward executive revisions. Run them once before launch and lock them into your automated CI regression tests forever.

### Act 6: Your Silent Math Killers Audit Prompt

**Clara:** Paste this audit check onto every schema and reporting pull request. Audit our database columns and SQL queries for NULL average bias, missing corporate timezone conversion on UTC timestamps, and any FLOAT money columns that could cause penny drift.

**Sam:** Blanks, clocks, and pennies locked down tight for Finance close. Next in Episode Nine, we decode Grouping, Running Totals, and Retention Cohorts using window functions in plain English.
