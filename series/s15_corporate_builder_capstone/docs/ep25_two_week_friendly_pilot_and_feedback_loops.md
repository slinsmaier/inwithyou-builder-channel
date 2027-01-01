# S15 Ep 25: Capstone Ch 25: Running Meridian's 2-Week Friendly Pilot With Real Frontline Users

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 5 · Launch, Red-Team Bash, Live Ops & Engineering Handoff)  
> **Mental Model:** Restaurant Soft Opening Inviting 15 Honest Regulars Before Opening The Doors To 450 Guests  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Phase Five begins! Never blast a company-wide launch email on Day 1. Clara and Sam run Meridian's 2-Week Friendly Pilot across 15 real Procurement, Finance AP, and Legal staff processing Meridian's top 150 vendor contracts, turning real friction into Golden CI cases before GA.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Blasting a company-wide all-hands email on Day 1 for 450 staff, flooding Slack with UX confusion and edge-case PDF failures that permanently burn internal trust.
- **Production Rule:** Launch via a structured 2-Week Friendly Pilot behind tenant feature flags for 15 named frontline champions across US and Germany, run daily 15-minute triage huddles, convert every real PDF failure into a new Golden Eval case, and track actual confirmed rate cards rather than vanity login counts.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design Meridian Global's 2-Week Friendly Pilot playbook (`docs/PILOT_PLAYBOOK.md`): define our 15-user cohort across US + Frankfurt (Procurement, AP, Legal), 3 real adoption KPIs (confirmed rate cards, verified overcharges caught, weekly repeat usage), daily 15-minute bug triage protocol, and automatic conversion of pilot edge cases into `evals/golden_suite`.
```

### Architecture / InfoSec Review Question

> What concrete exit criteria must our 15-user pilot hit at Day 14 before we flip feature flags on for all 450 Meridian employees?

### Drop-In `AGENTS.md` Rule

- **S15-25:** Always roll out internal corporate apps through a feature-flagged 2-week friendly pilot with named champions, daily bug triage, and strict exit metrics before company-wide launch.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Welcome To Phase 5: Why Soft Openings Beat Big-Bang All-Hands Launches

**Clara:** Welcome to Phase Five of our Meridian Global Capstone! All twenty-two pre-flight switches stand green! Watch the classic launch mistake builders make right here: emailing all 450 Meridian staff on Monday morning! One weird German scanned PDF table or confusing button label triggers fifty grumpy Slack threads and permanently kills trust!

**Sam:** Hold this mental model: A Chef Hosting A Quiet Two-Week Soft Opening For Fifteen Honest Regulars BEFORE Inviting Four Hundred Fifty Guests On Grand Opening Night! We flip Meridian's tenant feature flags on strictly for fifteen frontline champions first!

### Act 2: Selecting Our 15-Person Pilot Cohort Across US & Frankfurt

**Sam:** Pick your pilot cohort intentionally, NEVER just friendly tech fans! We onboard six Procurement buyers split between Chicago and Frankfurt, five Finance AP analysts, two Legal counsel, and two FP&A partners! Together they own Meridian's top one hundred fifty highest-spend supplier contracts!

**Clara:** Skip forty-slide training decks! Run one crisp twenty-minute live kickoff where every champion uploads TWO real contracts straight into production, verifies highlighted rate cards, and asks Legal Search one live question!

### Act 3: What Real Users Break In Week 1 (And Why Watching Over Shoulders Is Gold!)

**Clara:** Spend thirty minutes sitting beside pilot buyers watching them click without interrupting! In week one, real Meridian contracts immediately expose three priceless things zero mock files caught! First: one German logistics vendor splits rate tables across page breaks! Second: European freight tiers use comma decimals (`1. 450,00 EUR`)! Third: Procurement wants drag-and-drop upload for ten renewals at once instead of clicking one by one!

**Sam:** We fix all three inside forty-eight hours and anonymize those tricky split-table pages into `evals/golden_suite` as Cases Sixty-One through Sixty-Three! Pilot buyers immediately notice their real feedback shipping live the same week!

### Act 4: First Hard Dollars Caught On Day 9 (Proving Real Value Early!)

**Sam:** By Day Nine of our friendly pilot, hard verified money already hits our `dbt` Gold mart! Meridian flags ONE forgotten ninety-day warehouse software auto-renewal worth 95,000 dollars. It also catches two repeated freight fuel surcharges exceeding contracted caps by 47,000 dollars, totaling 142,000 dollars co-signed live by FP&A!

**Clara:** Notice we never brag about vanity login counts! We report three hard pilot metrics: 148 of 150 contracts confirmed, math error rate at zero point one percent, and 142,000 dollars verified in fourteen days! That sits miles under our two-percent CFO Kill Gate!

### Act 5: Daily 15-Minute Triage & Day-14 Go/No-Go Gate

**Clara:** Every morning at nine AM during those two weeks, Sam, Engineering, and FP&A run a fifteen-minute daily triage huddle! They review all five SLO alerts, DLQ depth, and live pilot feedback, clearing every single Day-Fourteen exit metric green!

**Sam:** Before flipping flags on for all 450 Meridian employees, we invite Legal, InfoSec, Finance, and Operations into our staging room for a Half-Day Corporate Red-Team Bash! Every single pilot champion agrees the tool saves real hours weekly and catches real cash leaks accurately! Now we put our defenses under fire in staging! That fourteen-day rhythm builds unstoppable confidence across Procurement, AP, and Legal!

### Act 6: Chapter 25 Locked: 15-User Soft Open Delivers $142K & 3 New Golden Evals

**Clara:** Chapter Twenty-Five is locked! Our two-week soft opening delivered 142,000 dollars in verified FP&A savings while catching real-world German PDF quirks quietly before all-hands launch! Next up in Chapter Twenty-Six: running Meridian's Half-Day Corporate Red-Team Bash trying actively to break our own Spend Hub!

**Sam:** Grab Meridian's 2-Week Friendly Pilot Playbook and Day-14 Exit Scorecard inside the Chapter Twenty-Five study guide! See you in Chapter Twenty-Six!
