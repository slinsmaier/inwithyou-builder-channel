# S09 Ep 01: Pitching an AI-Built Expense Portal to InfoSec

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Boardroom Stress-Test  
> **Target Runtime:** ~15.3 min

---

## 1. The Workplace Incident

Sam walks into the Architecture Review Board confident that his AI-built corporate expense portal is ready for 1,200 employees. In twelve minutes of live questioning, Clara plays the Principal Security Architect who exposes six silent risks across auth, IDOR, race conditions, receipt storage, and audit trails, then coaches Sam through the exact calm answers that clear the gate on Pass Two.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders pitch an AI-created internal app by demoing pretty UI screens while assuming login, spending caps, double-clicks, and PDF storage 'just work', freezing the moment InfoSec asks six concrete failure questions.
- **Production Rule:** Walk into every ARB and InfoSec review with a calm six-point defense covering server-side authority, SSO/revocation, IDOR 403 proof, row locks + Idempotency-Key, encrypted Object Storage for receipts, and immutable audit logs.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Simulate a hostile corporate Architecture Review Board grilling our expense app across six areas: auth/SSO revocation, IDOR ownership, server-side cap enforcement, double-submit payouts, file upload storage, and immutable audit trails. Draft calm, evidence-backed answers and flag every gap in our current code.
```

### Architecture / InfoSec Review Question

> Walk me through what happens if a dismissed employee replays yesterday's session cookie, alters an expense ID in the URL, and clicks Approve twice on patchy Wi-Fi.

### Drop-In `AGENTS.md` Rule

- **S09-01:** Before scheduling any corporate ARB or InfoSec review, verify and document evidence for all six review pillars: SSO revocation, server-side RBAC + IDOR 403 tests, atomic idempotent writes, encrypted object storage, and immutable audit logs.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Begins: The Confident Five-Minute Demo

**Clara:** Welcome to Episode One of The ARB Room. In this series, we step out of lecture mode and put you straight inside a real corporate Architecture and InfoSec Review Board. Sam is pitching an AI-built internal expense portal for twelve hundred employees. I am chairing the review as Principal Security Architect.

**Sam:** Thanks for making time, Clara. Our legacy expense tool costs forty thousand dollars a year and everyone hates it. Using an AI coding agent, I built a clean replacement in four days. Employees upload receipt photos, managers click Approve, and Finance exports weekly payouts. We want to launch Monday.

**Clara:** Appreciate the initiative, Sam, and the interface looks tidy. Twelve hundred employees moving real reimbursement money puts this in Tier Two financial risk. Let us set the UI demo aside for ten minutes and walk through six quick structural checks.

**Sam:** Sure thing. Go ahead and shoot.

### Act 2: Question 1: Offboarding & Token Storage

**Clara:** Question one: identity and offboarding. How do employees log in, and where does their token live? If HR terminates a regional manager at nine AM, how many seconds until their approval access dies?

**Sam:** Uh, we wired Google login for email checks, and the AI set up a seven-day JWT stored in localStorage so people do not have to sign in every morning. I assumed turning off their corporate email blocks them.

**Clara:** Two immediate blockers there, Sam. First, a seven-day stateless JWT keeps passing signature checks for six more days even after HR revokes their Okta account. Second, storing tokens in localStorage lets any single cross-site script steal an active finance session. That is a hard stop.

**Sam:** Ouch. Pause the clock for five seconds. Listeners, notice how fast a completely reasonable convenience feature, seven-day stay-logged-in, failed Question One. Let us keep rolling through the grilling before we fix everything on Pass Two.

### Act 3: Question 2 & 3: URL Tampering (IDOR) & Spending Caps

**Clara:** Question two: object ownership. Every expense has an ID in the URL, like slash expenses slash 4102. What stops an intern from opening 4101 and viewing a VP's executive travel receipt?

**Sam:** Well, the dashboard list only shows your own expenses, so normal users never see anyone else's link.

**Clara:** Hiding links in the lobby is not a lock on the vault. And Question three: managers have a five-thousand-dollar approval cap. If a manager edits the browser form or sends a raw POST request approving a twenty-five-thousand-dollar expense, does your backend API reject it?

**Sam:** Honestly, I asked the AI to disable the Approve button over five thousand dollars. I never checked whether the backend route verifies the limit or checks who owns the expense.

**Clara:** Thank you for being candid. That is a textbook IDOR leak plus client-only authority. Both must be enforced inside your backend SQL queries and proven with automated 403 tests.

### Act 4: Question 4: Double-Click Payouts & Race Conditions

**Clara:** Question four: concurrency. Suppose two co-managers open the same three-thousand-dollar expense at the exact same second, or one manager on airport Wi-Fi retries a timed-out approval tap. What guarantees we never queue two payouts?

**Sam:** We added a loading spinner that disables the Approve button after the first click so nobody can double-click it.

**Clara:** A browser spinner protects one tab. It does zero against a network retry, two open browser tabs, or two managers clicking within fifty milliseconds. Without a Postgres row lock and a unique Idempotency-Key constraint, Finance will pay duplicates.

### Act 5: Question 5 & 6: Receipt Files & Audit Deletion

**Clara:** Final two questions. Question five: where are uploaded PDF and photo receipts stored, and can someone guess a public file link? Question six: when a departing employee is removed, what happens to their seven-year tax audit history?

**Sam:** The AI saved images inside a local uploads folder on the server, and I think the user table uses cascade delete.

**Clara:** Local container disk wipes clean on the very first cloud redeploy, and cascade delete on financial rows violates seven-year tax retention. So today's verdict is NOT APPROVED FOR LAUNCH. Fix these six items, bring back test proof, and we will fast-track Pass Two next Tuesday.

### Act 6: Coaching Debrief: Fixing All Six in One Afternoon

**Sam:** Alright, stepping out of the boardroom for sixty seconds. That Pass One felt brutal, yet notice something huge: Clara did not reject the app because Sam is not a software engineer. Every single blocker was a classic AI default.

**Clara:** Exactly. None of those six fixes require rewriting the whole app or waiting six months for IT. With our Series One and Series Two AGENTS.md guardrails, Sam can instruct his coding agent to close all six gaps in one focused afternoon.

**Sam:** Fix one: wire corporate OIDC SSO with HttpOnly Secure SameSite cookies and a fifteen-minute token backed by server revocation. Fix two and three: enforce ownership and dollar caps inside backend SQL with passing 403 tests. Fix four: wrap approvals in a Postgres SELECT FOR UPDATE transaction plus a unique Idempotency-Key. Fix five and six: move receipts to private encrypted Object Storage with five-minute presigned URLs, and switch deletes to ON DELETE RESTRICT plus archived_at timestamps.

**Clara:** Let us fast-forward to Tuesday morning. Same room, same chair. Watch how differently Pass Two sounds when a non-technical builder brings calm, structured evidence.

### Act 7: Pass Two: The Calm, Evidence-Backed Defense

**Sam:** Thanks for the fast follow-up, Clara. I attached our two-page security summary and raw test logs to the ticket. Let me walk through all six items in ninety seconds.

**Sam:** First, auth now runs through corporate Okta OIDC inside HttpOnly Secure SameSite cookies, with zero tokens in localStorage and immediate server-side session revocation on HR offboarding. Second and third, every expense route scopes queries strictly by session user ID and manager org tree. It enforces the five-thousand-dollar cap server-side, and automated tests prove cross-user tampering and over-cap calls return HTTP 403.

**Sam:** Fourth, approval writes execute inside a single Postgres ACID transaction using SELECT FOR UPDATE plus a database-enforced unique Idempotency-Key so concurrent clicks never double-pay. Fifth, receipts upload directly to private encrypted S3 with short-lived presigned links and only object keys in SQL. Sixth, foreign keys enforce ON DELETE RESTRICT with soft archive timestamps and an immutable approval audit table.

**Clara:** I am looking at your passing 403 test run and Postgres schema right now. Sam, this is honestly cleaner than half the engineering reviews we sat through this quarter. One final check: do you have automated daily backups and a rollback plan documented?

**Sam:** Yes. Managed Postgres Point-in-Time Recovery is active with thirty-day retention, and our runbook in HANDOFF.md documents our one-click rollback and health endpoint.

### Act 8: The Verdict & Your Pre-ARB Rehearsal Prompt

**Clara:** Approved for your fifty-user Finance pilot this Monday, with full twelve-hundred-employee rollout after two clean weeks of logs. Well done.

**Sam:** Notice the secret weapon behind Pass Two: Sam never walked into the real boardroom cold. He rehearsed the exact six questions with his AI beforehand and brought hard proof instead of hope.

**Clara:** Before your next corporate review, open a fresh thread and paste this prompt. Simulate a skeptical corporate ARB grilling our app across SSO revocation, IDOR 403 ownership, server caps, double-submit locks, private file storage, and immutable audit trails. Flag every gap in our repo and draft our ninety-second defense script.

**Sam:** Grab the complete six-question ARB defense sheet free in the repo link below. Next time in The ARB Room Episode Two, Sam faces the Data Privacy Officer defending an internal HR Policy RAG Bot.
