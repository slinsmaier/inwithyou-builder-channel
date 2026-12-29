# S03 Ep 05: The Cheapest Data to Protect Is Data You Never Store

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 1 · Data Passports & Classification)  
> **Mental Model:** Empty Customs Warehouse vs. Hoarder Attic  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Recruiting Operations tool keeps every rejected candidate's full resume PDF and interview notes forever with zero expiration rule. Three years later, a European privacy audit flags twelve thousand stale applicant profiles stored past the legal retention window, resulting in a painful manual purge.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders collect extra form fields 'might be nice later' and keep uploaded files and personal rows forever with zero retention schedule, turning small internal apps into permanent breach and GDPR liabilities.
- **Production Rule:** Collect strictly the minimum fields required for the workflow, separate long-term financial audit ledgers from short-lived personal uploads, and wire automated retention expiration (TTL) from day one.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Review every table and file bucket in our app. Flag any collected field not strictly needed by core workflows, assign an explicit retention window to every table (e.g., 90 days vs. 7 years for finance), and write a scheduled cleanup job for expired records.
```

### Architecture / InfoSec Review Question

> Why are you storing each personal field, how long are you legally required to keep it, and what automated job purges or anonymizes it once that clock expires?

### Drop-In `AGENTS.md` Rule

- **S03-05:** Document an explicit purpose and retention window for every table and file bucket in SPEC.md; implement automated expiration or anonymization for temporary personal data while keeping financial audit rows intact.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Three-Year Attic of Twelve Thousand Resumes

**Sam:** A Recruiting Ops team built an internal interview scheduler that saved every candidate's full PDF resume, phone number, and feedback score. Nobody ever thought about deleting old records because cloud storage costs pennies.

**Sam:** Three years later, a European privacy audit checked the bucket and found twelve thousand rejected candidate profiles sitting well past the six-month legal retention cap. Cheap storage turned into an expensive legal scramble.

**Clara:** Data is not free gold sitting in a vault. Every personal row you keep longer than necessary is an unexploded liability waiting for an audit or a breach.

### Act 2: Empty Customs Warehouse vs. Hoarder Attic

**Clara:** At a well-run Airport Customs warehouse, nobody keeps unclaimed suitcases stacked to the ceiling for a decade just in case. Every crate enters with a stamped reason and a stamped departure date.

**Sam:** When we ask an AI to build an intake form, it loves adding bonus fields. It tosses in phone numbers, birth dates, and street addresses just to look thorough.

**Clara:** Be ruthless before prompt one. If your internal workflow only needs a corporate email and department code, delete phone, address, and birthday from the form and database. A hacker can never steal a column you never collected.

### Act 3: Know the Two Opposite Clocks: Keep vs. Expire

**Sam:** Hold on! In Series One you told us Finance needs seven-year retention on expense approvals. Now Privacy says delete personal data quickly. How do both rules live inside the same app?

**Clara:** Brilliant question. You separate them cleanly by table. Keep lean financial ledger rows for seven years as tax law requires. At the same time, set short ninety-day or six-month expiration clocks on temporary uploads, debug logs, and rejected applicant files.

**Clara:** Even better: for analytics reports, you can anonymize old rows after one year, stripping names and emails while keeping aggregate counts and dollar totals intact forever.

### Act 4: Automate Expiration, Never Promise Manual Cleanup

**Sam:** Every time a team tells Legal, 'we will put a quarterly calendar reminder to delete old files by hand', we all know that reminder gets snoozed until 2029.

**Clara:** Wire expiration into infrastructure on day one. For Object Storage buckets like S3 or R2, turn on a built-in Lifecycle Rule that auto-deletes temporary uploads after ninety days. For database tables, add one tiny nightly cleanup job tied to your retention column.

**Clara:** Automated retention has a quiet engineering bonus too: smaller tables mean faster search indexes, faster backups, and lower cloud bills every single month.

**Sam:** Lower legal risk AND a faster, cheaper database. That is one of the best trade-offs in software.

### Act 5: The Three-Column Retention Table Privacy Officers Love

**Clara:** Put a simple three-column retention table at the bottom of SPEC.md: every table or file bucket, why it exists, and its exact expiration clock plus the automated job enforcing it.

**Sam:** Data Privacy Officers almost never see a non-technical builder show up with an automated retention table already wired. That single table cuts weeks off a Privacy Impact Assessment.

**Clara:** Put a real human owner email next to each retention clock so Compliance always knows who owns that table if legal rules ever shift.

### Act 6: Your Minimization & Retention Prompt

**Clara:** Run this check before launching any app holding personal records. Audit every database column and file bucket, flag any unneeded personal fields we can cut, write our three-column retention table, and wire automated lifecycle expiration.

**Sam:** That wraps Phase One: Data Passports and Classification. Next in Episode Six, we enter Phase Two on Identity, Access, and Secrets, starting with designing clean least-privilege role matrices.
