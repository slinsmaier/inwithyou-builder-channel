# S16 Ep 20: Field Clinic 20: Why Bulk CSV Uploads Corrupt Databases (Dry-Run + Atomic Import)

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 3 · Data, Integration & Legacy ERP Clinics)  
> **Mental Model:** Customs Cargo Manifest Pre-Inspection Rejecting Bad Pallets BEFORE Opening The Warehouse Gate  
> **Target Runtime:** ~4.4 min

---

## 1. The Workplace Incident

Every Operations team asks for 'Bulk CSV Upload!' Naive importers commit rows 1 through 411, crash on a malformed date at row 412, and when the user clicks Upload again, duplicate 411 rows! Clara and Sam prescribe the bulletproof Dry-Run + Atomic Commit importer.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Looping through uploaded CSV rows calling individual `INSERT` statements with zero upfront validation so row 412 crashes halfway and leaves 411 partial rows ready to duplicate on retry.
- **Production Rule:** Build every corporate CSV importer as a 2-Phase State Machine: Phase 1 (Dry-Run Validate) checks every single row upfront against strict typed schemas, returns a downloadable error CSV showing exact row/column fixes with ZERO DB writes; Phase 2 (Atomic Commit) inserts/upserts all validated rows inside ONE Postgres `BEGIN/COMMIT` transaction with an `import_batch_id` for clean undo.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build a bulletproof 2-phase Bulk CSV Importer (`api/csv_import.py`): Phase 1 runs a strict Dry-Run validating headers, types, currencies, and foreign keys across ALL rows (returning row-numbered error feedback with zero DB writes); Phase 2 commits atomically inside one Postgres transaction tagged with an `import_batch_id` and `Idempotency-Key`.
```

### Architecture / InfoSec Review Question

> If an Operations user uploads a 2,000-row CSV with a broken date on row 1,400 and retries twice, what guarantees zero partial imports and zero duplicated records?

### Drop-In `AGENTS.md` Rule

- **S16-20:** Implement all bulk CSV uploads as 2-phase Dry-Run Preview + Single-Transaction Atomic Commit with `import_batch_id` tracking and formula-injection CSV sanitization.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Classic Row-412 Meltdown Every Operations Team Has Suffered

**Clara:** Welcome to Clinic Twenty! Every single internal app eventually gets the same request: 'Can Ops bulk-upload a two-thousand-row CSV? ' Watch what happens when an AI builds a naive CSV loop! It inserts rows one through four hundred eleven, crashes on a stray dollar sign in row four hundred twelve. Shows 'Upload Failed! ' Ops fixes row 412, clicks Upload again, and silently duplicates 411 records!

**Sam:** Hold this mental model: A Customs Inspector Checking EVERY Line Of The Cargo Manifest BEFORE Opening The Warehouse Gate! Never unload half a truck onto your clean database floor!

### Act 2: Phase 1: Zero-Write Dry-Run Validation & Downloadable Row-Error Report

**Sam:** Split every bulk importer cleanly into TWO explicit phases! Phase One, Dry-Run Preview: read ALL two thousand rows in memory or a temporary staging table and validate EVERY column, exact headers, valid currencies, existing vendor IDs. Duplicate keys, with ZERO writes to live tables!

**Clara:** Watch the UX detail that makes Ops cheer! NEVER stop at the first bad row! Collect EVERY error across all two thousand rows and offer a one-click 'Download Error Report CSV' stating cleanly: 'Row 412: Invalid date format. Row 1,098: Unknown currency GBP! ' Ops fixes all seven typos in one shot instead of uploading seven frustrating times!

### Act 3: Phase 2: All-Or-Nothing Atomic Transaction + `import_batch_id` Undo Handle

**Clara:** Once Dry-Run hits zero errors and Ops sees a clear summary ('Ready to create 1,850 rows and update 150 rows. Confirm? '), Phase Two fires inside ONE Postgres `BEGIN/COMMIT` transaction guarded by an `Idempotency-Key`! Either ALL two thousand rows commit cleanly together or ZERO rows change!

**Sam:** Bonus superpower: stamp every inserted row with `import_batch_id`! If Ops later realizes they uploaded last month's file by mistake, ONE clean archive query reverts that exact batch cleanly without touching a single unrelated record! Always add one automated edge-case unit test for every ugly real-world CSV quirk finance teams hit in production. Trailing spaces in currency columns, UTF-8 BOM invisible characters from Excel exports, European decimal commas, and blank footer summary rows. Handling those four tiny formatting traps automatically turns a brittle script into an importer operations trusts on month-end close.

### Act 4: Hidden Security Guard: CSV Formula Injection & Async Large-File Limits!

**Sam:** InfoSec loves checking one sneaky CSV trap: Formula Injection! If an untrusted supplier puts `=CMD|` or `=HYPERLINK(... )` inside a vendor name cell and Finance later exports to Excel, Excel executes that formula! Sanitize leading `=`, `+`, `-`, and `@` characters on export cleanly!

**Clara:** And cap synchronous web CSV imports at roughly two thousand rows! Anything larger streams to S3 and runs asynchronously via our Redis worker returning `202 Accepted`! Pay special attention to one subtle enterprise security trap inside CSV exporters and importers: Spreadsheet Formula Injection. If a malicious or careless external vendor puts a cell starting with `=`, `+`, `-`, or `@` inside a vendor name column. Excel executes it as a live macro formula the moment Finance opens an exported report. Strip or escape leading formula characters strictly on both ingestion and export.

### Act 5: Result: Operations Imports Thousands Of Records Calmly With Zero Panic

**Clara:** Dry-run preview, explicit human confirmation, single atomic commit with `batch_id`, and formula sanitization turn the scariest Operations button into a calm everyday joy! Also give every successful bulk import a visible Undo Batch button available for the first twenty-four hours to authorized admins. Because every inserted row carries an immutable `import_batch_id`. Reversing an accidental duplicate upload takes one clean transactional rollback instead of an agonizing Friday evening writing manual `DELETE` queries by hand.

**Sam:** Next up in Clinic Twenty-One, closing Block Three: exact numeric break-even rules telling you when to use Zapier, Workato, or n8n versus writing real Python code!

### Act 6: Clinic 20 Prescribed: Dry-Run Preview, Atomic Commit & Batch IDs!

**Clara:** Clinic Twenty prescription locked! Inspect the entire cargo manifest dry-run first, commit atomically with a batch ID, and sanitize exported cells! See you in Clinic Twenty-One!

**Sam:** Grab our 2-Phase CSV Importer spec inside the Clinic Twenty study guide! See you in Clinic Twenty-One!
