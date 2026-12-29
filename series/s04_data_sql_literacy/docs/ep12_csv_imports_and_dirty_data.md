# S04 Ep 12: Surviving Real Corporate Spreadsheets & Dirty CSV Uploads

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 3 · Pipelines, Search & Modern AI Data)  
> **Mental Model:** Quarantine Inspection Table Before Entering the Vault  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A regional manager uploads a 5,000-row vendor pricing CSV exported from Excel. Halfway through, row 2,412 crashes on a European comma decimal and trailing space, leaving 2,411 half-imported rows polluting live pricing with zero rollback.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI coding agents write naive row-by-row CSV loops straight into live Postgres tables with zero encoding checks, zero dry-run preview, and zero transaction rollback, leaving half-corrupted tables whenever row 2,412 has a weird date or currency symbol.
- **Production Rule:** Parse uploads through a strict Staging & Dry-Run pipeline: validate UTF-8/headers/types across every row first, show an exact downloadable Error CSV for bad rows, require explicit human confirmation, and commit cleanly inside one idempotent ACID transaction.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build our CSV importer using a two-phase Dry-Run + Atomic Commit flow: normalize UTF-8 BOM and whitespace, validate every row against strict typed schemas (dates, currencies, enums) BEFORE touching live tables, return a downloadable row-level error report, and commit valid batches idempotently inside one transaction.
```

### Architecture / InfoSec Review Question

> What happens if an uploaded corporate spreadsheet crashes at row 2,412, contains Excel formula injection (`=CMD`), or gets uploaded twice by mistake?

### Drop-In `AGENTS.md` Rule

- **S04-12:** Never stream raw CSV rows directly into production tables row by row; validate the entire upload in dry-run staging first, sanitize Excel formula prefixes (`=`, `+`, `-`, `@`), surface downloadable row-level errors, and commit idempotently inside one ACID transaction.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Half-Imported 5,000-Row Pricing CSV That Broke Production

**Sam:** Every internal corporate app eventually gets one request: 'Can we bulk-upload a spreadsheet?' A regional manager drops a five-thousand-row vendor pricing CSV into an AI-built uploader. At row 2,412, a European comma decimal crashes the import.

**Sam:** Worse: the first 2,411 rows ALREADY saved into live Postgres! The manager fixes row 2,412 and uploads the whole file again, creating 2,411 duplicate pricing rows! Why do naive AI CSV importers fail so reliably in real companies?

**Clara:** Because real corporate spreadsheets are NEVER clean like textbook demo files. Every uploaded CSV must pass through a Quarantine Inspection Table BEFORE a single row enters your live vault.

### Act 2: The Six Horrors Hidden Inside Real Corporate Excel Files

**Clara:** Test every CSV uploader against six real corporate horrors before launch. Horror one: ambiguous dates like 04/05/2026 where US means April fifth and Germany means May fourth. Horror two: currency signs, commas, and EU decimal swaps. Horror three: invisible trailing spaces so 'Acme ' fails to match 'Acme'.

**Sam:** Horror four: Excel silently stripping leading zeros off Boston zip codes like 02138 or SKU codes! Horror five: weird UTF-8 Byte Order Marks on column one. And Horror six: blank subtotal rows someone left sitting at the bottom of the Excel sheet by pure habit!

### Act 3: The Two-Phase Safe Importer: Dry-Run Preview Then Atomic Commit

**Clara:** Eliminate half-imported messes permanently with a Two-Phase Importer. Phase one is a Dry-Run Preview: parse and validate ALL five thousand rows in staging without touching production. Show a crisp summary card: '4,992 valid rows ready to upsert, 8 rows failed validation.' Give the user a one-click Download Errors CSV listing exact row numbers and plain-English fix messages.

**Sam:** Then Phase two: once the preview is clean and the human clicks Confirm Import, commit all five thousand rows inside ONE Postgres ACID transaction using idempotent UPSERT keys. If anything fails, zero partial rows remain, and uploading the same file twice creates zero duplicates!

### Act 4: The Hidden Security Risk: CSV Formula Injection on Exports

**Clara:** One InfoSec check almost every builder misses on CSV exports: Formula Injection. Suppose an external vendor types a company name starting with equals, plus, minus, or an at-symbol. Opening that exported CSV inside Excel can execute live spreadsheet formulas on a Finance employee's laptop! Always sanitize exported cells starting with those four characters.

**Sam:** Five lines of export sanitization code that check off a classic InfoSec security review box immediately and protect Finance laptops.

### Act 5: Give Users a Downloadable Template With Sample Rows

**Sam:** And put a Download Sample CSV Template button right above the upload dropzone with exact column headers and two ISO-dated sample rows like 2026-04-05. That single button cuts bad uploads by ninety percent.

**Clara:** Clear templates plus downloadable error CSVs turn self-service bulk uploads from your #1 support ticket into a calm two-minute ritual for every regional team across the entire enterprise.

### Act 6: Your Bulletproof CSV Importer Prompt

**Clara:** Use this prompt on every bulk spreadsheet importer you build. Implement a two-phase Dry-Run plus Atomic Commit CSV pipeline. Strip UTF-8 BOMs and whitespace, and validate every row in staging with a downloadable row-level Error CSV. Commit idempotently via UPSERT inside one ACID transaction, and sanitize formula characters on CSV exports.

**Sam:** Real corporate spreadsheets tamed without a single half-imported mess or duplicate pricing bug. Next in Episode Thirteen, we compare Keyword Search, Vector Embeddings, and Hybrid Search so your AI search bars actually find exact SKU codes AND plain-English concepts.
