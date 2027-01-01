# S15 Ep 10: Capstone Ch 10: Async PDF Intake, Encrypted S3 Vault, 202 Receipts & Dead-Letter Queues

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 2 · Core Data Vault, Security, Async Workers & dbt)  
> **Mental Model:** Express Drop-Off Counter Handing Claim Tickets While The Back Mailroom Scans Packages  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

A 40-page scanned vendor contract takes 28 seconds to virus-scan, OCR, and parse. Clara and Sam build Meridian's stateless async intake pipeline: presigned S3 uploads, instant 202 Accepted receipts, Redis worker queues with exponential backoff, and a clean Dead-Letter Queue for broken files.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Uploading 40MB scanned PDFs straight into the web server process memory, running OCR and LLM extraction inline inside the HTTP POST route, crashing containers and timing out user browsers at 30 seconds.
- **Production Rule:** Stream PDFs directly to tenant-prefixed, KMS-encrypted S3/GCS via short-lived presigned URLs (capped at 50MB + PDF magic-byte check), record a `pending` Postgres row, enqueue a Redis job returning `202 Accepted` in under 200ms, process with bounded retries + exponential backoff, and route corrupted PDFs to a Dead-Letter Queue for manual review.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Implement Meridian Global's stateless Async PDF Intake flow: generate 5-minute presigned S3 upload URLs enforcing 50MB max size and `sub_<id>/` tenant prefix, confirm upload with a `202 Accepted` job ID in Postgres, build an idempotent background worker performing AV scan + text extraction with 3 exponential-backoff retries, and route unreadable files cleanly to a Dead-Letter Queue with Procurement UI status updates.
```

### Architecture / InfoSec Review Question

> What happens if Procurement uploads 50 vendor PDFs simultaneously or submits a password-protected corrupted scan, does the web UI stay fast and isolate bad files cleanly?

### Drop-In `AGENTS.md` Rule

- **S15-10:** Never run file parsing, OCR, or AI calls exceeding 500ms inside synchronous web routes; upload binaries to encrypted Object Storage, return `202 Accepted`, and process via idempotent background queues with backoff and a Dead-Letter Queue.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Inline PDF Parsing Kills Your Web App On Quarter-End Friday

**Clara:** Welcome to Chapter Ten! Imagine twenty Meridian buyers uploading forty-page scanned supplier MSAs on Friday afternoon! Suppose your web server parses PDFs and calls LLMs synchronously inside the HTTP POST route. Every worker thread freezes for thirty seconds, browsers hit ugly `504 Gateway Timeout` walls, and container memory explodes!

**Sam:** Hold this mental model: An Express Package Drop-Off Counter Handing You A Numbered Claim Ticket In Two Seconds While The Back Mailroom X-Rays And Sorts Every Box! Anything slower than five hundred milliseconds ALWAYS belongs in the back mailroom!

### Act 2: Step 1: Direct-To-S3 Presigned Uploads (Keep 50MB Files Out Of App RAM!)

**Sam:** First, keep heavy binary PDF bytes completely out of our stateless FastAPI container RAM! When Procurement picks a contract PDF, our API checks their Okta role and subsidiary scope. It then issues a five-minute presigned upload URL pointing directly to our KMS-encrypted S3 bucket!

**Clara:** The browser streams up to fifty megabytes straight to encrypted Object Storage! Next, the browser confirms completion, and our API checks file size plus real PDF magic bytes. We insert a `pending` row in Postgres storing ONLY the S3 key, enqueue a Redis job, and return HTTP `202 Accepted` in 180 milliseconds!

### Act 3: Step 2: Idempotent Workers With Virus Scan, OCR & Exponential Backoff

**Clara:** Now our Layer-Five background worker picks up that job cleanly! Step One: run an automated antivirus malware scan before opening the file. Step Two: extract page-anchored text keeping exact page numbers (`page_14`) intact for downstream citations! Step Three: compute the file `sha256` hash so re-uploading the exact same contract never creates duplicate work!

**Sam:** If an upstream OCR service hiccups briefly, the worker never gives up immediately and never hammers it every millisecond! It retries three times with clean exponential backoff: five seconds, twenty-five seconds, then two minutes! Every retry also adds small random jitter so fifty queued contracts never slam the OCR provider in one simultaneous burst! That keeps throughput smooth even during quarter-end spikes! No cascading retries, zero melted OCR endpoints!

### Act 4: Step 3: The Dead-Letter Queue (DLQ) & Clean Human Fallback UX

**Sam:** What happens when a supplier emails a password-locked or corrupt scan that fails all three retries? Without a Dead-Letter Queue, that poison job loops forever, burning compute and clogging the queue behind fifty healthy contracts!

**Clara:** After retry three, our worker moves the poison job cleanly into a quarantine Dead-Letter Queue and logs the structured `traceId` without PII. It flips the contract row in Postgres to `needs_manual_review`. Procurement sees a calm amber badge requesting an unlocked copy, while every other contract flows unimpeded!

### Act 5: Live Status Polling & Crash Recovery (Kill Any Worker Mid-Job!)

**Clara:** Test our resilience rule: unplug a running worker container right in the middle of parsing a thirty-page contract! Because the PDF lives durably in S3 and the job stays acknowledged only AFTER completion, another healthy worker picks up the job automatically within thirty seconds with zero lost uploads!

**Sam:** Meanwhile, Procurement watches a crisp live progress chip (`Uploaded -> Scanning -> Ready For Confirm`) without ever refreshing the page! That turns messy forty-page vendor scans into a calm, reliable corporate workflow!

### Act 6: Chapter 10 Locked: 180ms Uploads, Encrypted S3, Backoff & Clean DLQ

**Clara:** Chapter Ten is locked! Our async mailroom keeps uploads under 200 milliseconds, streams binaries straight to encrypted S3, and isolates corrupt PDFs inside a clean Dead-Letter Queue! Next up in Chapter Eleven: wiring Meridian's nightly NetSuite invoice sync, `Idempotency-Key` locks, deterministic variance math, and bank-swap hard holds!

**Sam:** Grab our presigned S3 upload flow and Redis DLQ worker pattern inside the Chapter Ten study guide! See you in Chapter Eleven!
