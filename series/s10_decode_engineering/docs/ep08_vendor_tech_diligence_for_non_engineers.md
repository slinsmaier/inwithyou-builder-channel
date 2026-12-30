# S10 Ep 08: Running Vendor & SaaS Tech Diligence Without Being an Engineer

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** The Licensed Home Inspection Before Signing A 3-Year Lease  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A shiny AI SaaS vendor dazzles executives with a slick slide deck and a $120K three-year contract; two weeks after signing, Operations discovers SSO costs 40% extra, there is no real bulk export, API limits throttle nightly syncs, and AI prompts are retained for 30 days. Clara gives non-technical leaders a 7-question Home Inspection checklist that exposes vendor vaporware in twenty minutes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Buyers fall for glossy sales demos and verbal promises ('we have an API and enterprise security!'), signing multi-year contracts before verifying SSO/SCIM pricing, real API limits, SOC2 Type II dates, AI Zero Data Retention, or clean exit exports.
- **Production Rule:** Run every SaaS or AI vendor through a 7-point Technical Home Inspection BEFORE signing: (1) current SOC2 Type II + third-party pen-test report, (2) Okta OIDC SSO + SCIM pricing included (no surprise SSO tax), (3) Enterprise ZDR + sub-processor list for AI features, (4) real API docs, webhooks, and rate limits, (5) tenant isolation model, (6) public status page + real uptime SLA credits, and (7) contractual full data export & deletion exit rights.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Generate a 1-page Vendor Technical Diligence Scorecard from this vendor's security trust portal and API documentation checking 7 hard gates: (1) SOC2 Type II & pen-test date, (2) OIDC SSO + SCIM included in quote, (3) AI Zero Data Retention & sub-processors, (4) API pagination, webhooks & rate limits, (5) tenant isolation proof, (6) historical status-page uptime, and (7) full bulk export + deletion SLA on contract termination.
```

### Architecture / InfoSec Review Question

> Did we verify in writing before signing that OIDC SSO, SCIM deprovisioning, Enterprise AI ZDR, webhook signatures, and bulk data exit exports are included in our contracted tier?

### Drop-In `AGENTS.md` Rule

- **S10-08:** Never sign a SaaS or AI vendor contract on sales slides alone: inspect all 7 technical gates (SOC2 Type II + pen-test, SSO/SCIM quote, AI ZDR, real API/webhook docs, tenant isolation, status-page uptime, and bulk export exit rights) before procurement sign-off.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $120K Demo That Hid Four Expensive Technical Traps

**Clara:** Welcome to Episode Eight of Decode Engineering! Not every tool gets built in-house; half your job as a corporate leader is buying great SaaS and AI vendors cleanly. Today we hand you a seven-question Technical Diligence Checklist that cuts straight through glossy vendor demos!

**Sam:** Last year our team signed a three-year, one-hundred-twenty-thousand-dollar AI workflow vendor after a dazzling sales demo! Two weeks into onboarding, four nasty surprises hit. Okta SSO cost forty percent extra on Enterprise Platinum, their 'API' capped us at ten calls a minute with no webhooks, their AI retained prompts thirty days. There was ZERO bulk export button!

**Clara:** Picture our mental model: A Licensed Home Inspection Before Signing A Three-Year Lease! Sales reps always show you fresh paint and granite countertops. A twenty-minute inspection checks the roof, the breaker panel, the plumbing, and the exit doors BEFORE your signature hits the paper!

### Act 2: Checks 1, 2 & 3: Security Trust, The SSO Tax & AI ZDR

**Clara:** Start with Security and Identity! Check One: ask for a current SOC2 Type TWO report (proving controls ran all year. NOT just a one-day Type One snapshot) plus an independent penetration test from the last twelve months! Check Two: verify Okta OIDC SSO AND automatic SCIM offboarding are written into your quoted price so you never eat a surprise forty-percent SSO tax!

**Sam:** Check Three is mandatory for ANY vendor mentioning AI! Ask for their published sub-processor list, contractual Zero Data Retention confirming your company data NEVER trains vendor models or sits in thirty-day logs. A hard toggle to turn AI features completely OFF for regulated departments!

**Clara:** Watch out for the phrase 'SOC2 Type Two in progress! ' That means they do NOT have one yet! If you still love an early-stage vendor, restrict them strictly to Tier 1 non-sensitive data until the signed audit lands.

### Act 3: Checks 4 & 5: Real API / Webhook Plumbing & Tenant Isolation

**Sam:** Every single SaaS sales rep says 'Yes, we have an API! ' What exact five-minute check tells a non-engineer whether that API is real or duct tape?

**Clara:** Check Four: ask for the public link to their live API documentation BEFORE signing! Look for four plain things: documented rate limits, cursor pagination, signed real-time webhooks so you do not hammer polling scripts, and a free developer sandbox! Check Five: ask their Solutions Engineer ONE direct question: 'How do you isolate Customer A's database rows and AI embeddings from Customer B? '

**Sam:** During any thirty-day vendor pilot, have one ops builder actually make three real API calls and trigger one webhook! Five minutes of real testing beats ten hours of slide promises.

### Act 4: Checks 6 & 7: Honest Status History & Exit Door Rights

**Clara:** Now inspect reliability and the exit door! Check Six: open their public status page history from the past twelve months! Are outages transparently documented with real postmortems, or did they hide behind vague '99. 9 percent' marketing copy? Check Seven: NEVER enter a hotel with no exit door! Verify in the contract you can export 100 percent of your raw data in open CSV or JSON format at zero extra fee. Receive written proof of deletion within thirty days after cancelling!

**Sam:** Notice the magic of asking these seven questions calmly during evaluation! Great enterprise vendors already have a clean Trust Center link answering all seven in five minutes. Shaky vaporware vendors immediately dodge, stall, or hide behind NDA excuses!

**Clara:** Think twice before trading a three-year lock-in for a fifteen-percent discount on a brand-new AI vendor! AI capabilities shift every six months; an annual contract with a clean export clause preserves massive strategic optionality.

### Act 5: AI Default Trap vs. 20-Minute Technical Home Inspection

**Clara:** Send your filled seven-check Vendor Scorecard to InfoSec and Engineering BEFORE Procurement drafts the order form! Instead of rejecting your vendor two days before quarter-end, Security fast-tracks your deal because you already did the hard legwork!

**Sam:** Not one of these seven questions requires writing code, yet together they save companies hundreds of thousands of dollars in surprise fees and dead-end contracts!

### Act 6: Inspect The Plumbing Before Signing Any 3-Year Lease

**Sam:** Check SOC2 Type Two, SSO and SCIM pricing, signed AI ZDR, live API docs, tenant isolation, real status history. Clean data exit rights before signing any lease!

**Clara:** Grab our Episode Eight 1-Page Vendor Diligence Scorecard! Next in Episode Nine: why Big Bang legacy migrations drag on for years, and how the Strangler Fig pattern finishes them safely!
