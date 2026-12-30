# S06 Ep 06: Custom Domains, DNS Propagation & TLS Certificates

> **Series:** Cloud Ops, Git, CI/CD, Deployments & FinOps (Phase 1 · Runways, Config & Pre-Flight Gates)  
> **Mental Model:** Airport Radar Call Signs & Sealed Airspace Badges  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

On launch morning, a team switches DNS for their corporate portal using a 24-hour TTL and forgets auto-renewing TLS certificates; half the company sees 'Your Connection Is Not Private' red warnings for a full day.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ship internal tools on sketchy random cloud URLs (app-x92k.onrender.com) triggering phishing suspicion, OR flip production DNS with a 24-hour TTL and manually provisioned SSL certs that expire silently next year.
- **Production Rule:** Host every corporate tool on a clean company subdomain (e.g. expenses.company.com) provisioned via IT DNS CNAME/ALIAS records, lower TTL to 60 seconds 48 hours before any live cutover, enforce HSTS + HTTPS redirect, and use 100% auto-renewing managed TLS certificates.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Prepare our launch DNS and TLS checklist for expenses.company.com: list exact CNAME/TXT records IT needs to add, specify lowering TTL 48 hours ahead of any cutover, verify managed auto-renewing TLS certificates (never manual yearly certs), enforce HTTP-to-HTTPS 301 redirect + HSTS header, and verify zero mixed-content HTTP assets.
```

### Architecture / InfoSec Review Question

> Is this app hosted on an official company subdomain with auto-renewing TLS certificates and strict HTTPS enforcement so employees never trust lookalike cloud URLs?

### Drop-In `AGENTS.md` Rule

- **S06-06:** Host corporate apps on verified company subdomains with auto-renewing managed TLS certificates, strict HTTPS redirects + HSTS headers, and lower DNS TTL 48 hours prior to any production cutover.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Launch Morning Red Browser Warnings & Sketchy Random Cloud URLs

**Sam:** Watch two classic launch mistakes! Mistake one: a team launches a Finance portal on a random cloud URL like expense-v2-k89x.cloudapp.net. Half the employees report it to InfoSec as a phishing scam! Mistake two: IT points expenses.company.com cleanly on launch morning, yet forgets a twenty-four-hour DNS TTL and a manually uploaded SSL cert. Half the office sees scary red 'Connection Not Private' warnings all day!

**Clara:** Every corporate app deserves an official company call sign like expenses.company.com! Think of DNS as the global Airport Radar Phonebook turning human names into server IP addresses. And TLS certificates as the sealed cryptographic passport proving that server truly belongs to your company.

### Act 2: The Only Four DNS Words You Need To Speak With IT

**Sam:** When I file a ticket with IT to set up expenses.company.com, they ask which DNS records we need. Decode A, CNAME, TXT, and TTL in thirty seconds!

**Clara:** An A Record points a domain straight to a numeric IP address. A CNAME Record points a subdomain like expenses.company.com to your cloud platform's managed hostname, which is what ninety percent of modern Cloud Run and PaaS apps use! A TXT Record holds small verification strings proving domain ownership for TLS or SPF email seals. And TTL, Time To Live, tells every computer on earth how many seconds to cache that phonebook entry before checking again!

### Act 3: The 48-Hour TTL Trick For Zero-Drama DNS Cutovers

**Sam:** Why do engineers warn about 'DNS propagation'? If IT already set TTL to eighty-six thousand four hundred seconds, twenty-four hours. And we swap servers on Friday morning, half the office stays stuck on yesterday's cached server for up to a full day!

**Clara:** Use the Forty-Eight-Hour TTL Trick! Two full days BEFORE any live cutover, ask IT to lower the old record's TTL from twenty-four hours down to sixty seconds. Once old caches expire cleanly, flip the CNAME on launch day: every laptop globally moves over within sixty seconds. And if anything looks wrong, flipping back takes sixty seconds too! Once stable, raise TTL back to one hour.

**Sam:** One smart bonus question to ask IT: should expenses.company.com resolve publicly behind Okta SSO, OR sit strictly on private corporate VPN DNS? Asking that upfront avoids redoing load balancers right before launch!

**Clara:** File your subdomain DNS and TLS ticket with IT at least ONE full week before launch day! Certificates validate cleanly in advance and launch morning turns into a calm ten-second flip.

### Act 4: Auto-Renewing Managed TLS Certificates & Strict HTTPS (Never Expire Yearly)

**Sam:** And what about that classic 2 AM Sunday outage when a company's SSL certificate silently expires twelve months after launch?

**Clara:** NEVER buy and upload manual SSL files if your cloud supports managed certificates! Turn on automatic TLS provisioning through AWS ACM, Google Managed Certificates, Cloudflare, or Let's Encrypt so certs renew silently thirty days before expiry forever. Pair that with automatic HTTP-to-HTTPS redirect and an HSTS security header so browsers refuse insecure connections!

**Clara:** Also verify your cookie domain scope and OAuth redirect URI match your exact canonical subdomain like expenses.company.com! One mismatched slash or extra www prefix causes endless login redirect loops on launch morning.

### Act 5: Phase One Cleared For Takeoff

**Sam:** Use an official company subdomain, lower TTL forty-eight hours before cutover, and enforce auto-renewing managed TLS plus strict HTTPS!

**Clara:** That wraps Phase One of Cloud Ops and FinOps! Next up in Phase Two, Episode Seven: Preview Deployments, Feature Flags, and One-Click Rollbacks so shipping changes feels totally fearless!
