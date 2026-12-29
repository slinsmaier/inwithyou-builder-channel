# S08 Ep 03: Blueprint 03: External Supplier & Vendor Onboarding Portal

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Finance & Operations Blueprints)  
> **Mental Model:** The Sealed Embassy Vault With Dual-Key Bank Counters  
> **Target Runtime:** ~14.8 min

---

## 1. The Workplace Incident

Procurement and Accounts Payable onboard 600 external suppliers a year over scattered email threads carrying W-9 tax forms, insurance certificates, and bank wire instructions, inviting business email compromise fraud and audit failures. Clara and Sam design a zero-leak, multi-tenant external supplier portal with Postgres FORCE RLS, dual auth boundaries, private S3 malware scanning, signed sanctions webhooks, maker-checker bank verification, and automated cross-vendor security CI tests.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders scaffold an external vendor portal with public open signup, manual WHERE vendor_id filters on a superuser DB role, public S3 links for W-9 tax PDFs, and single-click bank account updates vulnerable to wire fraud.
- **Production Rule:** Architect external supplier portals as Tier 3 multi-tenant systems: invite-only supplier auth with MFA separated from corporate Okta SSO, Postgres ENABLE plus FORCE ROW LEVEL SECURITY under a NOBYPASSRLS role with PgBouncer SET LOCAL, private S3 UUID vaults with malware scanning and 60-second presigned URLs, async HMAC-verified OFAC screening webhooks, maker-checker bank change approvals, and automated two-vendor CI leak tests.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold Slice 1 of our External Vendor Onboarding Portal strictly from SPEC.md: six normalized Postgres tables with ON DELETE RESTRICT, ENABLE and FORCE ROW LEVEL SECURITY via a NOBYPASSRLS app role using transaction-scoped SET LOCAL app.vendor_id, separate internal Okta SSO and external invite-only MFA auth boundaries, private S3 UUID document keys, and a CI test verifying Vendor A gets zero rows or URLs from Vendor B.
```

### Architecture / InfoSec Review Question

> Prove that an attacker logged in as Supplier A cannot read Supplier B's W-9 tax ID, hijack a bank wire destination unilaterally, or upload malware into Accounts Payable.

### Drop-In `AGENTS.md` Rule

- **S08-03:** Treat every external supplier portal as Tier 3 multi-tenant: enforce Postgres FORCE RLS with NOBYPASSRLS and SET LOCAL, separate external invite-only auth from internal SSO, quarantine uploads in private S3 with malware scanning, verify webhook HMAC signatures, enforce maker-checker bank approvals, and gate CI on cross-tenant zero-leak tests.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Replacing 600 Risky Supplier Email Threads

**Clara:** Welcome to Episode Three of Build It Right. In Episodes One and Two we built internal apps strictly for company employees. Today we cross the firewall into the highest-stakes category corporate builders tackle: an External Supplier and Vendor Onboarding Portal.

**Sam:** Procurement and Accounts Payable onboard six hundred new external vendors every single year, from marketing agencies to warehouse contractors. Right now, the whole process runs through messy email threads carrying W-9 tax forms, Certificates of Insurance, SOC2 reports, and PDF bank wire letters.

**Sam:** Last year a neighboring company lost three hundred thousand dollars when a fraudster spoofed a vendor email and swapped bank routing numbers mid-thread. Plus our own auditors flagged us because AP clerks had no clean trail of who verified which supplier.

**Clara:** Moving sensitive tax forms and bank letters out of open email into a hardened portal is a huge security upgrade, IF we design it cleanly. Picture a Sealed Embassy Vault with Dual-Key Bank Counters. Every outside supplier sits inside their own private glass booth, zero files cross booths, and changing a bank account always requires two separate human keys.

**Sam:** Because external competitors log in side by side and bank details touch real cash, InfoSec classifies this as Tier Three External Multi-Tenant. Let us design all eight layers before touching our AI IDE.

### Act 2: Layer 1: The One-Page SPEC.md & Hard Out-of-Scope Fence

**Clara:** Layer one is our V1 scope fence. In Version One, Procurement sends an invite-only onboarding link to an approved supplier contact. That supplier completes company details, uploads W-9, insurance, and bank verification documents, passes automated sanctions checks. And moves through two internal approval stages before exporting to our ERP.

**Sam:** And look at what stays strictly OUT of scope for Version One. First: NO public self-registration signup page! Random strangers on the internet should never create vendor accounts. Second: NO executing bank ACH wires directly from our app. NetSuite still initiates every real payment.

**Clara:** Third: leave recurring invoice dispute chat and purchase order bidding out of Version One. Nail secure supplier onboarding and bank-change governance first, prove zero leaks at Security Review, and expand cleanly in Version Two.

### Act 3: Layer 2: Six Normalized Postgres Tables With Audit Retention

**Sam:** Layer two: our database ledger. AI tools often stuff an entire vendor's contacts, tax IDs, bank fields, and three document URLs into one giant flat table. That falls apart the minute a vendor renews an expired insurance certificate next year!

**Clara:** We lock six crisp Postgres tables from day one. Table one: vendors holding company legal name, country, status, and archived_at. Table two: vendor_users mapping invited external emails to one vendor_id. Table three: onboarding_submissions tracking lifecycle state from invited to screening to approved.

**Sam:** Table four: vendor_documents storing document type like W9 or COI, encrypted S3 object key, malware scan status. And insurance expiration date so Ops gets automatic thirty-day renewal alerts. Table five: bank_change_requests keeping bank details versioned separately from routine profile edits.

**Clara:** And Table six: audit_events, an append-only ledger recording every invite, upload, bank callback, and approval with actor ID, role, IP hash, and UTC timestamp. Every single foreign key uses ON DELETE RESTRICT. Never cascade-delete an inactive vendor when tax auditors have a seven-year lookback window!

### Act 4: Layer 3: Postgres FORCE RLS & PgBouncer Transaction Isolation

**Sam:** Layer three is where external multi-tenant apps live or die in ARB review. Suppose we have sixty API routes. Relying on developers or AI agents to remember WHERE vendor_id equals session.vendor_id on every single SQL query is a ticking time bomb.

**Clara:** We push the tenant wall straight down into Postgres itself using four mandatory steps. Step one: put vendor_id NOT NULL on every vendor-owned table. Step two: run BOTH ENABLE ROW LEVEL SECURITY and FORCE ROW LEVEL SECURITY on all of them so even the table owner cannot accidentally bypass the lock.

**Sam:** Step three: connect the application using a dedicated least-privilege database user marked NOBYPASSRLS, never the superuser postgres role. Step four: inside every request transaction, set the tenant variable with SET LOCAL app.current_vendor_id, never session-wide SET!

**Clara:** Think about what happens under connection pooling with PgBouncer. If you use session-level SET. Request One from Cedar LLC leaves its vendor ID sitting on that pooled socket when Request Two from Oak Corp borrows the exact same socket! SET LOCAL resets automatically at COMMIT or ROLLBACK, keeping every booth hermetically sealed.

**Sam:** Wait: how do internal Accounts Payable and Procurement staff view all six hundred vendors to review applications?

**Clara:** Internal staff authenticate through a completely separate corporate Okta OIDC path and use a dedicated internal_reviewer database policy scoped strictly to verified corporate roles. External login code can NEVER invoke the internal database role.

### Act 5: Layer 4: Dual Auth Boundaries (External Invite MFA vs. Corporate SSO)

**Sam:** Layer four: login and session security. External vendors obviously do not have company Okta accounts. When builders mention external users, AI tools immediately generate a custom users table with email, bcrypt password, and a thirty-day token in localStorage!

**Clara:** Build two totally separate auth doors so internal and external sessions never mix. Door one, at slash internal, uses corporate Okta OIDC SSO with instant SCIM offboarding. Door two, at slash supplier, uses invite-only email magic links paired with mandatory time-based MFA or a managed B2B identity provider.

**Sam:** Both doors store sessions exclusively in HttpOnly, Secure, SameSite Strict cookies, never localStorage. Supplier invite links expire in forty-eight hours and burn after one single click. Active supplier sessions time out after thirty minutes of idle inactivity.

**Clara:** And wrap the supplier login and magic-link endpoints in strict Redis rate limits per IP and per email address. Plus generic 'If an invite exists, check your inbox' responses so attackers cannot harvest valid supplier email addresses.

### Act 6: Layer 5: Private S3 Document Vault, Malware Scanning & Presigned URLs

**Sam:** Layer five: binary file uploads. Suppliers upload W-9 tax forms carrying federal EINs or SSNs, plus PDF bank letters and insurance certificates. Where do those PDFs live, and how do we stop an attacker from uploading an infected PDF directly to our Accounts Payable clerks?

**Clara:** Never store binary files in Postgres or container disk, and NEVER mark an S3 bucket public. Step one: our backend validates file MIME type and a ten-megabyte size cap. Then mints a short-lived presigned S3 PUT URL pointing into a private quarantine bucket under a random UUID key prefixed with the vendor ID.

**Sam:** Step two: the browser uploads straight to quarantine S3 encrypted with KMS keys. Step three: an S3 event triggers a background worker running antivirus and PDF structure validation. Until that worker marks scan_status as clean and moves the object to the clean private vault, AP clerks CANNOT open it.

**Clara:** Step four: when an authorized AP clerk clicks View W-9, our server verifies their role, logs an immutable audit_event. And returns a sixty-second single-use presigned GET URL with Cache-Control private, no-store. Even if someone copies that link into Slack, it dies in one minute.

### Act 7: Layer 6: Async OFAC Sanctions & Tax ID Verification Webhooks

**Sam:** Layer six: compliance screening. Before Finance pays any new vendor, Legal requires an OFAC sanctions watchlist screen and an IRS TIN match. Those third-party compliance APIs sometimes take fifteen seconds or answer asynchronously via webhook ten minutes later.

**Clara:** Never hold a browser HTTP request open waiting on an external screening vendor. When a supplier clicks Submit, we save their submission in Postgres, enqueue a background screening job, and return HTTP 202 Accepted immediately showing 'Verification in progress'.

**Sam:** And when the screening vendor posts the result back to our webhook endpoint, we enforce three mandatory locks! Lock one: verify the raw request body against the vendor's HMAC cryptographic signature using constant-time comparison. Unsigned JSON gets an instant 401.

**Clara:** Lock two: reject webhook timestamps older than five minutes to block replay attacks. Lock three: insert the vendor's unique event_id into a Postgres table with a UNIQUE constraint. If the screening vendor retries the same webhook three times, our handler processes it once and safely acknowledges the duplicates.

### Act 8: Layer 7: Dual-Control Bank Verification & Anti-BEC Guard

**Clara:** Layer seven is the control Finance loves most: stopping Business Email Compromise wire fraud. Suppose an attacker compromises a real supplier's email inbox, logs into our portal. And submits a brand-new bank routing number right before a two-hundred-thousand-dollar invoice pays.

**Sam:** We enforce strict maker-checker separation in BOTH workflow and database constraints. First, a bank change NEVER overwrites active bank details automatically. It opens a pending row in bank_change_requests and triggers an automatic alert email to the supplier's original verified billing contact.

**Clara:** Second, an AP Clerk must call a previously verified phone number on file, NOT the phone number printed on the new PDF, and record the callback verification code. Third, a separate Finance Controller must sign the final approval. Our Postgres CHECK constraint literally enforces verifier_user_id IS DISTINCT FROM approver_user_id!

**Sam:** Imagine showing an external SOX auditor a database CHECK constraint proving no single employee can ever self-approve a vendor bank change, even if a UI bug appeared! And remember, raw account numbers stay encrypted at rest and masked to the last four digits across every screen.

### Act 9: Layer 8: Automated Two-Vendor Zero-Leak CI Security Suite

**Sam:** Layer eight: proving our walls actually hold before we ever invite real suppliers. How do we make sure an AI agent refactoring a route next month never accidentally breaks tenant isolation or maker-checker rules?

**Clara:** Every pull request runs an automated two-vendor security test suite against a real test Postgres instance. It seeds two competing suppliers: Cedar LLC and Oak Corp, each with a W-9 record and pending bank request.

**Sam:** Test one: logged in as Cedar LLC, request Oak Corp's vendor ID and document ID directly; assert zero rows and 403 or 404. Test two: request an unscanned quarantined document; assert 403. Test three: send an unsigned OFAC webhook; assert 401. Test four: attempt to verify and approve the same bank change with one internal user; assert database constraint rejection.

**Clara:** When you walk into InfoSec Review with a green CI build proving those four cross-vendor and anti-fraud tests ran against real Postgres FORCE RLS. The review conversation shifts from weeks of skepticism to rapid sign-off.

### Act 10: The 4-Slice Build Plan & Exact Day-0 Build Prompt

**Sam:** Let us sequence the exact four vertical build slices so we ship predictably without AI context overload.

**Clara:** Slice one is the tenant foundation: six normalized Postgres tables, ENABLE and FORCE RLS under our NOBYPASSRLS user, SET LOCAL transaction middleware. And the two-vendor zero-leak CI test running green on day one. Slice two adds our separate Okta internal and invite-only MFA supplier auth doors.

**Sam:** Slice three builds the private S3 quarantine upload flow, antivirus worker, and sixty-second presigned viewer. Slice four wires async OFAC screening webhooks, maker-checker bank verification with distinct-actor SQL constraints, and the ERP CSV or API export.

**Clara:** Grab the complete Day-Zero prompt, RLS SQL starter, and InfoSec checklist right inside the companion Markdown guide for Episode Three. Seal the glass booths at the database layer first, require two keys for bank changes, and you can build external corporate portals safely. See you in Blueprint Four!
