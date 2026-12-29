# S04 Ep 05: Historical Snapshots: What Price Did We Quote in Q2?

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 1 · Operational Tables vs. Analytical Archives)  
> **Mental Model:** Overwrite the Label vs. Stamp a Dated Archive Version  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

When Finance raises a software SKU price from $100 to $140 in October, an internal app that only links product_id silently rewrites every Q1 and Q2 historical revenue chart upward by forty percent.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders link invoices solely to a mutable `products.unit_price` column or overwrite `customer.tier` in place, accidentally altering closed quarterly revenue and historical cohort analysis whenever prices or tiers change.
- **Production Rule:** Freeze immutable transaction facts at purchase time (`unit_price_cents_at_sale` on `invoice_items`), and track changing reference attributes with `effective_from` / `effective_to` dates (SCD Type 2) when historical reporting matters.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our schema for silent history rewrites: identify every mutable reference field (prices, tax rates, commission %, customer tier, rep territory) that must be snapshotted on transactions or versioned with effective dates so closed quarters never shift.
```

### Architecture / InfoSec Review Question

> If we raise a product price or move a customer from Enterprise to Mid-Market tomorrow, will last quarter's closed revenue and commission reports remain 100% unchanged?

### Drop-In `AGENTS.md` Rule

- **S04-05:** Never compute historical invoice totals, taxes, or commissions by joining current mutable prices; snapshot point-in-time prices on transaction rows and use effective-dated version rows when historical dimension states matter.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The October Price Hike That Rewrote Q1 Revenue

**Sam:** Picture October first. Finance raises your flagship software SKU from one hundred dollars to one hundred forty dollars inside the admin panel. Ten minutes later, the CFO opens the Q1 revenue report and sees closed Q1 revenue magically jumped forty percent!

**Sam:** Wait: in Episode Four we linked invoices to a clean Products reference card so updates stayed tidy. Now updating the price on that card rewrote closed history! How do we avoid breaking the past?

**Clara:** Welcome to the exact fork in the road Data Architects call Slowly Changing Dimensions. Before editing any reference card, ask one blunt question: should this change rewrite the past, or preserve what was true back then?

### Act 2: Type 1 (Overwrite Typo) vs. Type 2 (Dated Archive History)

**Clara:** You only need two flavors. Type One means Overwrite In Place. Use Type One for fixing spelling mistakes, correcting a phone number, or renaming a sales region when executives WANT all five years rolled under the new name.

**Sam:** And Type Two means Keep Dated Versions. Instead of erasing the old row, you close it with an effective_to timestamp and insert a brand-new row with effective_from equal to today.

**Clara:** Exact hit! Use Type Two whenever history drives money or accountability. Examples include which sales rep owned an account in Q2, which tier a customer held before upgrading, or which commission rate applied last quarter.

### Act 3: The Easiest App Builder Rule: Freeze Prices on the Receipt

**Sam:** For invoices and quotes inside my operational app, is there an even simpler pattern than building full Type Two version tables for every price?

**Clara:** Yes! Always snapshot financial values straight onto the receipt row at the moment the transaction occurs. Store unit_price_cents_at_sale, tax_rate_at_sale, and discount_cents_at_sale directly on invoice_items. Even if the catalog price triples next Tuesday, your Q1 paper receipt stays frozen forever.

**Sam:** Just like a real printed paper receipt in your pocket never changes when the store raises prices next month!

### Act 4: How Type Two Effective Dates Actually Look in a Table

**Sam:** Walk me through one real row example. Acme Corp was on the Starter plan from January to June, then upgraded to Pro in July.

**Clara:** Row one says Acme Corp, Starter, effective_from January first, effective_to June thirtieth, is_current false. Row two says Acme Corp, Pro, effective_from July first, effective_to NULL, is_current true. Want today's plan? Filter WHERE is_current is true. Want April's plan? Check which row covered April fifteenth. Every past month stays crystal clear with zero guesswork!

### Act 5: The Five Fields You Must NEVER Overwrite Silently

**Clara:** Save this five-item watchlist before your next database review: product prices, tax rates, commission percentages, customer pricing tiers, and rep territories. Overwriting any of those five in place without a snapshot or effective dates breaks closed financial reports and fails Finance audits.

**Sam:** Closed quarters should NEVER move when someone clicks Save in an admin settings screen today. Testing that exact invariant after a fake price hike catches silent bugs before Finance ever sees them.

### Act 6: Your Historical Integrity Prompt

**Clara:** Run this check on every schema touching money or customer tiers. Audit our tables for silent history rewrites. Snapshot prices, taxes, and discounts onto transaction rows at sale time. Add effective-dated Type Two history for any tier or territory attribute needed for past-quarter reporting.

**Sam:** Phase One complete: you now think like a real data modeler. Up next in Phase Two, Episode Six, we teach you how to read and audit ANY AI-generated SQL query in sixty seconds flat.
