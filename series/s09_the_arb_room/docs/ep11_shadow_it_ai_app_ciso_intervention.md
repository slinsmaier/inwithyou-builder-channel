# S09 Ep 11: The Shadow IT Intervention: Rescuing an Unapproved Team AI App

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Unlicensed Food Truck Brought Inside The Inspected Commissary  
> **Target Runtime:** ~6.3 min

---

## 1. The Workplace Incident

A Regional Sales Director's team secretly built a wildly popular AI Proposal Builder on a personal credit card using consumer Supabase and OpenAI accounts holding 200 real customer PDFs. When the CISO discovers it, instead of firing anyone or shutting down revenue overnight, Clara leads a realistic Shadow IT Amnesty Audit uncovering six critical exposures and guiding Sam through a 10-day rescue into an official Lane-2 corporate app.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Business teams put real customer PDFs and pricing sheets into personal SaaS/AI accounts on corporate credit cards with public anon keys, no SSO offboarding, consumer AI retention, and zero audit trails.
- **Production Rule:** Run a blameless 10-day Shadow IT Amnesty Migration: freeze new uploads while moving ownership off personal accounts into corporate cloud orgs, enforce Okta OIDC SSO + SCIM, lock storage into private KMS buckets with 60s presigned URLs, swap consumer API keys for signed Enterprise ZDR, pin dependencies, and wire immutable audit logging.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create a 10-day Shadow IT Remediation Plan migrating a team-built AI prototype onto corporate infrastructure: (1) transfer cloud & DB accounts to corporate SSO ownership, (2) disable anonymous/public bucket access and move PDFs to KMS-encrypted private storage, (3) enforce Okta OIDC + instant SCIM offboarding, (4) replace consumer LLM keys with Enterprise ZDR, (5) pin lockfiles + secret scan, and (6) verify zero legacy data remains in personal accounts.
```

### Architecture / InfoSec Review Question

> Where are those 200 customer PDFs physically stored today, what happens when the rep who owns the personal credit-card account leaves the company, and can we prove complete deletion from personal buckets after migration?

### Drop-In `AGENTS.md` Rule

- **S09-11:** Never hide or shame Shadow IT AI prototypes; run a crisp 10-day amnesty rescue migrating real business value off personal accounts, public anon keys, and consumer LLM tiers into corporate SSO, private KMS storage, Enterprise ZDR, and audited Lane-2 governance.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Opens: The Expense Report That Uncovered A Rogue AI App

**Clara:** Welcome back to The ARB Room, Episode Eleven! Today we tackle the awkward meeting happening inside almost every company right now: the Shadow IT AI Intervention. Sam is a Regional Sales Director whose team quietly built a beloved AI Proposal Builder on a personal credit card. I am sitting across the table as Chief Information Security Officer.

**Sam:** Clara, I know Finance flagged our OpenAI and Supabase receipts! Please hear me out before pulling the plug. One sharp AE built ProposalSpark over a weekend. Forty reps uploaded two hundred customer RFPs, cut proposal turnaround from four days to three hours, and closed eighteen deals faster! If you shut it down tonight, Q4 stalls!

**Clara:** Take a deep breath, Sam! Nobody is getting fired for hustling to help customers. Picture our mental model: An Unlicensed Food Truck Serving Incredible Tacos Brought Inside An Inspected Commissary Kitchen! We want to KEEP the tacos and fix the six critical health-code hazards in ten days flat. Let us inspect every single exposure calmly.

### Act 2: Traps 1 & 2: Personal Cloud Ownership & Public Anon Storage Keys

**Clara:** Hazards One and Two! First, the entire production database and Vercel host sit under one sales rep's personal Gmail login! If that rep quits tomorrow, the company loses root control over two hundred confidential customer RFPs! Second, your Supabase storage bucket is marked PUBLIC with an open anon key inside frontend JavaScript. Anyone guessing a file link can download Fortune 500 pricing sheets without logging in!

**Sam:** Whoa, I had ZERO idea those customer PDFs sat in a public bucket! We lock that bucket private TONIGHT! Fix One: provision ProposalSpark inside our official corporate cloud organization owned by IT and Platform Engineering. Fix Two: move all two hundred PDFs into a private KMS-encrypted S3 vault served ONLY through sixty-second authenticated presigned URLs!

### Act 3: Traps 3 & 4: Shared Password Login & Consumer AI Retention Terms

**Clara:** Hazards Three and Four! Three reps from your pilot left the company last month! Because ProposalSpark rolled its own email-and-password signup table, all three departed reps STILL have live logins to download current customer bids! And Hazard Four: you wired a personal credit-card LLM API key with thirty-day retention, breaking the NDA clauses inside forty enterprise RFPs!

**Sam:** Deleting that custom password table immediately! Fix Three: wire ProposalSpark directly into corporate Okta OIDC SSO with HttpOnly Secure cookies and SCIM offboarding so departed reps lose access inside sixty seconds! Fix Four: swap the personal key for our corporate AI gateway carrying signed Enterprise Zero Data Retention!

### Act 4: Traps 5 & 6: Zero Audit Logs, Unscanned Code & Lingering Personal Copies

**Clara:** Hazards Five and Six! Fifth, your app has zero audit trail proving who viewed or exported which customer RFP, plus forty unpinned npm packages with two high-severity vulnerabilities! Sixth, once we migrate ProposalSpark into our corporate cloud, what guarantees zero leftover customer PDFs remain sitting inside the rep's personal Supabase account and laptop?

**Sam:** Fix Five: add PII-scrubbed structured audit logs recording every PDF view and proposal export, commit a pinned lockfile. Turn on GitHub Secret Scanning plus Dependabot! Fix Six: after verified corporate cutover, sit on a live screen-share with Security to permanently wipe and close the personal Supabase, Vercel. OpenAI accounts with a signed deletion log!

**Clara:** And here is our immediate Day-One containment while we migrate. Flip the personal bucket to private tonight, revoke the three departed accounts immediately, and freeze new Tier-3 uploads strictly until Day Ten cutover!

**Sam:** Plus Finance can flag new SaaS or AI vendor charges on corporate cards automatically. Send a friendly welcome link to our Lane-2 template instead of waiting six months!

### Act 5: Pass One Verdict: 10-Day Amnesty Remediation (No Shutdown Needed)

**Clara:** Pass One verdict: 10-DAY AMNESTY HOLD! Platform Engineering is lending one senior engineer to pair with your AE for ten days. Migrate onto our blessed Lane-2 corporate template, close all six exposures, wipe the personal accounts on screen, and return for official production clearance!

**Sam:** Thank you for rescuing the tool instead of killing it, Clara! Next time anyone on Sales has an app idea, we are starting straight on the blessed corporate template from Hour One!

### Act 6: Day 10 Return: Official Lane-2 Launch & Certified Personal Wipe

**Sam:** Day Ten check-in, Clara! ProposalSpark is 100 percent migrated onto our corporate Lane-2 starter template! All two hundred PDFs sit inside private KMS-encrypted S3 with sixty-second presigned URLs. Custom passwords are gone; Okta SSO plus SCIM enforces instant offboarding. All AI calls route through our signed Enterprise ZDR gateway with prompt caching!

**Sam:** Dependabot and Secret Scanning are green with pinned lockfiles, structured audit trails log every document access. AND yesterday morning Security verified live on screen that every personal bucket, DB row. Personal API key was permanently deleted!

**Clara:** That is how modern Security wins! You kept eighteen faster deals, eliminated six real breach vectors, and gained an official supported app! Pass Two verdict: GRADUATED TO OFFICIAL LANE-2 PRODUCTION!

### Act 7: The Cultural Lesson: Amnesty Beats Punishment Every Time

**Clara:** Notice the cultural multiplier here: if a CISO shames builders who report Shadow AI apps, every other department simply hides their apps deeper underground! Offering a clear ten-day amnesty path brings every secret tool into the light voluntarily.

**Sam:** Two other VPs already pinged me asking how to bring their weekend AI tools through the exact same ten-day commissary inspection!

### Act 8: Pass Two Approved: From Credit Card Hack To Inspected Corporate App

**Sam:** Corporate cloud ownership, private KMS storage, Okta SSO and SCIM, Enterprise ZDR, audit trails, and a certified wipe of personal accounts! Great tacos, fully inspected commissary.

**Clara:** Grab our Episode Eleven 10-Day Shadow IT Rescue Checklist! Next in Episode Twelve: defending a Generative UI and live code-running App Builder at AppSec Review!
