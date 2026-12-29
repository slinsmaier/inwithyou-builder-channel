# S10 Ep 02: Buy vs. Build vs. AI Prototype: The Executive Decision Matrix

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** Renting A Truck vs. Building A Factory vs. A Foam Mockup  
> **Target Runtime:** ~12.3 min

---

## 1. The Workplace Incident

A SaaS vendor quotes $65,000 a year for a compliance and vendor-tracking tool, and an ambitious manager demos an AI-built clone after one weekend asking why the company still pays SaaS bills. Clara breaks down the real 3-year Total Cost of Ownership iceberg, separates commodity plumbing from core business differentiators, and introduces the executive Buy vs. Build vs. Disposable AI Prototype matrix.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Leaders see an AI tool generate a sleek SaaS clone over one weekend and cancel a $65,000 vendor contract without pricing three years of SSO updates, API breaks, security patches, compliance audits, and bus-factor ownership.
- **Production Rule:** Evaluate every tool request across three explicit paths (Buy SaaS, Build & Own Long-Term, or Build a Disposable AI Prototype to clarify requirements before buying or handing off) using 3-year Total Cost of Ownership and differentiation tests.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before recommending that we build an internal replacement for a commercial SaaS vendor, calculate a realistic 3-year Total Cost of Ownership covering initial build, SOC2/InfoSec compliance, SSO/SCIM maintenance, third-party API upgrades, hosting, on-call ownership, and bus-factor risk versus buying SaaS.
```

### Architecture / InfoSec Review Question

> Who owns security patching, on-call pager alerts, and upstream API breakages for this AI-built tool two years from now if the original builder leaves the company?

### Drop-In `AGENTS.md` Rule

- **S10-02:** Never recommend replacing commercial SaaS with custom AI-built software without comparing 3-year operational ownership cost, compliance burden, bus-factor owner, and whether a disposable AI prototype followed by SaaS purchase is higher ROI.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Weekend AI Clone vs. The $65,000 SaaS Renewal Quote

**Clara:** Welcome back to Decode Engineering, Episode Two. Every executive and operations leader is facing one brand-new budget debate right now. AI coding tools made building version one of an internal app ten times faster and cheaper. So suddenly every SaaS renewal quote looks ridiculous.

**Sam:** This exact debate happened in our staff meeting on Tuesday! Our vendor tracking and compliance tool came up for renewal at sixty-five thousand dollars a year. Over the weekend, one of our sharpest ops managers opened an AI coding tool and built a clean lookalike prototype in twelve hours! On Monday morning, our CFO looked at me and asked: 'Why are we paying sixty-five grand a year for software we can build in a weekend?'

**Clara:** That is a completely fair executive question, Sam, and brushing it off gets nobody anywhere. Here is the physical mental model every leader needs: software is a puppy, never a statue. Buying the puppy on Saturday costs almost nothing. Feeding it, walking it, and taking it to the vet for the next five years is the real bill.

### Act 2: The 3-Year Total Cost Of Ownership Iceberg

**Sam:** Put real CFO numbers on that puppy metaphor, Clara. What actually costs money AFTER the weekend prototype goes live?

**Clara:** Count five concrete operational costs over three years. Cost one: production hardening before launch, adding SSO, RBAC, backups, Postgres locks, and passing InfoSec review. That turns a twelve-hour weekend demo into three to six weeks of careful work. Cost two: cloud hosting, managed Postgres, monitoring, and LLM gateway fees.

**Sam:** Cost three: external API drift! Six months later Salesforce deprecates an API version, Okta rotates a certificate, or an open-source npm package discloses a critical security hole. Someone has to drop their real job and patch it on Tuesday night!

**Clara:** Cost four: compliance evidence every year for SOC2 or ISO audits. When you buy reputable SaaS, you download their SOC2 report in thirty seconds. When you own custom code, YOU supply the audit logs, access reviews, and penetration tests. And Cost five: bus-factor risk. Eighteen months later, that brilliant ops manager gets promoted or leaves the company, and nobody alive understands the custom tool Finance now depends on!

**Sam:** Even a quarter of one senior engineer's time over a year to maintain, patch, support. And audit an internal app costs fifty to seventy thousand dollars in loaded compensation and lost roadmap work!

### Act 3: Commodity Plumbing vs. Competitive Edge

**Clara:** Now flip the lens. That does NOT mean 'always buy SaaS and never build.' AI coding tools genuinely shifted the break-even line! The smart split hinges on one strategic question: is this workflow generic commodity plumbing, or is it our unique competitive edge?

**Sam:** Commodity plumbing means payroll tax filings, HR benefits administration, accounting general ledgers, password managers, and standard helpdesk ticketing. Building our own payroll engine wins us zero extra customers while burying us in fifty-state tax law updates.

**Clara:** Meanwhile, look at the sweet spot where AI-built internal apps win massively. First: proprietary workflows where no SaaS tool fits your exact rules, like a custom deal-desk margin calculator or specialized field-inspection app. Second: thin glue tools bridging two existing systems that charge fifty thousand dollars extra just for an enterprise add-on tier!

### Act 4: The Hidden Third Path: Disposable AI Prototypes

**Sam:** Wait: before we lock into binary Buy versus Build, tell leaders about the THIRD path that AI unlocked in the last eighteen months: the Disposable AI Prototype!

**Clara:** This might be the highest-ROI use of AI coding tools inside big companies! Before builders pour real concrete, architects cut a cheap foam mockup to test hallways and sightlines. Today, a PM or Ops Lead can build a realistic interactive AI prototype with synthetic dummy data in one afternoon.

**Sam:** You put that clickable prototype in front of ten internal users on Wednesday. Half the time, users look at it and say: 'Actually, we never needed screen three, and what we REALLY need is a Slack button!' You just saved three months of wasted engineering OR stopped yourself from signing a bad three-year SaaS contract!

**Clara:** And once the prototype teaches you the exact workflow, you throw the prototype code in the trash guilt-free! Either hand those validated requirements to Procurement to buy the right SaaS vendor fast, OR hand them to Engineering as a crisp blueprint to build on production rails.

### Act 5: The Three-Path Executive Decision Matrix

**Sam:** Hold on! Look at the danger line right between Path B and Path C. A quick weekend mockup built with fake data sneaks quietly into daily production when a VP says 'Hey. This already works, just send the link to all four hundred reps!'

**Clara:** Nothing is more permanent than a 'temporary' corporate prototype! Label every Path B prototype with a bright banner saying 'DEMO ONLY · SYNTHETIC DATA · EXPIRES IN 14 DAYS'. Never connect real customer PII or live corporate SSO to a disposable foam mockup.

**Sam:** And when a project genuinely earns Path C, Build and Own, what three conditions must be true before the CFO signs off?

**Clara:** Condition one: a named long-term technical owner, either inside Engineering or a supported internal platform team, commits to maintaining it for three years. Condition two: the 3-year ownership cost including maintenance beats the SaaS renewal by at least two-to-one, OR no SaaS vendor solves the workflow. Condition three: it clears InfoSec and our architecture blueprint.

### Act 6: Real Negotiation Power: Using AI To Cut SaaS Renewals By 40%

**Sam:** Wait: here is a wild side benefit from that weekend ops prototype! Even if you decide Path A, Buy SaaS, is smarter long-term. Showing a bloated SaaS vendor that your team can credibly replace seventy percent of their features internally changes the renewal negotiation overnight!

**Clara:** So true! Vendors used to charge sixty-five thousand dollars for simple CRUD workflow trackers because switching felt impossible. Now Procurement can ask honestly: 'We only use two modules. Drop the price to thirty-five thousand with SSO and SOC2 included, or we move this thin workflow in-house.' Often you keep the reliability of SaaS AND pocket thirty thousand dollars in savings!

### Act 7: The Five-Question Executive Rubric Before Any Build Or Buy Vote

**Clara:** Next time someone pitches building an AI clone OR buying a shiny SaaS tool, run five crisp questions in five minutes. Question one: is this commodity plumbing or our competitive edge? Question two: what is the honest three-year TCO including security review, hosting, and ten hours a month of upkeep?

**Sam:** Question three: who holds the pager and owns patches two years from now if the creator leaves? Question four: what SOC2, GDPR, or PCI audit responsibility shifts onto our shoulders if we drop the vendor? Question five: should we build a three-day disposable AI prototype FIRST to clarify our requirements before committing either way?

**Clara:** Those five questions turn an emotional 'AI can build everything!' versus 'Never build anything!' fight into a calm ten-minute business decision every CFO and CTO agrees on.

### Act 8: The Bottom Line For Your Next Staff Meeting

**Sam:** Going back to Tuesday's staff meeting, the call is crystal clear! Vendor compliance tracking touches external tax documents, SOC2 evidence, and zero competitive differentiation. We use the ops prototype to verify our exact workflow, negotiate the vendor renewal down cleanly. And save our custom AI build energy for tools that truly move revenue.

**Clara:** The printable 3-Year TCO worksheet and five-question Buy vs. Build vs. Prototype rubric are waiting inside the companion Markdown guide. Prototype fast with foam, then commit to concrete with your eyes wide open. See you in Episode Three of Decode Engineering!
