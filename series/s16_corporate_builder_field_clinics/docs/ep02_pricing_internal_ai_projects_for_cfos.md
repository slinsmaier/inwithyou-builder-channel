# S16 Ep 02: Field Clinic 02: Pricing Internal AI Projects So Finance Never Cuts Your Budget

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 1 · Pitching, Politics & Winning Skeptics)  
> **Mental Model:** Transparent Restaurant Recipe Card Showing Every Ingredient Cost Including Dishwashing  
> **Target Runtime:** ~4.5 min

---

## 1. The Workplace Incident

Builders often pitch '$50/month in OpenAI tokens!' and then shock Finance six months later with hidden OCR, Postgres, SSO, eval, and maintenance bills. Clara and Sam show the clean 5-line Internal AI Budget Table CFOs immediately respect.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Estimating only raw LLM API token fees while hiding managed database hosting, evaluation runs, engineering maintenance, and peak-user variance.
- **Production Rule:** Submit a clean 5-line annual budget table separating One-Time Build, Fixed Infra Floor (Postgres/Cloud Run/Redis), Variable Token Cost (with 3x peak stress buffer), Ongoing Maintenance (20% annual), and Hard Monthly Circuit-Breaker Ceiling.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build a CFO-ready 5-line Budget & Sensitivity Table for my internal AI workflow covering One-Time Build, Fixed Managed Cloud Floor, Variable LLM Tokens (base + 3x heavy-usage stress case), 20% Maintenance Allocation, and Hard Monthly Spend Caps.
```

### Architecture / InfoSec Review Question

> If usage triples during quarter-end close, what exact dollar ceiling stops our monthly cloud and AI bill automatically?

### Drop-In `AGENTS.md` Rule

- **S16-02:** Budget internal AI apps across 5 transparent lines (Build, Fixed Infra, Stress-Tested Tokens, 20% Maintenance, Hard Ceiling) rather than citing token pennies alone.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why '$40 A Month In Tokens!' Destroys CFO Credibility In 10 Seconds

**Clara:** Welcome to Clinic Two! Watch the fastest way to lose your CFO's trust! A builder pitches an internal AI app claiming 'It only costs forty dollars a month in LLM tokens! ' Six months later, cloud hosting, managed Postgres, backups, eval tests. Maintenance total eighteen thousand dollars a year! Finance immediately freezes every future AI pitch!

**Sam:** Hold this mental model: A Transparent Restaurant Recipe Card Pricing Not Just The Raw Steak, Yet Also The Oven Gas, Prep Cook, AND Dishwashing! CFOs rarely reject honest costs; they punish hidden surprises!

### Act 2: Lines 1 & 2: One-Time Build Cost + Fixed Cloud Infrastructure Floor

**Sam:** Put all costs on ONE clean five-line table! Line One: One-Time Build covering pilot setup, security review prep, and golden eval creation. Line Two: Fixed Monthly Infrastructure Floor covering managed Postgres, encrypted S3 storage, Redis queue. Minimum two stateless containers, typically four hundred to eight hundred dollars monthly even when nobody clicks!

**Clara:** Naming your fixed cloud floor up front shows Finance immediately that you understand real enterprise hosting rather than hobby free tiers!

### Act 3: Line 3: Variable Token Unit Economics With A 3x Heavy-User Stress Test

**Clara:** Line Three models variable LLM tokens truthfully! Calculate exact cost per single business workflow, say four cents per uploaded contract using Flash-tier models plus prompt caching! Multiply by expected monthly volume, then ALSO show a three-times heavy-usage stress column so Finance sees the worst-case bill BEFORE approving!

**Sam:** In real companies, your top five percent power users generate half of all AI spend! Showing a three-times stress column proves you already planned for busy quarter-end spikes! Close your CFO pitch by offering an automatic thirty-day Checkpoint Gate right inside the pilot charter. Promise that if verified team hours saved or error reduction misses fifty percent of the conservative target at Day Thirty. You will sunset the pilot cleanly yourself and return unused cloud budget. Finance leaders fund accountable builders who respect capital discipline.

### Act 4: Lines 4 & 5: The 20% Annual Maintenance Rule + Hard Spend Breakers

**Sam:** Line Four wins instant respect from both CFO and VP Engineering: budget twenty percent of initial build effort per year for ongoing maintenance! Model snapshots deprecate, API schemas evolve, and dependencies need security patches! Pretending maintenance equals zero guarantees mid-year budget fights!

**Clara:** Finally, Line Five hands Finance a rock-solid worst-case ceiling. Automated cloud autoscaling caps plus daily Redis AI token breakers guaranteeing total monthly run cost can NEVER breach your pre-approved limit without executive sign-off! Here is the classic Finance Director objection during budget review. 'What stops a rogue employee from hammering this AI tool all Friday afternoon and running up a ten-thousand-dollar surprise invoice? ' Answer in ten seconds without blinking. 'Two hard controls sit in code before any model call fires. First, every employee hits a strict per-user daily call limit. Second, our gateway enforces a hard monthly spend ceiling that pauses non-critical AI routes at eighty percent budget. '

### Act 5: Pair Your 5-Line Cost Table Directly With Payback Months & Kill Date

**Clara:** Now place your honest five-line TCO right beside your FP&A-verified cash target! Even fully loaded at twenty-four thousand dollars a year, catching one ninety-thousand-dollar vendor renewal pays back the ENTIRE year in ninety days! Then hand Finance a second gift nobody else brings: a one-page Unit Economics tracker updated automatically every Monday morning. It shows exact dollars spent on cloud and tokens right next to verified hours saved and dollars recovered. When the CFO can audit real ROI per dollar spent every week, funding Phase Two takes five minutes instead of three months.

**Sam:** Once Finance books all five lines cleanly into the department forecast, nobody ever pulls your plug in Q3!

### Act 6: Clinic 02 Prescribed: 5 Honest Lines, 3x Token Stress & Hard Dollar Caps!

**Clara:** Clinic Two prescription locked! Hand Finance the full five-line recipe card with fixed hosting, three-times token stress, maintenance, and hard caps! Next up in Clinic Three: knowing the exact moment to throw your own AI prototype away instead of sinking six more weeks into a dead end!

**Sam:** Grab our 5-Line CFO AI Budget spreadsheet template inside the Clinic Two study guide! See you in Clinic Three!
