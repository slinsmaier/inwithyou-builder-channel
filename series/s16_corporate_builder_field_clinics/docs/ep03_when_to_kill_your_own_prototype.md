# S16 Ep 03: Field Clinic 03: Knowing Exactly When To Kill Your Own AI Prototype (Sunk-Cost Cure)

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 1 · Pitching, Politics & Winning Skeptics)  
> **Mental Model:** ER Doctor Knowing When A Temporary Cardboard Splint Must Be Replaced With Real Plaster Cast  
> **Target Runtime:** ~4.4 min

---

## 1. The Workplace Incident

Builders fall emotionally in love with their weekend AI prototypes and spend months duct-taping broken foundations. Clara and Sam share the 4 objective signals telling you when to throw code away cleanly and rebuild or sunset.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Treating a quick weekend vibe-coded demo as production scaffolding and piling band-aids onto broken schemas, missing auth, and untestable spaghetti for months.
- **Production Rule:** Audit every prototype honestly before scaling past 10 users against 4 crisp Kill-or-Rebuild tests: (1) Zero real user pull after 14 days, (2) Missing SSO/RLS/schema bedrock requiring >50% rewrite, (3) Off-the-shelf SaaS solves 90% cheaper, or (4) AI accuracy stays stuck below business kill threshold.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit my current internal prototype honestly against 4 Keep-vs-Rebuild-vs-Sunset gates: real weekly user pull, foundational auth/Postgres/test hygiene, Buy-vs-Build TCO, and golden accuracy floor. Recommend clearly whether to harden, cleanly rewrite from our Golden Starter, or sunset.
```

### Architecture / InfoSec Review Question

> Is hardening this weekend prototype actually faster than extracting its proven UX lessons and rebuilding cleanly on our pre-cleared Golden Template?

### Drop-In `AGENTS.md` Rule

- **S16-03:** Never defend fragile prototype code out of sunk-cost pride; extract the validated business spec and cleanly rebuild on a secure starter template (or sunset) whenever core auth, schema, or user pull fails.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Cardboard Splint Trap: Why Prototypes Are Built To Learn, Not To Last

**Clara:** Welcome to Clinic Three! You spent two exciting weekends building a slick prototype in an AI IDE. Everybody clapped on Zoom! Now three weeks later, every tiny edit breaks two old screens and InfoSec flags twelve security holes! Yet you feel sick thinking about throwing your code away!

**Sam:** Hold this mental model: A Paramedic's Cardboard Splint Stabilizing An Arm For Ten Minutes Before Hospital Doctors Fit A Real Cast! Your prototype SUCCEEDED! Its entire job was proving user demand fast, NOT surviving five years in production!

### Act 2: Signals 1 & 2: Zero Unprompted User Pull OR Broken Security/Schema Bedrock

**Sam:** Apply four cold, objective Clinic tests! Signal One, Sunset: if fifteen pilot staff stop opening the tool once you stop reminding them in Slack for fourteen days, kill the project proudly! You just saved your company a hundred thousand dollars in dead maintenance! Signal Two, Rebuild: if the prototype used local SQLite, `localStorage` auth, no foreign keys. Zero tests, trying to retrofit `FORCE RLS` takes TWICE as long as starting clean!

**Clara:** Here is the secret veteran builders know. Building Version Two on a clean Golden Starter Template ALWAYS takes one-quarter the time of Version One because all the messy product discovery is already solved!

### Act 3: Signals 3 & 4: Commodity SaaS Exists OR AI Accuracy Plateaus Below Safe Floor

**Clara:** Now check Signals Three and Four! Signal Three: during discovery, you realize a vetted vendor your company already pays for ships ninety percent of this workflow out of the box! Kill your custom build cleanly and turn on the vendor feature! Signal Four: after two disciplined rounds of deterministic verifiers and prompt fixes, AI accuracy STILL plateaus below your CFO Kill Gate! Pull the plug honestly!

**Sam:** Executives RARELY punish someone who spends five thousand dollars to disprove a bad bet in thirty days! They punish teams who hide weak results for nine months!

### Act 4: The 1-Page Sunset Or Clean-Rebuild Memo (Save Every Lesson Permanently!)

**Sam:** Write a crisp half-page Decision Memo whenever you kill or rebuild! Document what users loved, why the demo code gets retired cleanly. Whether the team moves to a clean Golden Starter rebuild, an off-the-shelf vendor, or a clean sunset! Archive the old repo read-only and delete staging cloud resources the exact same afternoon!

**Clara:** Deleting dead prototypes keeps cloud bills clean and frees your brain immediately for the next genuinely high-ROI bottleneck! Picture the hardest objection when you propose killing a messy prototype. Your own sponsor says, 'We already spent six weeks building this demo, so why throw away working software? ' Use the Cardboard Floorplan analogy right in the meeting. 'We did not waste six weeks. Those six weeks proved the exact three screens users love and saved us six months of building the wrong product. Keeping the learning while discarding fragile prototype plumbing is how we reach production safely in three weeks instead of fighting fires for a year. '

### Act 5: Why Killing Your Own Bad Bet Makes Leadership Trust Your Next Pitch 5x More

**Clara:** Think about what your CFO learns the day you proactively cancel a weak pilot at Day Thirty. 'This builder guards company capital like their own money! ' The very next time you walk in recommending a build, leadership trusts your judgment instantly! Before you archive the prototype repo, write a crisp ten-bullet Lessons Learned spec inside your new repository. Capture the exact workflow order, the two buttons nobody clicked, and the three ugly edge cases users hit during pilot sessions. That ten-bullet spec lets your clean rebuild inherit every ounce of real business insight with zero legacy bugs.

**Sam:** Fall in love with solving the business problem, NEVER with disposable weekend code!

### Act 6: Clinic 03 Prescribed: Keep The Lessons, Kill Broken Code Without Ego!

**Clara:** Clinic Three prescription locked! Treat prototypes like cardboard splints: keep every validated lesson, toss fragile code cleanly, and earn massive CFO trust! Next up in Clinic Four: seven razor-sharp questions that expose fake enterprise AI vendor demos in ten minutes flat!

**Sam:** Grab our Keep-vs-Rebuild-vs-Sunset 1-page decision scorecard inside the Clinic Three study guide! See you in Clinic Four!
