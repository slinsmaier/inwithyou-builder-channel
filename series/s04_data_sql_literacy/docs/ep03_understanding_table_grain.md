# S04 Ep 03: Grain: The One Concept That Stops Double-Counted Revenue

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 1 · Operational Tables vs. Analytical Archives)  
> **Mental Model:** One Manifest Row = One Box, Never Mixed With Pallets  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

An Operations dashboard reports $1.8 million in quarterly shipping fees when actual invoices total $600,000. One table mixed pallet-level shipping totals onto three box-level rows per order, tripling the sum silently.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI coding agents build wide 'convenience' tables mixing parent totals (like order_shipping_fee) onto child line-item rows, causing every SUM() query to silently multiply revenue by the number of items.
- **Production Rule:** Declare the exact Grain of every table in one sentence inside SCHEMA.md ('One row represents one...'), never store parent-level dollar totals on child-level rows, and verify `COUNT(*) == COUNT(DISTINCT primary_key)` before summing.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
State the exact row grain of every table in our schema in one plain sentence ('One row = ...'). Flag any table mixing two grains (such as order-level totals repeated on line-item rows) and verify every dashboard SUM runs at the matching grain.
```

### Architecture / InfoSec Review Question

> What does a single row represent in your core reporting table, and how do you guarantee summing a dollar column never double-counts parent totals?

### Drop-In `AGENTS.md` Rule

- **S04-03:** Document the exact single-sentence grain of every database table in SCHEMA.md, never repeat parent-level dollar amounts on child-grain rows, and assert uniqueness on grain keys before running aggregate SUM queries.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $600,000 Shipping Bill Reported as $1.8 Million

**Sam:** An Operations manager built a crisp fulfillment dashboard. On Friday, the CFO stared at one card in shock: quarterly shipping fees showed one point eight million dollars, triple the actual six-hundred-thousand-dollar freight bill.

**Sam:** Nobody typed a wrong math formula. The SQL query literally just said SUM of order_shipping_fee. How can a simple SUM function triple a real number?

**Clara:** Because that table violated the single most sacred law of data modeling: Table Grain. Each order had three line-item rows, and the fifty-dollar order shipping fee was copied onto all three rows. Summing it counted fifty dollars three times.

### Act 2: One Manifest Row = One Box, Never Mixed With Pallets

**Clara:** Picture a warehouse shipping manifest. One clipboard lists pallets: one row per pallet, with pallet freight weight. A second clipboard lists individual boxes inside each pallet: one row per box, with box SKU and item price. You NEVER copy the whole pallet's freight charge onto every individual box row, or weighing the boxes invents phantom freight.

**Sam:** So Table Grain simply answers one plain-English sentence for any table: 'One row in this table represents exactly one BLANK.'

**Clara:** Exactly! One row in invoices represents one customer invoice. One row in invoice_items represents one product SKU on one invoice. One row in daily_active_users represents one employee on one calendar day. If you cannot finish that sentence cleanly, your table is mixing two grains and will corrupt every dashboard built on it.

### Act 3: The Three Grain Traps AI Agents Create Silently

**Sam:** Where do mixed grains usually sneak into an AI-built app without us noticing?

**Clara:** Watch for three traps. Trap one: copying parent-level numbers like order_discount or contract_total onto child line-item rows. Trap two: stacking summary rows, like monthly subtotals, inside the same table as daily transactions. Trap three: webhook retries inserting two duplicate rows for the same invoice without a UNIQUE constraint. Every one of those quietly corrupts executive sums.

### Act 4: The 10-Second Grain Sanity Test Anyone Can Run

**Clara:** Before trusting ANY big dollar sum from an AI-written report, run one ten-second sanity check. Compare total row count, COUNT star, against COUNT DISTINCT of the grain key, like invoice_id.

**Sam:** Suppose my table claims one row per invoice. If COUNT star returns three thousand rows while COUNT DISTINCT invoice_id returns one thousand, I caught a 3x inflation bug in ten seconds!

**Clara:** Make that an automated test in your app too. Every reporting query should assert grain uniqueness before rendering big executive totals on screen or exporting Finance CSVs cleanly every morning.

### Act 5: Roll Up Cleanly Instead of Mixing Downward

**Sam:** Wait: what if my VP's chart legitimately needs BOTH item revenue AND order shipping fees side by side on one screen?

**Clara:** Always roll UP to the coarser grain before joining. First aggregate line items into one subtotal per order_id. Now both tables share the exact same grain, one row per order, so joining them preserves exact penny-for-penny truth without multiplying a single fee.

### Act 6: Your Grain Declaration Prompt

**Clara:** Run this check on every schema and reporting PR. State the exact grain of every table in one sentence inside SCHEMA.md. Flag any parent-level dollar column stored on child rows, and add a uniqueness test proving COUNT star matches COUNT DISTINCT on the grain key.

**Sam:** One row, one clear unit, zero phantom tripling on the CFO's dashboard. Next in Episode Four, we decode Facts versus Dimensions so you can organize any analytics database cleanly without BI consultant jargon.
