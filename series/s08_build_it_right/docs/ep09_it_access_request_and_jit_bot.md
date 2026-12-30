# S08 Ep 09: Blueprint 09: IT Access Request & Just-In-Time (JIT) Privilege Bot

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Finance & Operations Blueprints)  
> **Mental Model:** The Visitor Badge That Automatically Deactivates At 5 PM  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

IT handles 300 manual Slack access requests a month, leaving 60 former-project contractors and engineers holding permanent production admin rights that fail SOC2 quarterly access reviews. Clara and Sam architect an IT Access & Just-In-Time (JIT) Privilege Bot: Slack + web intake, Postgres CHECK blocking self-approval, dual-control sign-off for Tier 3 prod groups, durable auto-revocation timers, Okta SCIM lifecycle sync, and one-click SOC2 auditor packets.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders wire a Slack bot that grants permanent Okta or AWS admin roles with one click, permits requesters to approve their own tickets, forgets reliable auto-revocation timers if containers restart, and keeps no immutable auditor evidence.
- **Production Rule:** Architect a Just-In-Time Access Vault backed by Postgres: catalog every resource with risk tier and max TTL (4h prod / 7d staging), enforce DB-level CHECK (approver_id <> requester_id) plus dual-approval for Tier 3 roles, store exact expires_at timestamps polled by a durable idempotent revocation worker, verify Slack webhook signatures + replay windows, and export tamper-evident SOC2 CSV packets.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold our IT Access Request & JIT Privilege Bot: normalized Postgres tables (access_catalog, access_requests, active_grants, revocation_jobs, audit_events) with CHECK (approver_id <> requester_id) and ON DELETE RESTRICT, HMAC-verified Slack interactive approval buttons with replay guard, Okta/AWS grant worker using Idempotency-Keys, a durable Postgres-polled auto-revocation sweeper with PagerDuty alerts if revoke fails, and a one-click SOC2 audit export.
```

### Architecture / InfoSec Review Question

> What guarantees an engineer cannot approve their own production database access, and if your app container restarts right before a 4-hour grant expires, how do you guarantee permissions still revoke on time?

### Drop-In `AGENTS.md` Rule

- **S08-09:** Never grant permanent standing production privileges or rely on in-memory setTimeout timers for access revocation: enforce DB-level non-self-approval CHECK constraints, persist expires_at in Postgres with a durable idempotent revocation sweeper + failure alerts, and log every grant/revoke for SOC2.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: 300 Slack Pings & 60 Forgotten Admin Accounts

**Clara:** Welcome to Episode Nine of Build It Right! Today we solve one of the biggest daily time sinks in IT Operations AND one of the top SOC2 audit findings inside every company. An IT Access Request and Just-In-Time Privilege Bot.

**Sam:** Our small IT team fields three hundred Slack DMs a month saying 'Hey, can I get Snowflake Finance access or AWS prod read-only for an afternoon? ' IT grants it manually and forgets to remove it! Last quarter's SOC2 auditor found sixty employees and contractors STILL holding permanent elevated privileges from projects that ended nine months ago!

**Clara:** Picture our mental model: The Visitor Security Badge That Automatically Deactivates At 5 PM. You sign in at the lobby, your host swipes their badge to approve you, the door opens for four hours. At 5 PM the magnetic lock kills the badge automatically even if the receptionist went home early!

### Act 2: Layer 1: Risk-Tiered Access Catalog & Non-Self-Approval Law

**Sam:** First, kill vague free-text requests! Every grantable Okta group, Snowflake role, or AWS permission set lives inside a Git-managed access_catalog table with three strict attributes. Risk Tier, Authorized Approver Group, and Maximum Allowed Duration!

**Clara:** Look at how cleanly Tier rules map to SOC2 segregation of duties! Tier One low-risk SaaS apps like Figma or Miro need one manager click and auto-review quarterly. Tier Three production databases or billing admin roles require TWO distinct approvals (Resource Owner plus Security On-Call), a mandatory Jira incident ticket number. A hard maximum duration of FOUR hours! And Postgres itself enforces CHECK (approver_id <> requester_id) so even a buggy UI can NEVER let someone approve their own escalation!

### Act 3: Layer 2: Slack Intake Security & Signed Webhook Buttons

**Sam:** Employees love clicking Approve right inside Slack instead of logging into five IT portals! Yet what stops an attacker from POSTing a fake 'button_clicked: approve' JSON request straight to our Slack webhook URL?

**Clara:** Three airtight locks! One: verify Slack's raw request body HMAC signature using constant-time comparison and reject any timestamp older than five minutes! Two: map the Slack user ID server-side to their verified active Okta account and confirm they STILL belong to the resource's approver group! Three: deduplicate Slack's event ID in Postgres so clicking Approve twice never fires duplicate API calls!

**Sam:** Require a crisp twenty-character business justification plus a ticket ID on every Tier 2 and Tier 3 request! Approvers see exact context right inside Slack instead of blindly rubber-stamping vague requests.

### Act 4: Layer 3: Durable Auto-Revocation (Never Use setTimeout In RAM!)

**Sam:** Here is the exact trap AI coding tools fall straight into! After adding a user to AWS Prod Admin for four hours, the AI writes setTimeout(removeUser, 4 hours) right inside Node memory! Two hours later, our container deploys or restarts. That timer vanishes forever, and the user keeps prod admin for life!

**Clara:** Keep app servers 100 percent stateless! Persist every active grant in Postgres with an indexed expires_at UTC column and status = ACTIVE. Every sixty seconds, a separate stateless Revocation Sweeper queries SELECT FOR UPDATE SKIP LOCKED where expires_at <= NOW(). Removes the Okta or AWS group idempotently, and stamps revoked_at!

**Clara:** And add ONE critical operational safeguard: if Okta or AWS returns an error during revocation after three exponential retries, NEVER fail silently! Fire an immediate High-Severity Security PagerDuty alert naming the exact overdue grant so IT removes it manually within minutes!

**Sam:** Send the engineer a friendly Slack ping fifteen minutes before their four-hour pass expires with ONE button to request a two-hour re-approved extension! Good security works WITH busy engineers during live debugging.

### Act 5: Layer 4: Emergency Break-Glass & Instant Offboarding

**Sam:** Wait, what if our payment service goes down at 3 AM Sunday and the Resource Owner is fast asleep? Does the on-call SRE stay locked out while the site burns?

**Clara:** Design an explicit Break-Glass lane for pre-authorized on-call engineers! Break-Glass grants two-hour emergency access immediately upon entering an active PagerDuty incident ID, simultaneously paging the CISO. VP Engineering and auto-opening a mandatory Monday morning review ticket! Plus listen to Okta HR-offboarding webhooks so terminated employees lose EVERY active JIT grant inside sixty seconds!

**Sam:** And scope the bot's own Okta service account strictly to manage ONLY the explicitly allowlisted catalog groups! Never give an access bot Okta Super Admin rights capable of editing executive MFA or modifying its own permissions!

### Act 6: Layer 5: One-Click SOC2 & ISO 27001 Auditor Evidence Packet

**Clara:** Think about quarterly SOC2 audits now! Instead of IT spending two painful weeks screenshotting old Slack threads and spreadsheets, Security clicks ONE button. Exports a tamper-evident CSV covering every single grant, approver, ticket ID, exact duration, and verified revocation timestamp!

**Sam:** Engineers get approved access in ninety seconds instead of waiting two days, standing admin count drops to ZERO, and IT reclaims forty hours a month!

**Clara:** Run a nightly drift check comparing actual Okta group members against our active_grants table! If someone manually added a user in the Okta console bypassing the bot, Security gets a Slack alert inside twenty-four hours!

### Act 7: AI Default Trap vs. Crash-Proof JIT Access Vault

**Sam:** Before go-live, verify three automated tests. Self-approval rejected by Postgres CHECK constraint, unsigned or stale Slack webhook returns 401. Restarting the worker container still revokes an expired grant on the very next sweep!

**Clara:** That three-test suite turns a notoriously painful compliance process into the cleanest internal tool in the company!

### Act 8: Final Sign-Off: Time-Boxed, Dual-Approved, Auto-Revoked

**Sam:** Cataloged risk tiers, Postgres non-self-approval locks, signed Slack buttons, stateless Postgres-swept auto-revocation, audited Break-Glass, and one-click SOC2 exports! Every visitor badge deactivates right on time.

**Clara:** Grab our Blueprint Nine study guide and SQL schema! Next in Blueprint Ten: a Customer Escalation and SLA Triage Command Center combining deterministic routing with supervised AI drafts!
