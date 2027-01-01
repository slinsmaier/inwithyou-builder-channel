# S16 Ep 16: Field Clinic 16: Integrating 1990s Mainframes, SFTP CSV Drops & Legacy ERPs Safely

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 3 · Data, Integration & Legacy ERP Clinics)  
> **Mental Model:** Modern Airport Shuttle Bus Loading Cleanly From A Historic Train Station Platform  
> **Target Runtime:** ~4.3 min

---

## 1. The Workplace Incident

Real enterprises do not run purely on sleek GraphQL APIs! Half of manufacturing, banking, and logistics still runs on old SAP, Oracle, or AS/400 boxes dropping nightly SFTP CSV files. Clara and Sam teach the safe 4-Layer Air-Gap Adapter pattern.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Giving an AI app direct ODBC read/write access straight onto a fragile 25-year-old legacy ERP database or trusting raw SFTP CSV files without schema checks.
- **Production Rule:** Wrap every legacy ERP behind a 4-Layer Air-Gap Adapter: (1) Land raw immutable nightly SFTP/CSV drops into encrypted S3 Bronze with SHA-256 hashes, (2) Validate headers, row counts, and encodings via strict schema contracts before parsing, (3) Upsert idempotently into modern Postgres, and (4) Keep outbound writes strictly as reviewed batch files or staging queues.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design a safe SFTP/CSV ingestion adapter (`adapters/legacy_sftp.py`) for a 1990s ERP lacking REST APIs: archive every raw file untouched to encrypted S3 Bronze with SHA-256 dedup, enforce strict header/encoding/row-count validation failing cleanly to quarantine on bad drops, and upsert idempotently into Postgres.
```

### Architecture / InfoSec Review Question

> Does our modern app ever open direct live queries against the legacy ERP production database, or is it cleanly decoupled via encrypted batch files with strict validation?

### Drop-In `AGENTS.md` Rule

- **S16-16:** Never couple modern web or AI apps directly to fragile legacy ERP databases; decouple via encrypted Bronze S3 file landing, SHA-256 deduplication, strict schema quarantine gates, and idempotent Postgres upserts.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Reality Check: Your Best Enterprise Opportunity Runs On A 1998 SFTP Drop!

**Clara:** Welcome to Clinic Sixteen! Silicon Valley tutorials assume every corporate tool offers sleek JSON webhooks! In real manufacturing, logistics, and finance, your highest-value data often sits inside a 1998 ERP or mainframe with ZERO APIs. Dropping one nightly CSV onto an SFTP server at two AM! Do NOT walk away!

**Sam:** Hold this mental model: A Modern Electric Airport Shuttle Loading Passengers Cleanly From A Historic Train Platform! You NEVER touch the century-old locomotive engine; you build a clean, cushioned transfer dock right beside it!

### Act 2: Rule Zero: Never Run Direct Live Queries Or AI Agents Against Legacy Production DBs!

**Sam:** Rule Zero earns instant love from veteran ERP admins! NEVER beg for direct live SQL credentials into a fragile twenty-five-year-old production database! One heavy search query from your new app could stall factory floor shipping labels nationwide! Instead, consume their existing scheduled SFTP export cleanly!

**Clara:** Scheduled nightly SFTP files have zero API rate limits, zero risk of locking ERP screens. Run reliably for decades once you wrap them in four clean intake guards!

### Act 3: The 4-Step Legacy SFTP Guard (Land Raw -> Hash Dedupe -> Validate -> Upsert)

**Clara:** Wire four rock-solid ingestion steps inside your thin adapter! Step One: copy the raw untouched CSV straight into encrypted S3 Bronze so you can always replay history! Step Two: hash the file (`sha256`) so an accidental double-drop from the mainframe never loads twice! Step Three: check exact column headers, character encoding. Minimum row count, if the mainframe dropped an empty zero-byte file, park it in quarantine and alert ops instead of wiping active tables!

**Sam:** Step Four: upsert cleanly into your modern Postgres ledger keyed by the ERP's stable `external_id` inside one ACID transaction! Now your modern React UI, `FORCE RLS`, and AI agents run blazingly fast on top of clean Postgres!

### Act 4: Watch Out For The 3 Classic Legacy File Traps (Windows Encoding, Truncated Drops & Dates)

**Sam:** Guard against three classic mainframe quirks on Day One! Quirk One: old European exports often use Windows `Latin-1` encoding instead of `UTF-8`, mangling German umlauts unless decoded explicitly! Quirk Two: reading a giant file WHILE the ERP is still uploading it! Always wait for a tiny companion `. DONE` sentinel file! Quirk Three: lock exact date formats (`YYYY-MM-DD`) so European day-month dates never flip silently!

**Clara:** Need to send data BACK into the old ERP? Export a cleanly validated, human-approved batch staging file following their exact spec, NEVER write blind SQL straight into core tables! Always prepare for the nastiest surprise with 1990s mainframe and ERP SFTP drops: silent empty files and half-written mid-transfer uploads. If your importer runs at 2:00 AM while the legacy ERP is only forty percent done writing the nightly CSV. Naive code ingests half your invoices and silently corrupts daily totals. Require the ERP team to drop a tiny zero-byte `. DONE` sentinel file right after the main CSV upload completes.

### Act 5: Bonus Win: When The Company Eventually Replaces That Old ERP, Only 1 Adapter Changes!

**Clara:** Two years later, when your company finally upgrades that 1998 box to a modern cloud ERP, your UI, Postgres ledger, `dbt` marts. AI agents stay 100 percent untouched! You swap ONE tiny isolated adapter file! Add one simple Row-Count Circuit Breaker right inside your ingestion worker. Compare tonight's parsed row count against the trailing seven-day median. If tonight's file suddenly drops by more than thirty percent or arrives with zero rows, abort the database commit cleanly, keep yesterday's data intact. Fire one clear Slack alert to Operations.

**Sam:** Speaking of 1990s survivors: what if your company's real 'database' is a forty-tab shared Excel monster nobody dares breathe near? Let us migrate it safely in Clinic Seventeen!

### Act 6: Clinic 16 Prescribed: Air-Gap To S3 Bronze, Wait For .DONE & Upsert Cleanly!

**Clara:** Clinic Sixteen prescription locked! Build a clean shuttle dock: archive raw drops to S3 Bronze, validate encodings and `. DONE` flags, quarantine bad files, and upsert cleanly! Next up in Clinic Seventeen: migrating a 40-tab Excel monster into Postgres!

**Sam:** Grab our Legacy SFTP Ingestion Guard template inside the Clinic Sixteen study guide! See you in Clinic Seventeen!
