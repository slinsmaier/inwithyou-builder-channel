# S04 Ep 09: Grouping, Running Totals & Cohorts in Plain English

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 2 · Reading & Probing SQL Without Being an Analyst)  
> **Mental Model:** Collapsing Folders Into Totals vs. Writing Rank & Running Sums in the Margin  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A Strategy director asks for a table showing every enterprise customer's monthly spend right beside their cumulative year-to-date total and top-three rank inside their region. Instead of ten brittle Excel macros, one clean SQL window function computes all three reliably in milliseconds.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders export raw tables to Excel and build fragile VLOOKUPs for rankings, deduplication, and running totals because SQL `OVER (PARTITION BY ... ORDER BY ...)` syntax looks intimidating when coding agents suggest it.
- **Production Rule:** Read `OVER (PARTITION BY group ORDER BY sort)` as 'write a margin note without collapsing rows': use it for running totals, deduplicating the latest record per ID (`ROW_NUMBER() = 1`), and monthly retention cohorts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Use a readable CTE with SQL window functions (`ROW_NUMBER() OVER (PARTITION BY ...)` or `SUM() OVER (...)`) instead of nested self-joins for latest-record deduplication, regional rankings, and running totals, and comment the exact partition and sort order.
```

### Architecture / InfoSec Review Question

> When deduplicating synced records or computing running totals, is your sort tie-breaker deterministic so the query returns the exact same answer every time it runs?

### Drop-In `AGENTS.md` Rule

- **S04-09:** Use SQL window functions inside named CTEs for deduplication (`ROW_NUMBER() = 1`), rankings, and running totals, always specifying a deterministic tie-breaker in `ORDER BY`.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Fragile Excel Sheet Running Ten VLOOKUP Macros

**Sam:** Every Monday morning, an Ops analyst exports twenty thousand rows from an internal app into Excel. She sorts by region, drags a running-total formula down twenty thousand cells, ranks top vendors, and prays nothing shifts.

**Sam:** When I asked my AI agent to automate that report in Postgres, it printed scary words like OVER, PARTITION BY, and ROW_NUMBER. What on earth do those actually do?

**Clara:** You just met SQL Window Functions, the cleanest superpower in modern analytics. GROUP BY collapses a stack of receipts into one summary line. A Window Function writes a neat calculation right in the margin of EVERY receipt without collapsing the stack.

### Act 2: GROUP BY (Collapse Stack) vs. Window Function (Margin Note)

**Clara:** Picture one thousand customer orders across four regions. Run GROUP BY region, and Postgres collapses all one thousand rows down into four summary rows, hiding every individual customer. Run SUM(amount) OVER (PARTITION BY region), and Postgres keeps all one thousand rows intact while writing that region's total right beside each customer!

**Sam:** Wait: so PARTITION BY simply means restart the calculation inside each bucket, like each region or customer? And ORDER BY means walk down the rows in date or dollar order?

**Clara:** Exactly! Next time you see OVER (PARTITION BY region ORDER BY created_at) in AI SQL, read it aloud cleanly. Inside each region, walking in chronological order, calculate this margin column.

### Act 3: Three Corporate Jobs Window Functions Solve Effortlessly

**Clara:** Four daily corporate tasks become effortless with window functions. First: running year-to-date revenue curves. Second: Top Three accounts inside each sales territory. Third: month-over-month percent change using LAG to peek at the previous month's row. Fourth, and most useful for builders: ROW_NUMBER equals one to deduplicate messy tables and keep only the single newest row per customer.

**Sam:** Oh! Every time a CRM sync drops three copies of one customer status update, ROW_NUMBER saves us. Partition by customer_id, order by updated_at descending, and grab the single newest record cleanly!

### Act 4: Cohort Retention Tables Without Spreadsheet Nightmares

**Sam:** Executives constantly ask for retention cohort triangles: 'Of customers who joined in January, what percent still paid in April?' Does a window function power that too?

**Clara:** Yes! MIN(invoice_month) OVER (PARTITION BY customer_id) stamps every customer's first-ever purchase month onto all their later invoices. Subtracting cohort month from invoice month gives Month Zero, Month One, Month Two, Month Three automatically. Zero manual Excel pivot stitching.

### Act 5: The Hidden Tie-Breaker Rule Every Builder Must Check

**Clara:** One audit check catches subtle flaky dashboards immediately. Whenever your AI uses ROW_NUMBER to pick the latest row, verify ORDER BY includes a unique tie-breaker like updated_at DESC, id DESC. If two updates land in the exact same millisecond without a tie-breaker, Postgres picks a random winner every time you refresh!

**Sam:** Adding comma id descending guarantees the exact same deterministic row wins every single Monday morning, eliminating mysterious one-row dashboard flips forever across every region and team.

### Act 6: Your Clean Window Function Prompt

**Clara:** Use this prompt whenever a stakeholder asks for rankings, running totals, latest-status dedup, or retention cohorts. Implement this inside a readable named CTE using SQL window functions. Add a plain-English comment explaining the partition bucket and sort order, and include a unique ID tie-breaker so results stay 100 percent deterministic.

**Sam:** Window functions decoded without fear. Next in Episode Ten, we finish Phase Two with Read-Only Analytics Safety. Learn how executives can explore reports freely without crashing or leaking data from your live app.
