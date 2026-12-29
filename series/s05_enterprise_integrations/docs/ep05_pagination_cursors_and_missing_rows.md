# S05 Ep 05: Pagination, Cursor Tokens & Why Page 2 Drops Records

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 1 · Postal Protocols & Auth Contracts)  
> **Mental Model:** Counting A Moving Parade vs. Following A Bookmark Ribbon  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A customer-success sync pulls 'all active accounts' from Salesforce and stops silently at 100 rows because the AI forgot pagination; after adding page=2 OFFSET loops, 14 accounts vanish mid-sync while sales reps create new accounts.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI-generated integration scripts either forget pagination entirely (silently truncating at the vendor's default 100-row page cap) or loop with OFFSET page numbers that skip or duplicate live records when new rows arrive mid-sync.
- **Production Rule:** Always follow vendor next_cursor / keyset pagination tokens until null, persist an incremental updated_at high-water mark with a small safety overlap window, and upsert idempotently by external vendor ID.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Inspect our API sync reader: confirm it loops through all pages using the vendor's cursor token (not hardcoded single-page reads or shifting OFFSET numbers), confirm it saves an incremental updated_at checkpoint with a 5-minute overlap window, and verify target writes use idempotent UPSERT on external_id.
```

### Architecture / InfoSec Review Question

> If our CRM grows from 90 accounts to 4,500 accounts and sales reps add records while your sync runs, prove your pipeline neither truncates nor skips rows.

### Drop-In `AGENTS.md` Rule

- **S05-05:** Never assume one API GET returns all records or rely on shifting OFFSET page loops on live feeds; loop vendor cursor tokens to exhaustion, track incremental updated_at watermarks with overlap, and upsert idempotently.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Demo Worked On 60 Accounts: Then Silently Chopped At 100

**Sam:** Here is the sneakiest bug in all of enterprise software integration. On staging, our sandbox CRM held sixty fake accounts. Our AI script ran GET slash accounts, synced all sixty cleanly, and everyone celebrated! Two months after launch, Customer Success noticed our dashboard ONLY showed one hundred accounts out of two thousand four hundred!

**Clara:** Almost every enterprise API refuses to dump fifty thousand rows into one giant JSON file. Instead, vendors cap each reply at fifty, one hundred, or two hundred records and quietly attach a tiny pointer telling you how to ask for the next bundle. If your script ignores that pointer, it returns HTTP 200 OK while silently throwing away ninety-five percent of your company's customers!

### Act 2: Why Naive OFFSET Page Loops Drop & Duplicate Live Rows

**Sam:** Okay, so suppose I ask my AI agent to fix pagination. And it writes a loop asking for page 1, page 2, page 3 using OFFSET 0, OFFSET 100, OFFSET 200. Why did fourteen accounts STILL vanish or duplicate during our noon sync?

**Clara:** Picture counting floats in a moving parade sorted newest-first! You write down floats one through one hundred. While you turn your page, five brand-new accounts march onto the front of the parade. Now old float ninety-six gets pushed down to slot one hundred one! When you request OFFSET 100, you double-count five floats, and if someone deletes three floats ahead, three live accounts slide backward into page one and vanish completely!

**Sam:** Whereas a Cursor Token, sometimes called next_page_token or starting_after, acts as a physical bookmark ribbon pinned straight onto the exact last record ID you read! Even if fifty new rows arrive ahead, the API resumes right after your bookmark with zero skipped rows.

### Act 3: Incremental High-Water Marks: Stop Re-Pulling 50,000 Rows Every Hour

**Clara:** Once cursor looping works, add one upgrade that cuts API load by ninety-eight percent: an incremental updated_at high-water mark. Instead of re-downloading all fifty thousand historical invoices every hour. Store the timestamp of the last successful sync in Postgres and ask the vendor ONLY for rows where updated_at is greater than your bookmark!

**Sam:** Wait: what if two servers disagree by thirty seconds on clock time, or a database write committed right at twelve noon shows up ten seconds later?

**Clara:** Brilliant catch! Always subtract a five-minute safety overlap window from your saved watermark. And write every pulled row into your database using an idempotent UPSERT keyed on the vendor's external_id. Re-reading a tiny five-minute overlap costs pennies, guarantees zero missed edge edits, and UPSERT guarantees zero duplicate rows!

### Act 4: AI Default Trap vs. Production Cursor Sync

**Sam:** And here is a dead-simple QA test any builder can run before launch: set page_size to two in your automated test against five mock accounts! If your sync only saves two accounts instead of five, your cursor loop is broken!

**Clara:** Testing with a tiny page size of two against five mock rows exposes broken pagination in one second without ever needing to seed ten thousand test accounts.

**Clara:** Add one tiny defensive safety guard inside your cursor loop: track a max_pages ceiling and check that next_cursor actually changed from the previous page. Once in a blue moon a buggy vendor API repeats the same cursor forever, and that two-line guard saves you from an infinite billing loop!

### Act 5: Follow Every Ribbon Until Null

**Sam:** Follow the cursor ribbon all the way until next_cursor returns null, keep a five-minute watermark overlap, and upsert by external vendor ID.

**Clara:** Now we know how to pull records cleanly. Should we keep knocking on the vendor's door every minute, or ask them to ring our doorbell? Next in Episode Six: Webhooks vs. Polling!
