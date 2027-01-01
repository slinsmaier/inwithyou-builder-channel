# S16 Ep 07: Field Clinic 07: Saying No To A VP's Pet Feature Without Losing Political Capital

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 1 · Pitching, Politics & Winning Skeptics)  
> **Mental Model:** Airline Cargo Weight Limit Where Adding One Extra Crate Requires Choosing Which Crate Stays Behind  
> **Target Runtime:** ~4.3 min

---

## 1. The Workplace Incident

You are two weeks from pilot launch when an enthusiastic VP says 'Love it! Let us also add Slack approvals, Salesforce sync, and a custom PDF editor before launch!' Clara and Sam teach the Zero-Friction Trade-Off Menu that protects V1 dates effortlessly.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Either nodding 'sure!' to every mid-sprint executive wish (delaying launch by 3 months) OR saying a blunt 'No, out of scope' that creates political friction.
- **Production Rule:** Never say flat 'No', say 'Yes, AND here is the exact trade-off menu!' Offer Option A (keep Feb 15 launch capturing cash now, slot pet feature #1 in V2) vs Option B (add pet feature today, move launch to March 20 or drop Feature X) and let the executive choose openly.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Draft a polite, executive-ready 'V1 Scope Trade-Off Reply' for a mid-sprint VP request: validate the feature enthusiastically, park it visibly at the top of the V2 Backlog, and present two crisp options (Option A: Keep V1 Launch Date vs Option B: Slip Date / Swap Scope) so leadership owns the trade-off.
```

### Architecture / InfoSec Review Question

> Does adding this new integration mid-sprint require fresh OAuth scopes, threat-model updates, and new security sign-off that push our pilot launch date?

### Drop-In `AGENTS.md` Rule

- **S16-07:** Protect V1 launch dates from feature creep using a 2-option Trade-Off Menu ('Yes in V2 keeping Feb 15' vs 'Yes in V1 moving to March 20 + delta InfoSec') rather than flat refusals or silent scope bloat.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Week-4 Ambush: 'Just One Quick Addition Before Pilot Launch!'

**Clara:** Welcome to Clinic Seven, closing out Block One! You are ten days away from launching your crisp sixty-day pilot! During a quick preview, an enthusiastic VP lights up and says: 'This is awesome! Before Monday, can you just add live Salesforce writeback and custom Excel exports too? ' Saying yes silently kills your launch; saying blunt 'No' sparks office politics!

**Sam:** Hold this mental model: An Airline Cargo Pilot Showing The Exact Max Takeoff Weight! Nobody argues with physics! If you want to load one extra heavy crate, you simply ask which crate stays behind or which later flight you prefer!

### Act 2: Never Say 'No', Say 'Great Idea! Let Us Put Both Options On The Table!'

**Sam:** Replace defensive 'No' with a crisp two-option Trade-Off Menu! Say warmly: 'Love that Salesforce idea, let us log it straight at the top of our V2 list! We have two clean paths. Option A: ship V1 on Monday capturing our renewal leak right now, and kick off Salesforce in Week Three. Option B: add Salesforce to V1, run a fresh InfoSec OAuth review, and shift launch out four weeks to March twentieth. Which do you prefer? '

**Clara:** Nine times out of ten, the VP immediately smiles and picks Option A! Why? Because you made the hidden security review and calendar cost visible without ever acting territorial!

### Act 3: Make The Hidden Security & Testing Tax Visible (It Is Never 'Just 1 Button')

**Clara:** Notice the smart move hidden inside Option B: name the invisible security iceberg! Business leaders often assume an AI coding IDE builds a Salesforce button in thirty minutes! Calmly show the full reality: three days of code, two days of idempotency tests, PLUS two weeks for InfoSec to approve a brand-new production CRM write token!

**Sam:** Putting their request visibly at Slot One of our public `V2_ROADMAP. md` makes executives feel heard AND keeps your V1 launch train departing right on time!

### Act 4: What If The VP Actually Picks Option B? Get The New Date In Writing!

**Sam:** What about the one time out of ten when the VP genuinely says 'Actually, Salesforce is worth waiting four weeks! ' Great, you STILL win! Update your one-page Pilot Charter date cleanly in writing and send a quick recap to the CFO so nobody thinks you slipped silently!

**Clara:** The ONLY fatal sin is absorbing new features while keeping the old deadline, because teams inevitably cut tests, RLS checks, and error handling to survive! Let us rehearse what happens when the VP pushes back on your two-option trade-off and says. 'Can we just have both the original February fifteenth date AND the new Salesforce writeback? ' Stay completely warm and steady. Say, 'We can pull Salesforce writeback into February fifteenth if we swap out one equal-sized feature from Version One, like automated executive PDF exports. Which of the two delivers bigger cash impact for your Q1 target? '

### Act 5: Block 1 Complete: You Now Navigate Enterprise Politics Like A Principal!

**Clara:** Block One is complete! You now handle IT pushback, CFO budgeting, sunk-cost prototypes, vendor demo hype, shadow confessions, buzzword VPs, and scope creep like a veteran executive! Notice the quiet magic of that response. You never play bad cop, and you never silently accept hidden overtime that destroys quality tests. Keep a visible V2 Parking Lot table right at the top of your weekly status note with the VP's exact requested items ranked one through five. Executives relax immediately when they see their ideas captured visibly with a firm post-launch slot.

**Sam:** Next up in Block Two: hands-on AI Coding IDE Rescue Clinics, starting with Clinic Eight when your coding agent keeps breaking features that worked ten minutes ago!

### Act 6: Clinic 07 Prescribed: Validate, Park In V2, Present Two Clean Options!

**Clara:** Clinic Seven prescription locked! Respect the cargo weight limit, park great ideas visibly in V2, and let executives pick between Option A and Option B! See you in Clinic Eight to rescue your AI coding IDE!

**Sam:** Grab our copy-paste 2-Option Trade-Off Email inside the Clinic Seven study guide! See you in Block Two!
