# S15 Ep 09: Capstone Ch 09: Okta OIDC SSO, HttpOnly Cookies, RBAC Matrix & 60s Offboarding

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 2 · Core Data Vault, Security, Async Workers & dbt)  
> **Mental Model:** Corporate Building Turnstile Synced Live With HR Badge Revocation  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

No custom password tables allowed! Clara and Sam connect Meridian's Spend Hub to corporate Okta OIDC SSO, lock sessions inside HttpOnly Secure SameSite cookies, enforce a crisp 4-role RBAC matrix on every backend route, and verify instant 60-second offboarding when an employee leaves.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Generating a custom email/password `users` table and storing 30-day JWTs in browser `localStorage`, letting fired employees keep downloading supplier contracts for a month.
- **Production Rule:** Delegate login exclusively to corporate Okta OIDC SSO, issue short-lived server-checked sessions stored strictly in `HttpOnly; Secure; SameSite=Lax` cookies, map Okta groups to Meridian's 4-role RBAC matrix enforced on every backend endpoint, and support instant session revocation via Redis/SCIM.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Wire Meridian Global's corporate authentication and RBAC layer: integrate Okta OIDC SSO (zero local password table), store opaque session IDs in `HttpOnly Secure SameSite=Lax` cookies backed by Redis with 15-minute sliding checks, enforce a 4-role RBAC matrix (`procurement_buyer`, `finance_ap`, `legal_counsel`, `cfo_auditor`) via FastAPI dependencies on every route, and add automated tests verifying `401` unauthenticated, `403` wrong role, and instant lockout on session revoke.
```

### Architecture / InfoSec Review Question

> When HR terminates a Procurement buyer in Workday/Okta at 2:00 PM, how many seconds until their open browser tab in Meridian Spend Hub is forcefully logged out?

### Drop-In `AGENTS.md` Rule

- **S15-09:** Use corporate OIDC SSO with zero local password tables, store session tokens strictly in `HttpOnly Secure SameSite` cookies (never `localStorage`), enforce server-side RBAC on every route, and verify instant offboarding revocation.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Rule Zero Of Corporate Auth: Never Build A Custom Password Table

**Clara:** Welcome to Chapter Nine! Ask an AI coding tool to 'add login,' and it happily creates a local `users` table with hashed passwords and a forgot-password email loop! In a real enterprise, that triggers an instant InfoSec rejection! Meridian Global ALREADY enforces hardware MFA and conditional device access inside Okta!

**Sam:** Hold this mental model: A Corporate Building Turnstile Synced Live With HR Badge Revocation! We never print separate paper passes! We plug Meridian Spend Hub straight into Okta OIDC SSO on day one!

### Act 2: Session Storage: HttpOnly Secure SameSite Cookies (Zero localStorage Tokens!)

**Sam:** Once Okta verifies the employee, where does Meridian store their active session? NEVER inside browser `localStorage`, where any stray JavaScript script can steal it! Instead, our backend writes an opaque random session ID into a strict `HttpOnly`, `Secure`, `SameSite=Lax` cookie! Because JavaScript cannot touch an `HttpOnly` cookie, cross-site scripting attacks cannot hijack active employee sessions!

**Clara:** Watch why server-backed Redis sessions beat thirty-day stateless JWTs for corporate apps! When HR deactivates a departing buyer in Okta, Okta's SCIM webhook hits Meridian's server and deletes their Redis session keys in under two seconds! Their very next button click hits `401 Unauthorized` immediately, instead of coasting for days on an unrevoked token!

### Act 3: AuthN vs AuthZ: Locking Meridian's Crisp 4-Role RBAC Matrix On Every Route

**Clara:** Logging in via Okta proves ONLY Authentication: who you are (`401` if missing). Every backend endpoint must ALSO verify Authorization (`403` if forbidden)! We map four clean Okta groups to Meridian's exact RBAC Matrix! Procurement Buyers upload PDFs and confirm rate cards. Finance AP audits and resolves invoice variances. Legal Counsel searches clauses read-only. And CFO Auditors read certified Gold marts plus immutable audit logs!

**Sam:** Look at the classic SOX Separation of Duties win built right in! A Procurement Buyer can upload a contract draft, yet ONLY Finance AP can approve a disputed invoice credit! Even if someone edits HTML in Chrome DevTools to unhide a button, FastAPI rejects the POST with HTTP `403 Forbidden`!

### Act 4: Every Sensitive Action Writes An Immutable Audit Log Row

**Sam:** Every time a user confirms a rate card, flags a variance, or views a Restricted vendor bank record, our backend logs it! We insert an append-only row into `audit_events` inside the exact same Postgres transaction. Each row stamps the verified Okta user ID, subsidiary, exact action, record UUID, and timestamp!

**Clara:** And our `meridian_app` database role gets `INSERT` and `SELECT` privileges ONLY on `audit_events`, with zero `UPDATE` or `DELETE` grants! Nobody can quietly rewrite history! Auditors love verifying immutability straight from Postgres permission grants in ten seconds!

### Act 5: Automated AuthN, AuthZ & Instant-Offboarding CI Tests

**Clara:** We lock identity safety inside CI with three crisp automated regressions! Test One: hitting any route without a valid cookie returns `401`. Test Two: a Legal user attempting to confirm a rate card or resolve an invoice gets `403`. Test Three: firing our SCIM revoke endpoint turns an active user's very next request into `401` immediately!

**Sam:** Gate One also checks our Next.js build bundle confirming zero Okta client secrets or `NEXT_PUBLIC_` tokens ever ship to the browser!

### Act 6: Chapter 09 Locked: Okta SSO, Locked Cookies, 4-Role RBAC & 60s Revoke

**Clara:** Chapter Nine is locked! Corporate Okta turnstiles, `HttpOnly` cookies, four-role Separation of Duties, immutable audit trails, and instant offboarding are all verified in CI! Next up in Chapter Ten: building Meridian's fast, non-blocking Async PDF Upload Pipeline with S3 Object Storage, virus scanning, `202 Accepted` receipts, and Dead-Letter Queues!

**Sam:** Download Meridian's full 4-Role RBAC Matrix and Okta OIDC config checklist inside the Chapter Nine study guide! See you in Chapter Ten!
