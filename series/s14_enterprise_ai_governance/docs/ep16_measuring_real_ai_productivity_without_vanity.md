# S14 Ep 16: Measuring Real Org-Wide AI Productivity Without Vanity Metrics

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 4 · Org Design, Training & Red-Teaming)  
> **Mental Model:** Emergency Room Measured On Patient Recovery Speed, Never How Many Forms Nurses Printed  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

Leaders celebrate '40,000 prompts sent this month!' and '2x more lines of code generated!', yet customer ticket queues, release cycle times, and invoice close speed did not budge an inch. Clara and Sam swap vanity AI counts for 4 outcome-driven productivity scorecards.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Reporting vanity activity numbers like total prompts sent, AI lines of code accepted, or registered licenses. rewarding bloated codebases and noisy busywork while actual business cycle times stay flat.
- **Production Rule:** Track a balanced 4-quadrant AI Outcomes Scorecard: (1) Business Cycle Time (quote-to-close, ticket resolution, month-end close days), (2) Engineering Delivery Health (DORA deployment frequency + change failure rate, NOT raw lines of code), (3) Quality & Rework Rate (bugs, escalations, human edit distance), and (4) Repeat Weekly Retention across approved ZDR tools.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Replace our vanity AI usage dashboard ('prompts per user' and 'lines generated') with an Executive AI Outcomes Scorecard tracking real business cycle times, DORA reliability metrics, human rework/defect rates, and repeat weekly retention across Finance, Support, Sales, and Engineering.
```

### Architecture / InfoSec Review Question

> When AI coding tools double raw code output, are our production defect rate and PR review bottleneck improving alongside it. or quietly piling up technical debt?

### Drop-In `AGENTS.md` Rule

- **S14-16:** Never judge AI ROI by prompt volume or lines of code generated; track business cycle time, change failure rate, human rework rate, and repeat weekly retention together.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: 40,000 Prompts Sent, 2x Lines Of Code. And Zero Faster Delivery

**Clara:** Welcome to Episode Sixteen! Look at the vanity dashboard sitting in half of Fortune 500 board packs! It brags: 'Our team sent 42,000 AI prompts and wrote twice as many lines of code!' Then someone checks actual operations: customer ticket wait times barely moved, quarter-end close still takes nine days, and production bugs actually ticked UP!

**Sam:** Hold this mental model: An Emergency Room Measured On Real Patient Recovery Speed, Never How Many Clipboard Forms Nurses Printed! Goodhart's Law strikes fast: reward prompt counts or raw lines of code, and people will happily generate bloated noise all day!

### Act 2: Why 'Lines Of Code' And 'Prompt Counts' Actively Backfire

**Sam:** Watch why measuring 'AI lines of code' backfires in engineering! Generating five hundred verbose lines instead of forty clean ones makes the vanity chart shoot up while flooding senior reviewers with giant Pull Requests! Coding speed jumped twenty percent while PR review queue time doubled. net delivery slowed DOWN!

**Clara:** Same trap in Sales and Support! Drafting ten sloppy AI emails that get ignored. or fast AI replies that trigger angry follow-up tickets. looks busy on activity counts while hurting real conversion and retention!

### Act 3: The 4-Quadrant AI Outcomes Scorecard Every Leader Should Track

**Clara:** Replace vanity counters with a balanced Four-Quadrant Outcomes Scorecard! Quadrant One: End-to-End Business Cycle Time. days to close month-end books, hours from customer ticket to verified resolution, or days from RFP arrival to finished bid! Quadrant Two: Quality & Rework. production change-failure rate, ticket reopen rate, and percentage of AI drafts accepted without heavy rewrite!

**Sam:** Quadrant Three is Repeat Weekly Retention: what percent of licensed employees still use the tool three-plus days a week sixty days after novelty wears off! Quadrant Four is Cost Per Completed Outcome. ensuring speed gains stay strongly net-positive against seats and tokens! Compare active weekly users side by side with department cycle-time trends so leadership sees immediately which workflows truly move the needle!

### Act 4: Department-Specific Real Metrics (Sales, Finance, Support & Eng)

**Sam:** Give every department ONE clean real-world ruler! Engineering tracks DORA lead-time-to-production paired with change-failure rate! Support tracks true first-contact resolution with zero seven-day reopens! Legal tracks NDA turnaround hours! Finance tracks monthly close days with zero reconciliation breaks!

**Clara:** Always pair EVERY speed metric with a twin quality guardrail! Faster close days mean nothing if audit errors rise; faster ticket replies mean nothing if customer satisfaction dips! Publish those four team rulers monthly in plain English so every builder understands exactly how value gets measured!

### Act 5: Using Seat Telemetry Smartly: Reclaim Unused Licenses At Day 60

**Clara:** Never use individual prompt logs to micromanage or rank employees. that destroys psychological safety overnight! Use aggregate seat telemetry strictly for two healthy jobs! Spot departments needing Builder Guild coaching, and reclaim zero-usage seats after sixty days to stop paying for shelfware!

**Sam:** Reclaiming thirty percent of dormant shelfware seats easily funds API budgets for your power builders shipping real end-to-end automation! Review your four-quadrant Outcomes Scorecard right beside quarterly OKRs so leadership ties every AI platform dollar directly to measurable customer speed and quality! Clear rulers align every department cleanly!

### Act 6: Takeaway: Measure End-To-End Cycle Time, Quality & Repeat Retention

**Clara:** Lock in Episode Sixteen! Throw away prompt counts and raw lines of code! Measure end-to-end business flow paired with quality guardrails, repeat weekly retention, and cost per outcome! Next up in Episode Seventeen: Global Data Residency, EU/UK cross-border transfers, and Sovereign Cloud AI!

**Sam:** Download our 4-Quadrant AI Outcomes Scorecard template inside the Episode Sixteen study guide!
