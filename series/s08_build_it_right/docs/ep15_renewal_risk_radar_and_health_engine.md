# S08 Ep 15: Blueprint 15: Customer Renewal Risk Radar & Account Health Engine

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Production AI & Operations Blueprints)  
> **Mental Model:** The Maritime Weather Buoy Tracking Storms 90 Days Before Landfall  
> **Target Runtime:** ~5.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A $600K enterprise customer marked 'Green' in Salesforce cancels 14 days before renewal because product usage plunged 65%, two P1 tickets stayed open, and their champion left two months ago. Clara and Sam architect a Customer Renewal Risk Radar: deterministic warehouse health vital signs first, Flash-tier call-note risk synthesis anchored to verbatim timestamps, zero speculative panels on missing data, Dual-Surface $0 weekly cron alerts, and 90/60/30-day renewal playbooks.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders rely on subjective CSM 'Green/Yellow/Red' gut feelings or opaque black-box ML/LLM churn scores with zero explanation, rendering empty speculative cards when call transcripts are missing and firing noisy unverified Slack alarms.
- **Production Rule:** Anchor account health in transparent, deterministic warehouse vital signs first (30d usage drop, open P1 tickets, champion bounce, overdue invoices), layer quote-anchored Flash AI summaries strictly when recent calls exist (hiding the qualitative panel cleanly when absent), deliver weekly $0 deterministic cron digests via Dual-Surface locks, and trigger 90/60/30-day renewal playbooks.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold our Customer Renewal Risk Radar: read-only warehouse mart computing deterministic health vital signs (usage_delta_30d, open_p1_count, overdue_cents, champion_active, days_to_renewal) with explicit grain tests, optional Enterprise ZDR Flash qualitative risk extractor anchored to verbatim call quotes + timestamps (hiding the panel cleanly if zero calls exist), Dual-Surface $0 weekly Monday risk digest behind two-gate delivery, and CSM playbook action tracking.
```

### Architecture / InfoSec Review Question

> Why did this account flip from Green to Red this morning, can a VP click straight to the exact telemetry drop and customer quote proving why, and what stops the bot from emailing clients directly?

### Drop-In `AGENTS.md` Rule

- **S08-15:** Ground customer health radars in explainable deterministic warehouse telemetry first, anchor qualitative AI risk signals strictly to verbatim timestamps while hiding empty panels, run scheduled executive risk digests via $0 deterministic Dual-Surface cron, and keep every customer outreach human-owned.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [release_radar_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/always_on_agents/release_radar_agent) — Dual-surface deterministic zero-token scheduled alerting paired with interactive read-only chat
- [earnings_call_analyst_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent) — Boilerplate filtering, quote-anchored playback timestamps, and hiding unresolved panels

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: The 'Green' $600K Account That Quietly Cancelled

**Clara:** Welcome to Episode Fifteen of Build It Right! Today we architect a revenue-saving Customer Success powerhouse. A Customer Renewal Risk Radar and Account Health Engine, combining Dual-Surface zero-token cron. Quote-anchored call analysis inspired by Shubham Saboo's Awesome LLM Apps repo.

**Sam:** Last quarter a six-hundred-thousand-dollar enterprise client sat marked bright GREEN in Salesforce all spring! Fourteen days before renewal, their new VP emailed a cancellation notice! When Leadership dug in, weekly active users had dropped sixty-five percent, two P1 bugs sat stale, their champion had left two months ago. Nobody connected all four dots!

**Clara:** Picture our mental model: A Maritime Weather Buoy Measuring Hard Barometric Drops Ninety Days Before A Hurricane Hits Shore! Subjective gut-feel colors lie. Objective sensor drops plus verbatim customer quotes give Customer Success ninety calm days to save the account!

### Act 2: Layer 1: Explainable Deterministic Telemetry Comes First (Zero Black Boxes)

**Clara:** Never show an executive a mysterious 'Churn Score: 73' without proof! Build one canonical read-only warehouse mart at strict account_id grain computing five hard, explainable vital signs nightly. 30-day active-user drop, open P1 escalations, invoices overdue past thirty days, executive champion email bounce or LinkedIn departure. Exact days remaining until renewal notice window!

**Sam:** Deterministic SQL turns those five hard signals into exact reason chips: 'Usage -65% · 2 Open P1s · Renewal in 82 Days! ' Every VP instantly understands WHY an account flipped Amber or Red in two seconds flat!

**Clara:** Filter out holiday weeks cleanly using rolling fourteen-day comparisons! You do NOT want thirty false Red churn alerts on December twenty-sixth simply because client employees took Christmas week off.

### Act 3: Layer 2: Quote-Anchored Call Synthesis & Hiding Unresolved Panels

**Sam:** Numbers miss one huge risk: what if usage still looks okay, yet the buyer mentioned 'our CFO is reviewing vendor consolidation' on Tuesday's QBR call? How do we add AI call signals cleanly without hallucinating on quiet accounts?

**Clara:** Steal all three rules from Shubham Saboo's Earnings Call Analyst Agent! First, filter out small-talk greetings before running our Enterprise ZDR Flash extractor. Second, anchor every qualitative risk chip ('Competitor Mentioned' or 'Budget Freeze') strictly to a verbatim quote plus exact audio timestamp! Third, apply Invariant Twelve: if an account had ZERO recorded calls in sixty days, cleanly HIDE the qualitative AI panel. Surface a factual 'No Call In 60 Days' telemetry flag instead of fabricating filler!

### Act 4: Layer 3: Dual-Surface $0 Weekly Executive Radar & 90/60/30 Playbooks

**Clara:** Wire the Monday morning executive Risk Radar using our Dual-Surface pattern from Release Radar Agent! Pure deterministic Python queries the warehouse mart for every account within ninety days of renewal carrying an Amber or Red vital sign. Emailing CS leadership with ZERO cron LLM spend. Strict two-gate delivery auth! Interactive read-only chat lets VPs ask drill-down questions without holding any email-send credentials.

**Sam:** Every Red flag at ninety days opens ONE tracked Save Playbook row in Postgres synced to Salesforce via our Outbox worker. Assign executive sponsor, resolve open P1 bugs, schedule ROI review, and verify weekly check-ins until health returns Green!

**Clara:** Write our objective Radar Health Tier into a dedicated Salesforce custom field like Radar_Health__c instead of overwriting the CSM's own manual status! When both disagree, managers immediately spot blind optimism.

### Act 5: Layer 4: Scoped Portfolio Visibility & Real NRR ROI Tracking

**Sam:** Enforce Okta SSO with portfolio-scoped visibility so CSMs focus on their assigned book. While Execs view regional rollups, display source freshness stamps on every dashboard, keep zero auto-email triggers toward customers. Track Net Revenue Retention lift on flagged-and-saved accounts every single quarter!

**Clara:** Saving ONE six-hundred-thousand-dollar renewal ninety days early pays for your entire internal data and AI engineering program for the year!

### Act 6: AI Default Trap vs. Explainable Renewal Risk Radar

**Sam:** Verify three automated tests in CI. A 40-percent usage drop flips health to Amber with exact reason chip. An account with zero calls hides the qualitative card cleanly with zero hallucinated text. Dry-run Monday digest sends zero outbound emails!

**Clara:** No more day-fourteen renewal heart attacks: just calm ninety-day visibility!

### Act 7: Final Sign-Off: Hard Vitals, Verbatim Quotes, $0 Weekly Radar

**Sam:** Explainable warehouse vital signs, quote-anchored call risk chips, hidden empty panels, zero-token Monday cron digests, and tracked ninety-day save playbooks!

**Clara:** Next is our grand Season One Finale of Build It Right, Blueprint Sixteen. An Enterprise Knowledge Wiki and Permission-Aware Verified RAG Hub uniting every single architectural layer we mastered!
