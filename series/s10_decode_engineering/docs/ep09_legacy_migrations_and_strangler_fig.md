# S10 Ep 09: Why Legacy Migrations Drag On (And The Strangler Fig Escape Hatch)

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** Replacing Subway Tracks While Trains Keep Carrying Commuters  
> **Target Runtime:** ~5.1 min

---

## 1. The Workplace Incident

A company announces a '6-month Big Bang migration' off an aging 12-year-old billing system; 18 months later, the cutover weekend has been postponed four times while teams still run both systems in exhaustion. Clara explains why Big Bang cutovers fail and teaches business leaders the Strangler Fig pattern, dual-run reconciliation ledgers, and feature-freeze discipline.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Executives fund a 'Big Bang Cutover Weekend' trying to rebuild 100% of a 10-year legacy system from scratch while stakeholders keep adding brand-new features to the old system.
- **Production Rule:** Execute migrations via the Strangler Fig pattern: place a routing facade in front of the legacy app, peel off ONE high-value vertical workflow at a time, shadow-test and reconcile old vs. new outputs down to the penny before shifting traffic, freeze non-critical legacy features, and explicitly schedule legacy retirement milestones.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design a zero-downtime Strangler Fig migration plan replacing our legacy workflow: (1) break the system into 4 independent vertical slices ordered by risk/value, (2) place a clean routing layer in front of legacy endpoints, (3) add a dual-run shadow reconciliation ledger comparing old vs. new outputs automatically, and (4) define exact cutover, rollback, and legacy retirement exit criteria per slice.
```

### Architecture / InfoSec Review Question

> If Slice 1 of our migration hits a subtle edge case after switching 25% of traffic, can we route back to the legacy path in 60 seconds without losing or double-writing customer records?

### Drop-In `AGENTS.md` Rule

- **S10-09:** Never plan a Big Bang cutover weekend for a multi-year legacy system: slice migrations via the Strangler Fig pattern behind a routing facade, verify parity with dual-run reconciliation ledgers, freeze legacy feature sprawl, and retire old slices explicitly.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Month 18 Of The '6-Month Big Bang Migration'

**Clara:** Welcome to Episode Nine of Decode Engineering! Every scaling company eventually hits a dreaded milestone: migrating off a ten-year-old legacy billing, CRM, or operations platform. Today we decode why legacy migrations notoriously drag on for years, and the one pattern that makes them finish cleanly!

**Sam:** Tell me if you have seen this exact movie! Leadership funds a six-month Big Bang rebuild to replace an aging billing tool on Labor Day weekend. Month six arrives: fifty hidden edge cases appear, so cutover slips to January. Then Sales demands three new discount rules on the OLD system while Engineering tries to hit parity on the NEW system. Month eighteen arrives, zero users have moved, and everyone is exhausted!

**Clara:** Picture our mental model: Replacing Subway Tracks While Trains Keep Carrying Commuters Every Single Day! Nobody shuts down an entire city's subway for two years to swap every rail at once. You swap ONE station spur at a time, test trains quietly at night, shift riders smoothly, and tear down the old rusty spur!

### Act 2: Why 'Big Bang Cutover Weekends' Almost Always Fail

**Sam:** On a project Gantt chart, a clean Big Bang cutover weekend looks SO tidy! Why do veteran architects practically break out in hives whenever someone proposes one?

**Clara:** Three physics killers! First, ten-year-old legacy systems hide hundreds of undocumented business quirks nobody remembers until real customer traffic hits them! Second, you learn ZERO real production lessons for twelve months until one terrifying cutover weekend where rollback is nearly impossible! Third, chasing a moving target while the business still requests changes on the old platform turns 100 percent parity into a finish line that keeps running away!

**Sam:** Plus every twelve-year-old database hides ten thousand dirty rows: customers with missing countries, duplicate tax IDs, and cancelled subscriptions still marked active! You only discover that mess when you slice early.

### Act 3: The Escape Hatch: The Strangler Fig Pattern In 4 Steps

**Clara:** Enter the Strangler Fig pattern, named after vines that gently grow around an old tree until they replace it completely! Step One: place a thin routing layer in front of the legacy app. Step Two: pick ONE clean vertical slice, like Invoice PDF Generation or Self-Serve Renewals, and build ONLY that slice in the new system!

**Sam:** Step Three is pure gold: run Shadow Dual-Run mode for two weeks! Every real request runs through the old system AND silently replays through the new slice, logging any single-cent mismatch into a reconciliation diff table! Once mismatches hit ZERO for seven straight days. Step Four flips the router from 10 percent to 100 percent of traffic, with a 60-second instant rollback switch!

**Clara:** Pick Slice One strategically: choose a clear, painful workflow that proves your new stack and shadow ledger cleanly, NOT the single gnarliest tax engine in the building! Early confidence fuels the entire multi-quarter move.

### Act 4: The Executive Secret: Freeze Scope & Celebrate Turning Off Old Iron

**Sam:** Watch out for the famous Strangler Fig trap too! Many companies migrate eighty-five percent of workflows, declare victory, move engineers onto shiny new features. End up paying to maintain BOTH systems for five extra years!

**Clara:** Business leaders control three levers engineers cannot! Lever One: enforce a strict feature freeze on the old platform (bug fixes only! ). Lever Two: explicitly kill the twenty percent of ancient legacy features only two accounts used five years ago instead of wasting four months rebuilding dead code! Lever Three: throw a real team celebration ONLY when the old server actually powers down!

**Sam:** Track ONE simple burndown bar for executives: '4 of 7 workflows shifted, 78% of traffic on new platform, target legacy shutoff October 15. ' Clear traffic percentages beat vague '85% code complete' status updates every time!

### Act 5: AI Default Trap vs. Sliced Zero-Downtime Modernization

**Clara:** Even with AI coding agents accelerating code translation, NEVER let AI tempt you into a Big Bang rewrite! Use AI to extract hidden business rules and write characterization tests around ONE slice at a time, then verify parity cleanly with shadow reconciliation!

**Sam:** Delivering Slice One live to real users in week six builds unstoppable executive trust while eliminating every ounce of cutover weekend terror!

### Act 6: Slice Thin, Shadow Reconcile, Freeze Old Iron, Shut It Down

**Sam:** Replace one track spur at a time behind a clean router, verify zero penny drift in shadow mode, freeze old features. Celebrate powering off the legacy box!

**Clara:** Grab our Episode Nine Migration Playbook! Next in Episode Ten: how AI coding tools are permanently redrawing the boundary between Product, Operations, and Software Engineering!
