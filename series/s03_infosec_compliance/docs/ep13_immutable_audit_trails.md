# S03 Ep 13: Designing Tamper-Evident Audit Logs Finance Loves

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 3 · Compliance, Audits & Privacy Laws)  
> **Mental Model:** Numbered Ink Customs Ledger (No Eraser)  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

During a quarterly financial review, an auditor asks who raised a vendor's payout cap from ten thousand to fifty thousand dollars last month. The team checks their database and finds only a single `updated_at` timestamp because the AI overwrote the row in place with zero audit trail.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Coding agents add only `created_at` and `updated_at` columns, overwriting previous values in place so nobody can ever answer who changed a price, approval, or permission two weeks ago.
- **Production Rule:** Create an append-only `audit_events` table written inside the same ACID transaction as every sensitive state change, recording actor ID, action, target ID, before/after JSON diff, and UTC timestamp, with UPDATE and DELETE revoked on that table.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create an append-only audit_events table recording actor_id, action, target_type, target_id, before_json, after_json, request_id, and UTC created_at inside the same Postgres transaction as every approval, permission edit, or export. Revoke UPDATE and DELETE on audit_events.
```

### Architecture / InfoSec Review Question

> Can an admin or bug silently alter or delete historical approval records, and does your audit log capture exact before-and-after values?

### Drop-In `AGENTS.md` Rule

- **S03-13:** Log every sensitive write, role change, approval, and bulk export into an append-only audit_events table inside the same DB transaction, capturing actor, target, before/after values, and UTC timestamp.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Missing Paper Trail Behind a $50,000 Cap Bump

**Sam:** During quarterly close, a Finance auditor spots a vendor's auto-payout cap sitting at fifty thousand dollars instead of ten thousand. She asks one simple question: who raised that cap, when, and what was the old value?

**Sam:** The builder opens the database and sees only one column: updated_at Tuesday at 2 PM. Because the AI overwrote the row in place, the old cap and the person who changed it vanished without a trace.

**Clara:** An updated_at column is a pencil ledger with an eraser. For regulated approvals, permissions, and money, Finance and InfoSec require permanent ink.

### Act 2: Numbered Ink Customs Ledger (No Eraser)

**Clara:** Picture an official customs inspection book with numbered pages written in permanent ink. Nobody ever erases line forty-two. If a value changes, an inspector writes a brand-new line forty-three showing the old value, the new value, their badge number, and the exact minute.

**Sam:** In Postgres, that is one clean append-only table called audit_events. Your app user gets INSERT and SELECT permissions on that table, while UPDATE and DELETE permissions are revoked at the database level.

**Clara:** Revoking UPDATE and DELETE means even a buggy script or a compromised admin button cannot quietly rewrite last Tuesday's history. It becomes genuinely tamper-evident.

### Act 3: The Six Columns Every Audit Row Must Capture

**Sam:** What exact columns belong on every audit_events row so we answer every possible auditor question on the first try?

**Clara:** Six fields cover everything cleanly. Record actor_id from SSO, action name, and target record ID. Add before_json, after_json, and an exact UTC timestamp plus trace ID.

### Act 4: Write the Audit Row Inside the Same Transaction

**Clara:** Here is the subtle bug coding agents introduce: they update the vendor cap first, then write the audit row in a second separate step. If the server hiccups between step one and step two, the fifty-thousand-dollar change happens with zero audit trail.

**Sam:** Wrap both the business update and the audit_events insert inside the exact same Postgres ACID transaction envelope. Either both commit together, or both roll back together.

**Clara:** Always stamp audit timestamps on the database server in UTC, never trusting a browser clock from a user's laptop. That keeps global incident timelines accurate to the millisecond.

**Sam:** Server-generated UTC timestamps plus actor IDs from SSO turn every financial dispute into a ten-second lookup.

### Act 5: What Events to Log (Without Drowning in Noise)

**Sam:** We do not want to log every mouse hover or harmless page load. Which exact events deserve permanent ink?

**Clara:** Log four categories cleanly: money or approval state changes, user role and setting edits, bulk CSV exports or sensitive document views, and failed 403 authorization denials. Note that logging bulk exports catches insider data theft immediately.

**Sam:** And exposing one clean read-only Audit Log viewer tab for Finance and Compliance means they can self-serve answers in five seconds without ever emailing you for database dumps.

**Clara:** Add a database index on target_id and created_at inside audit_events too, so pulling a complete six-month timeline for any invoice takes two milliseconds.

### Act 6: Your Immutable Audit Prompt

**Clara:** Add this prompt to every financial or operational workflow. Build an append-only audit_events table inside the same ACID transaction as every sensitive write. Capture actor, action, target, before and after JSON, and UTC timestamp, then revoke UPDATE and DELETE.

**Sam:** Permanent ink, zero mystery cap hikes. Next in Episode Fourteen, we demystify Third-Party Vendor Risk reviews and Data Processing Agreements so onboarding a new cloud or AI tool never stalls for months.
