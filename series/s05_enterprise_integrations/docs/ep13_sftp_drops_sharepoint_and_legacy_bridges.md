# S05 Ep 13: SFTP Drops, SharePoint & Legacy Enterprise File Bridges

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 3 · Legacy Bridges, iPaaS & Governance)  
> **Mental Model:** The Locked Night-Drop Safe With Sealed Envelopes  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A payroll bank integration polls an SFTP folder every five minutes and reads a half-written CSV while the bank is still uploading it, processing only 110 of 600 employee payroll lines cleanly.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders write naive SFTP polling scripts that read any .csv file immediately (grabbing half-uploaded files), overwrite files in place, skip SSH key authentication, and leave processed files sitting forever to be re-imported tomorrow.
- **Production Rule:** Harden every SFTP and SharePoint file bridge with five rules: SSH keys plus PGP payload encryption for banks/payroll, atomic .tmp-to-.csv rename or .done marker files so half-written files are never read, SHA-256 file hash deduplication, explicit /incoming /processed /failed folder lifecycle, and Graph API delta queries for SharePoint.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our SFTP or SharePoint file bridge: enforce SSH key auth (zero passwords), ensure producers upload to .tmp and atomically rename to .csv (or write a .done manifest with row count and SHA-256 checksum), record processed file hashes in Postgres for idempotency, and move finished files to /processed or /failed archive directories.
```

### Architecture / InfoSec Review Question

> What stops your SFTP worker from reading a payroll CSV halfway through an upload, or accidentally importing yesterday's file a second time?

### Drop-In `AGENTS.md` Rule

- **S05-13:** Never read raw SFTP drops without atomic .tmp-to-.csv renames (or .done checksum manifests), SSH key authentication, SHA-256 file deduplication in Postgres, and explicit /incoming, /processed, and /failed folder isolation.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Half-Uploaded Bank CSV That Paid Only 110 Of 600 Employees

**Sam:** Welcome to Phase Three of Enterprise Integrations! Tech blogs pretend every system on earth has shiny modern REST webhooks. Then you walk into a real Fortune 500 payroll, logistics. Or banking project and the vendor says: 'We drop a flat CSV file into an SFTP server every Tuesday at three AM.'

**Clara:** SFTP and SharePoint still move trillions of dollars worldwide! Here is the number-one trap that burns builders: the bank begins uploading a massive six-hundred-row file at three-oh-zero, taking forty seconds. At three-oh-zero-fifteen, your cron job peeks into slash incoming, sees the CSV already sitting there, reads the first one hundred ten rows. And silently misses the other four hundred ninety!

### Act 2: The Atomic Rename Pattern (.tmp -> .csv) & Done Manifests

**Sam:** How does our Locked Night-Drop Safe prevent a reader from EVER opening a half-written envelope?

**Clara:** Pattern one: Atomic Rename! The sender uploads all bytes into payroll_2026_04.csv.tmp. Your reader strictly ignores every dot-tmp file. Only when the final byte lands safely on disk does the sender rename the file to payroll_2026_04.csv, an instant atomic filesystem operation! Pattern two, when a legacy vendor cannot rename. Require a tiny companion dot-done manifest file uploaded AFTER the CSV carrying exact row count and SHA-256 checksum.

**Sam:** One classic legacy bank trap: UTF-8 versus Windows-1252 encoding and hidden BOM markers! Validate encoding, column headers, and exact row counts inside a dry-run staging table BEFORE importing a single payroll line into Postgres. And fire an immediate Ops alert if a Tuesday drop is missing by four AM!

**Clara:** That missing-file dead-man's switch is pure gold! When a bank forgets to upload Tuesday's file, normal error monitors stay green because zero crashes happened. Alerting 'Expected file not found by 4 AM' catches silent delays immediately.

### Act 3: SSH Keys, PGP Encryption & Folder Lifecycle Isolation

**Sam:** What stops our job from accidentally re-importing Tuesday's payroll file again on Wednesday morning. And how do we keep sensitive bank files encrypted inside the drop box?

**Clara:** First, authenticate SFTP strictly with SSH key pairs and IP allowlists, never plain passwords. Second, for payroll or banking data, encrypt the file contents with PGP so even someone who compromises the SFTP disk sees unreadable ciphertext. Third, compute the file's SHA-256 checksum and save it in a Postgres processed_files UNIQUE table so the exact same file can NEVER double-import. Fourth, move processed files out of slash incoming into slash processed or slash failed.

### Act 4: Bridging Corporate SharePoint & Google Drive Without Fragile Scraping

**Sam:** What about SharePoint and Google Drive, where half of corporate Ops spreadsheets and handbooks actually live? AI scripts love crawling every folder from scratch every hour!

**Clara:** Use Microsoft Graph's official Delta Query API or Google Drive's Changes API paired with a scoped service principal restricted strictly to ONE explicit folder ID! You save a delta token after each run and pull ONLY files added, edited, or deleted since yesterday.

**Clara:** With Microsoft Graph Sites.Selected permissions, IT grants your app access strictly to ONE named SharePoint folder instead of the entire company tenant. InfoSec signs off ten times faster when you ask for Sites.Selected upfront!

### Act 5: Treat File Bridges Like First-Class APIs

**Sam:** Never look down on SFTP or SharePoint bridges! Add dot-tmp atomic renames, SHA-256 deduplication, and clean incoming/processed/failed folders, and legacy file drops run reliably for a decade.

**Clara:** Now comes the biggest architectural fork in enterprise integrations: when should you wire two systems in Workato, Zapier, or n8n versus writing custom code? That is Episode Fourteen!
