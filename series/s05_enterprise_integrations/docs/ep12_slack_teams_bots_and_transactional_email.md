# S05 Ep 12: Slack/Teams Bots & Transactional Email (SPF/DKIM Without Spam)

> **Series:** Enterprise Integrations: APIs, Webhooks, ERP & CRM Glue (Phase 2 · Reliability, Webhooks & Core Systems)  
> **Mental Model:** The Quiet Executive Assistant With Verified Letterhead  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A new internal approval app sends 900 noisy alerts into #general Slack in ten minutes during a CSV import and emails vendor invites from a personal Gmail SMTP relay that lands straight in every supplier's spam folder.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders fire one noisy Slack message per database row inside import loops (hitting Slack's 1 msg/sec cap and annoying staff), and send emails through personal Gmail SMTP or unverified domains that fail SPF/DKIM.
- **Production Rule:** Route transactional emails strictly through a dedicated corporate subdomain (e.g., notify.company.com) with verified SPF, DKIM, and DMARC records on an approved relay (Postmark/SES/SendGrid), and design Slack/Teams bots with batched digests, strict 1 msg/sec throttling, and signed interactive button callbacks.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Review all Slack, Teams, and email notifications in our app: confirm bulk imports emit one summary digest instead of per-row channel spam, confirm Slack interactive callbacks verify Slack signing secrets and return 200 within 3 seconds, and verify transactional emails send from a dedicated subdomain configured with SPF, DKIM, and DMARC.
```

### Architecture / InfoSec Review Question

> If an employee uploads 500 records at once, does your app spam Slack or get our primary company email domain blacklisted?

### Drop-In `AGENTS.md` Rule

- **S05-12:** Never fire unbounded per-row Slack/Teams alerts or send app emails from personal accounts or the root corporate domain; use verified SPF/DKIM/DMARC subdomains, rate-limited digests, and signature-verified interactive bot callbacks.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: 900 Slack Pings In Ten Minutes & Emails Trapped In Junk Folders

**Sam:** Nothing kills adoption of a great internal app faster than notification chaos! Two real launch disasters happen constantly. Disaster one: someone uploads a nine-hundred-row CSV, and your app fires nine hundred individual Slack messages into #finance-ops! Everyone mutes the channel in five minutes flat.

**Clara:** Disaster two: your vendor portal sends onboarding invites using a quick SMTP script pointed at an unverified sender address or your main company domain. Corporate spam filters reject it, every supplier's invite vanishes into Junk. And worse, IT panics because bad bounce rates can hurt email deliverability for the entire sales team!

### Act 2: SPF, DKIM & DMARC In 60 Seconds (Verified Corporate Letterhead)

**Sam:** Whenever I ask IT to approve sending emails from an app, they reply with three intimidating acronyms: SPF, DKIM, and DMARC. Decode all three in plain English right now!

**Clara:** First, ALWAYS send automated app emails from a dedicated subdomain like notify.company.com through an approved transactional provider like AWS SES, Postmark, or SendGrid, NEVER your root company.com domain. That isolates your app's sending reputation from executive email! Next, IT adds three DNS records proving your letterhead is authentic. SPF is the public guest list of servers allowed to mail for you. DKIM adds a cryptographic wax stamp proving nobody tampered with the email in flight. DMARC tells Gmail and Outlook what to reject if either seal fails.

### Act 3: Slack & Teams Bots: Quiet Digests & 3-Second Signed Buttons

**Sam:** Now flip to Slack and Teams! Managers LOVE clicking an Approve button directly inside a Slack DM instead of logging into another dashboard. What three engineering rules keep Slack and Teams bots rock-solid?

**Clara:** Rule one: respect Slack's strict one-message-per-second-per-channel limit and NEVER ping per row during bulk imports. Collapse bulk events into ONE tidy summary card like '42 expenses imported · 3 need review'. Rule two: verify Slack's signing secret on every interactive button click so nobody can spoof an approval POST! Rule three: Slack cancels any button click that waits longer than three seconds, so ACK fast and run heavy ERP writes on your background queue.

**Sam:** One extra Slack detail: immediately replace that Approve button with a disabled green line reading 'Approved by Sam at 2:14 PM' once clicked! Otherwise two managers click the exact same Slack card and trigger confusion. And back it with your Postgres idempotency guard too!

**Clara:** And always map the Slack user ID back to their verified corporate Okta user record on the backend before approving. Never trust an unverified Slack display name!

### Act 4: Never Leak Secrets Or PII Into Public Slack Channels

**Sam:** Wait: here is a sneaky privacy rule from Series Three! Never paste sensitive PII, salary numbers, W-9 tax IDs, or medical leave reasons into the body of an email or Slack ping! Slack messages get archived forever and emails forward effortlessly.

**Clara:** Send strictly a clean metadata pointer: 'New W-9 review ready for Vendor #812 · Open in Portal.' When the reviewer clicks the link, corporate SSO and RBAC verify their permission inside the locked app.

**Sam:** And monitor hard bounce rates on your notify subdomain! If a broken import starts emailing five hundred invalid supplier addresses, pause sending automatically before Postmark or SES flags your domain reputation.

### Act 5: Be The Quiet Executive Assistant

**Sam:** Dedicated subdomain with SPF, DKIM, and DMARC for email; batched digests, signed three-second callbacks, and zero raw PII for Slack and Teams!

**Clara:** That wraps Phase Two of Enterprise Integrations! Next in Phase Three, Episode Thirteen: surviving the legacy file bridges that still run global corporations, SFTP drops and SharePoint!
