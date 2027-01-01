# S15 Ep 07: Capstone Ch 07: Meridian's Normalized Postgres Schema, Integer Cents & Soft Deletes

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 2 · Core Data Vault, Security, Async Workers & dbt)  
> **Mental Model:** Fireproof Bank Vault Ledger With Numbered Ink Entries And Zero Erasers  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Phase Two begins! Before writing a single UI form, Clara and Sam design Meridian Global's core PostgreSQL tables for vendors, signed contracts, rate cards, invoices, and variance flags using integer cents, strict foreign keys, indexes, and ON DELETE RESTRICT soft deletes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Letting an AI coding tool create a flat spreadsheet table with FLOAT dollar columns, comma-separated tag strings, missing foreign keys, and ON DELETE CASCADE that wipes 5 years of financial invoices if someone deletes a vendor.
- **Production Rule:** Normalize Meridian's core schema into 6 clean PostgreSQL tables (`subsidiaries`, `vendors`, `contracts`, `rate_card_items`, `invoices`, `invoice_variances`) using `BIGINT` integer cents, `CHECK` constraints, `FOREIGN KEY ... ON DELETE RESTRICT`, `archived_at` soft deletes, and indexed filter columns.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design Meridian Global's PostgreSQL migration `001_core_ledger.sql` with 6 normalized tables (`subsidiaries`, `vendors`, `contracts`, `rate_card_items`, `invoices`, `invoice_variances`): use `BIGINT` cents with currency codes, strict `NOT NULL` and `CHECK` rules, `ON DELETE RESTRICT` + `archived_at` soft deletes, S3 object keys (zero raw PDF blobs), and composite indexes on our top 5 dashboard queries.
```

### Architecture / InfoSec Review Question

> If an administrator accidentally attempts to delete a vendor record linked to 400 paid invoices, does the database physically block deletion while preserving our 7-year audit trail?

### Drop-In `AGENTS.md` Rule

- **S15-07:** Store every monetary field in PostgreSQL `BIGINT` cents plus ISO currency, enforce `FOREIGN KEY ... ON DELETE RESTRICT` with `archived_at` soft deletes on regulated tables, and index every foreign key and filter path.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Welcome To Phase 2: Pouring Meridian's Postgres Vault Before Any UI Screen

**Clara:** Welcome to Phase Two of our Meridian Global Capstone! Phase One locked our spec, threat model, five-layer map, and six CI gates. Now we pour the real foundation: Meridian's PostgreSQL database schema! Remember our mental model: A Fireproof Bank Vault Ledger With Numbered Ink Entries And Zero Erasers!

**Sam:** Every UI screen, API route, dbt Gold mart, and AI agent reads from these exact tables! Spending two focused hours locking clean SQL tables today prevents weeks of ugly data migrations next month! Treat these six SQL tables as the legal system of record for every supplier dollar flowing through Meridian Global!

### Act 2: Our 6 Normalized Tables (Zero Giant Spreadsheet Blobs)

**Sam:** Instead of jamming everything into one giant messy spreadsheet table, we model six clean real-world nouns! First, `subsidiaries` holds our twelve US and European entities. Second, `vendors` holds unique master supplier records. Third, `contracts` stores signed MSA dates, notice windows, and the S3 PDF pointer key, never raw binary files!

**Clara:** Fourth, `rate_card_items` holds confirmed unit prices per SKU, separated cleanly from drafts! Fifth, `invoices` ingests nightly NetSuite billing lines. Sixth, `invoice_variances` tracks every overcharge flag, exact PDF page citation, and human Finance AP approval decision! Notice zero duplicated vendor addresses and zero comma-separated ID strings!

### Act 3: Rule 1: BIGINT Integer Cents & SQL CHECK Constraints (Kill Float Drift)

**Clara:** Watch the first trap AI coding agents slip into schemas: typing money columns as `FLOAT`! Binary floating-point math turns simple totals into fifty-nine point nine seven zero zero zero one, causing Finance audit failures! In Meridian's Postgres schema, EVERY dollar or euro amount lives in `BIGINT` integer cents paired with a three-letter ISO `currency_code`!

**Sam:** We also attach strict SQL `CHECK` constraints directly on the table! Unit price cents must be greater than zero. Renewal end date must strictly follow start date. Status must match an explicit allowed list (`draft`, `confirmed`, `archived`). Even a buggy script can NEVER corrupt our ledger!

### Act 4: Rule 2: ON DELETE RESTRICT + Soft Deletes (Zero Accidental Audit Wipeouts)

**Sam:** AI agents love writing `ON DELETE CASCADE` on foreign keys! Never let that near corporate money! If someone deletes a vendor row, `CASCADE` silently evaporates five years of signed contracts and disputed invoices in two milliseconds!

**Clara:** Meridian enforces `ON DELETE RESTRICT` across every financial foreign key, paired with an `archived_at` soft-delete timestamp! When a supplier retires, Procurement marks them archived. Active dropdowns hide them cleanly, yet external auditors can still trace every single euro paid over the last seven years! That gives Legal and External Audit ironclad seven-year traceability with zero extra code!

### Act 5: Rule 3: Index Top 5 Read Paths & Prove Performance At 100x Scale

**Clara:** Before calling our migration done, we inspect Meridian's top five read screens! Procurement sorts contracts by `subsidiary_id` and upcoming `renewal_date`. Finance AP filters `invoice_variances` by `status` and largest dollar overcharge. We create explicit composite indexes on every foreign key and filter path right inside migration one!

**Sam:** We even seed one hundred fifty thousand synthetic invoice rows in our local test container and run `EXPLAIN ANALYZE`! Every dashboard query confirms clean Index Scans under eight milliseconds, matching our 300-millisecond NFR budget with massive headroom!

### Act 6: Chapter 07 Locked: 6 Clean Tables, Integer Cents & 7-Year Audit Safety

**Clara:** Chapter Seven is locked! Meridian's six normalized tables enforce integer cents, strict SQL checks, soft deletes, and fast Day-One indexes! Next up in Chapter Eight: bolting Postgres `FORCE ROW LEVEL SECURITY` onto every single table so a US buyer can never read a Frankfurt subsidiary contract!

**Sam:** Grab Meridian's complete `001_core_ledger. sql` migration inside the Chapter Seven study guide! See you in Chapter Eight!
