# S11 Ep 07: The Expired TLS Cert & OAuth Secret That Blacked Out Every Integration at Midnight

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Secrets, Certs & Silent Expiry Bombs)  
> **Mental Model:** NTSB Black-Box Investigation of a Building Master Keycard Expiring on New Year's Eve  
> **Target Runtime:** ~5.0 min

---

## 1. The Workplace Incident

At 12:00:01 AM UTC on January 1, Salesforce syncing, SSO logins, and partner webhooks simultaneously throw `401 Unauthorized` and `ERR_CERT_DATE_INVALID` across the entire company. An OAuth client secret created 24 months earlier by an engineer who left last summer expired silently, with zero calendar alerts and no dual-key rotation window. Clara and Sam open the black box and build automated expiry defense.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Generating manual 1-year API keys, TLS certs, or SSO SAML signing certificates tied to one engineer's email inbox with zero automated renewal or Secrets Manager tracking.
- **Production Rule:** Use automated ACME/managed TLS renewal, store every API secret and SSO cert in a central Secrets Manager with automated 30/14/7-day expiry alerts routed to a team Slack/PagerDuty alias, and rotate secrets via a Dual-Key Overlap window so zero live traffic drops.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit every TLS certificate, OAuth client secret, SAML signing key, and vendor API token used by this app. List each expiration policy, move storage into our Secrets Manager, wire 30/14/7-day automated expiry monitors, and document a zero-downtime dual-key rotation runbook.
```

### Architecture / InfoSec Review Question

> Which TLS certs, SAML keys, or vendor OAuth secrets can expire silently inside the next 12 months, and where do our automated 30-day renewal alerts fire if the original builder leaves?

### Drop-In `AGENTS.md` Rule

- **S11-07:** Never rely on manual calendar reminders or one person's inbox for certificate or secret expiry. Use managed auto-renewing TLS, track all OAuth/SAML secrets in a Secrets Manager with 30/14/7-day team alerts, and rotate using dual-key overlap.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box 00:00:01 UTC: Every Partner Sync Dies Together

**Clara:** Welcome to Autopsy Seven! Today we open the black box on the most embarrassingly preventable Sev-1 outage in corporate IT: the Midnight Certificate and Secret Blackout.

**Sam:** Black-box timestamp: one second past midnight UTC on a holiday weekend! Zero code was deployed. Nobody touched a single server. Yet every corporate Okta login fails, partner webhooks return `401 Unauthorized`, and browsers splash giant red warning screens saying certificate expired!

**Clara:** When on-call woke up at two AM, they traced the disaster to a two-year OAuth client secret and a manual SAML certificate! Warning emails had been firing for thirty days straight into the deactivated inbox of an engineer who left last August!

### Act 2: The Mental Model: Master Keycards Expiring on New Year's Eve

**Clara:** Picture our mental model: A Corporate Master Keycard Expiring at Midnight on New Year's Eve! Security locks do not degrade gently. At eleven fifty-nine PM, one hundred percent of doors glide open smoothly. Two seconds later, one hundred percent of doors slam dead bolted, and the only person who knew the locksmith's phone number quit four months ago!

**Sam:** Count the four ticking clocks hiding inside any normal enterprise app! Clock One: HTTPS TLS certificates. Clock Two: Okta or Entra SAML signing certificates. Clock Three: Azure, Salesforce, or Workday OAuth client secrets. Clock Four: Apple push certificates and webhook signing keys!

### Act 3: Forensic Evidence: Hard-Coded Single Secret Plus Hard Cutover

**Sam:** Even worse than missing expiry alerts was what happened at three AM! The secret was hardcoded inside six separate microservices and two Zapier accounts! Every time on-call rotated the key in Salesforce, half the systems came back up while the other half crashed until dawn!

**Clara:** Whenever a builder registers a vendor portal or domain under a personal work email instead of a shared distribution list like `infra-alerts@company.com`, they plant a two-year time bomb.

### Act 4: The 3-Part Zero-Blackout Rotation Architecture

**Clara:** Kill expiry blackouts permanently with three boring habits! Habit One: use managed auto-renewing TLS certs via Cloudflare, AWS ACM, or Let's Encrypt so web HTTPS certs renew automatically thirty days early without human clicks! Habit Two: store every OAuth secret, SAML cert, and vendor key in ONE central Secrets Manager! Tag each item with its expiration date and route 30, 14, and 7-day alerts to a team alias.

**Sam:** Habit Three is the Dual-Key Overlap dance! Never delete Key A before Key B is live! Mint Key B alongside Key A, roll Key B out across every service, verify zero traffic still uses Key A in logs, and ONLY then revoke Key A! Zero seconds of downtime!

### Act 5: Synthetic Expiry Probes That Catch Manual Vendor Certs Early

**Sam:** Wire an automated synthetic probe running every morning that inspects every public HTTPS cert and Secrets Manager expiry timestamp! Follow the 30-14-7 Alert Ladder: thirty days out opens a normal sprint ticket, fourteen days pings Ops Slack, and seven days pages on-call during business hours!

**Clara:** Bonus pro move: wherever cloud vendors support OIDC Workload Identity instead of long-lived static API keys, choose short-lived auto-minted tokens! A secret that lasts fifteen minutes and refreshes automatically can never blindside you on New Year's Eve.

### Act 6: Ghost Inboxes vs. Managed Rotation Discipline

**Sam:** Run a five-minute Monday check across your top five internal apps! Ask who receives renewal emails for the domain, SSL cert, Okta SAML key, and Salesforce token. If the answer is one person's name, fix it this week!

**Clara:** Every secret has an invisible countdown clock. Put every clock inside one shared vault with automated alarms.

### Act 7: Autopsy Closed: Auto-Renew, Track Centrally, Rotate With Overlap

**Sam:** Use managed auto-renewing TLS, bind vendor accounts to shared team aliases, track every secret expiry on a 30-14-7 ladder, and always rotate with Dual-Key Overlap!

**Clara:** Grab our Case 07 Secret & Cert Registry Template in the guide. Next in Autopsy Eight, we open the black box on one innocent four-line `for`-loop that fired forty thousand SQL queries and crashed quarter-end close!
