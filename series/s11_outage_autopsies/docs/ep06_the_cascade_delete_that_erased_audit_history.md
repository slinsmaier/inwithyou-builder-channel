# S11 Ep 06: The ON DELETE CASCADE Click That Vaporized 5 Years of SOX Audit History

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Data Loss, Soft Deletes & Backup Drills)  
> **Mental Model:** NTSB Black-Box Investigation of a Building Demolition Charge Wired to One Light Switch  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

Three weeks before an annual Big-4 SOX audit, an IT admin deletes a former regional sales VP's user profile from an internal Deal Desk portal. Because the AI-generated Prisma/SQL schema put `ON DELETE CASCADE` on `users -> approvals -> invoices -> audit_logs`, that single button click silently wiped 18,400 historical invoices and approval records in 400 milliseconds, and nobody noticed for 11 days! Clara and Sam dissect the black box and enforce `ON DELETE RESTRICT` + soft deletes + PITR restore drills.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Letting ORMs or coding agents default foreign keys to `ON DELETE CASCADE` so deleting a user account cleanly removes child records without throwing a foreign-key error.
- **Production Rule:** Enforce `ON DELETE RESTRICT` on every financial, legal, approval, and audit foreign key, implement soft deactivation (`status = 'deactivated'`, `archived_at = NOW()`) for employees/vendors, keep `audit_logs` append-only with revoked `DELETE`/`UPDATE` permissions, and test quarterly Point-in-Time Recovery (PITR) restores.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit every foreign key in our SQL schema for `ON DELETE CASCADE` traps. Replace cascades on financial, contract, approval, and audit tables with `ON DELETE RESTRICT`, add `archived_at` soft-delete workflows for users, and revoke `DELETE` on `audit_logs` for the app database role.
```

### Architecture / InfoSec Review Question

> If an admin offboards a former manager or vendor tomorrow, does Postgres strictly block hard deletion of any linked approvals or invoices via `ON DELETE RESTRICT`, and is our `audit_logs` table append-only?

### Drop-In `AGENTS.md` Rule

- **S11-06:** Never put `ON DELETE CASCADE` on financial, approval, customer, or audit tables. Enforce `ON DELETE RESTRICT`, deactivate users via `archived_at` soft deletes, revoke `DELETE` on `audit_logs`, and drill Point-in-Time Recovery restores quarterly.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box Day 11: Big-4 Auditors Find 18,400 Missing Invoices

**Clara:** Welcome to Autopsy Six! Today we open the black box on a quiet catastrophe! It never trips a crash alarm or error page, yet it can blow up a public company's SOX audit.

**Sam:** Black-box timestamp: three weeks before year-end SOX audit testing, a regional VP of Sales leaves the company. An IT admin opens the internal Deal Desk admin panel and clicks 'Delete User' to tidy up the seat list! The screen flashes a cheerful green toast: 'User deleted!' Eleven days later, external auditors pull revenue samples and discover eighteen thousand four hundred historical approvals and signed invoices from the entire West region have VANISHED!

**Clara:** Zero 500 errors! Zero PagerDuty alerts! Postgres obeyed the exact schema rule the builder had accidentally approved, silently wiping five years of financial evidence in four hundred milliseconds!

### Act 2: The Mental Model: Demolition Charges Wired to One Office Light Switch

**Clara:** Picture our mental model: Wiring Building Demolition Charges Straight Into One Office Light Switch! In relational databases, `ON DELETE CASCADE` tells Postgres: whenever a parent row is deleted, automatically destroy EVERY child row pointing to it, and every grandchild pointing to those children! Flip off one departing manager's account, and the detonation chain races down through `approvals`, into `invoices`, and straight through your `audit_logs` table!

**Sam:** And look WHY that cascade got written in the first place! During prototype testing, the builder clicked 'Delete Test User' and Postgres properly threw a foreign-key violation error! The builder pasted that error into their coding assistant, and the AI politely 'fixed' it by adding `ON DELETE CASCADE` to every table in the schema!

### Act 3: Forensic Evidence: One Dangerous ORM Line + Broken Backup Retention

**Sam:** Here came the brutal second punch! Nobody noticed the missing West region rows until Day Eleven. When they checked cloud database backups, their starter plan only retained Point-in-Time Recovery for SEVEN days! Eleven days had passed, so the pre-deletion snapshot had already rolled off!

**Clara:** Finance and Engineering spent two miserable weeks scraping old email PDFs and Stripe webhooks by hand to reconstruct five years of approvals, delaying the company's audit sign-off!

### Act 4: The 4-Wall Vault Design That Makes Audit Erasure Impossible

**Clara:** Lock all four vault walls before any corporate app stores regulated business data! Wall One: set `ON DELETE RESTRICT` on every foreign key touching invoices, contracts, approvals, expenses, or customers! If anybody tries to hard-delete a user linked to history, Postgres slams the vault door shut and refuses!

**Sam:** Wall Two: offboarding NEVER deletes a user row! Clicking offboard flips `status = 'deactivated'` and stamps `archived_at = NOW()`, revoking login instantly via Okta SCIM while preserving every historical approval signature forever! Wall Three: REVOKE `DELETE` and `UPDATE` privileges on `audit_logs` from the app database user so even a code bug cannot alter history! Wall Four: retain at least thirty-five days of Point-in-Time Recovery plus long-term immutable snapshots, and test a live restore drill every quarter!

### Act 5: What About GDPR 'Right to Be Forgotten' Requests?

**Sam:** Smart follow-up question! What if an EU customer invokes GDPR Right to Erasure while tax law requires us to keep financial invoices for seven years? How do both rules coexist?

**Clara:** You anonymize personal identifiers instead of deleting ledger rows! Replace `name` and `email` with `Deleted User #8841` and scrub personal contact columns, while keeping the opaque UUID and exact invoice dollar amounts intact! Both Privacy Law AND SOX Accounting stay 100 percent compliant!

### Act 6: Lazy Cascade Shortcut vs. Append-Only Vault Integrity

**Sam:** Tell Engineering to add one two-line CI check! Block any pull request adding `ON DELETE CASCADE` on a core business table without written Principal Architect sign-off.

**Clara:** Offboarding takes away the building keycard. It NEVER burns the filing cabinet of contracts that employee signed over the last five years.

### Act 7: Autopsy Closed: Restrict Deletes, Soft-Archive Users, Drill Backups

**Sam:** Ban `ON DELETE CASCADE` on regulated tables, enforce `ON DELETE RESTRICT`, deactivate users via `archived_at`, revoke `DELETE` on `audit_logs`, and run quarterly PITR restore drills!

**Clara:** Grab our Case 06 Anti-Erasure & Backup Checklist in the guide. Next in Autopsy Seven, we open the black box on an expired TLS certificate and hard-coded OAuth secret that silently knocked out every partner integration at midnight!
