# S04 Ep 06: How to Read Any AI-Generated SQL Query in 60 Seconds

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 2 · Reading & Probing SQL Without Being an Analyst)  
> **Mental Model:** Reading a Shipping Manifest From Bottom Filter to Top Summary  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A Product Manager pastes an AI-generated forty-line SQL query into her retention dashboard without reading the middle WHERE clause. One tiny line quietly filtered out all annual enterprise contracts, reporting 40 percent lower renewal revenue to the board.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Non-technical builders treat AI-generated SQL as an unreadable black box and paste 60-line nested subqueries straight into dashboards without auditing tables, joins, or hidden WHERE filters.
- **Production Rule:** Audit every AI-written SQL query in 60 seconds using the 5-Stop Scan (FROM tables -> JOIN keys -> WHERE filters -> GROUP BY grain -> SELECT math) and insist your agent write readable named CTE blocks instead of nested subqueries.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Rewrite this SQL query using clear named CTE blocks (one logical step per WITH block), add a 1-line plain-English comment above each CTE, and explicitly list every table, join type, and filter exclusion.
```

### Architecture / InfoSec Review Question

> Can a business stakeholder verify in sixty seconds which rows this SQL query includes, excludes, and sums without deciphering deeply nested subqueries?

### Drop-In `AGENTS.md` Rule

- **S04-06:** Write all analytical SQL queries using readable named CTEs (WITH blocks) with plain-English step comments instead of deeply nested subqueries, and explicitly explain every WHERE filter and JOIN.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The One Hidden WHERE Line That Erased Enterprise Renewals

**Sam:** Welcome to Phase Two: Reading and Probing SQL Without Being an Analyst. Last month a Product Manager asked an AI agent for a quarterly renewal query. She pasted forty dense lines into her dashboard and showed the board a scary forty percent drop.

**Sam:** Turns out line twenty-two quietly said WHERE billing_cycle equals monthly. It threw away every single annual enterprise contract in silence! Yet staring at forty lines of SQL feels intimidating when you are not an engineer.

**Clara:** Good news: you never need to write complex SQL from scratch. Reading and auditing ANY AI-generated SQL query takes sixty seconds once you learn the five-stop scan.

### Act 2: Why Reading SQL Top-to-Bottom Confuses Beginners

**Clara:** SQL looks weird to beginners because it puts the final output at the top with SELECT, even though the database actually starts in the middle with FROM! So skip line one completely and scan five stops in exact database order.

**Sam:** Stop one: FROM, which raw cabinet are we pulling rows from? Stop two: JOIN, which second table are we stapling on? Stop three: WHERE, which rows did the AI silently throw in the trash? Stop four: GROUP BY, what bucket are we rolling up into? Stop five: jump back up to SELECT and check the SUM or COUNT math.

**Clara:** On that renewal dashboard, scanning Stop Three immediately spots WHERE billing_cycle equals monthly in five seconds flat. Ninety percent of executive reporting bugs hide right inside Stops Two and Three.

### Act 3: Ban Nested Subqueries: Demand Named CTE Recipes Instead

**Sam:** Wait: what happens when the AI spits out a horrible Russian-doll query with five SELECT statements nested inside parentheses?

**Clara:** Reject it immediately and tell your agent: rewrite this using named CTEs, Common Table Expressions. A CTE uses the word WITH at the top to break scary SQL into clean recipe blocks. Step one paid_invoices, Step two active_customers, Step three final_summary.

**Sam:** Any PM or Finance partner can read three labeled recipe blocks top to bottom in thirty seconds and verify every single business rule without guessing!

### Act 4: WHERE vs. HAVING: Filtering Before vs. After Grouping

**Sam:** One quick vocabulary check: why do AI queries sometimes have both a WHERE line AND a HAVING line?

**Clara:** Super simple. WHERE filters individual raw receipts BEFORE you add them up, like removing cancelled orders or test accounts. HAVING filters the grouped totals AFTER you add them up, like keeping only regions with total sales above one hundred thousand dollars. Once you picture raw rows versus totals, you never confuse them again.

### Act 5: Ask Your AI to Narrate Every Filter in Plain English

**Clara:** Whenever an agent hands you SQL for a dashboard or CSV export, ask one follow-up question before merging: list every single row category this query EXCLUDES in plain bullets. Seeing 'excludes annual contracts' or 'excludes zero-dollar trials' written in plain English exposes silent blind spots immediately.

**Sam:** Five-stop scan plus plain-English exclusion bullets. You never paste black-box SQL into an executive screen again, and board meetings stay completely calm.

### Act 6: Your 60-Second SQL Audit Prompt

**Clara:** Keep this prompt pinned in AGENTS.md for every analytics query. Write all dashboard SQL using readable named CTE blocks with a one-line business comment above each block. Never nest deep subqueries, and explicitly list every row category excluded by WHERE or JOIN clauses.

**Sam:** Sixty seconds to read any query with confidence and catch silent filter traps early. Next in Episode Seven, we zoom into Stop Two, Inner versus Left Joins, and the infamous Fan-Out Inflation Bug that breaks half of corporate reporting.
