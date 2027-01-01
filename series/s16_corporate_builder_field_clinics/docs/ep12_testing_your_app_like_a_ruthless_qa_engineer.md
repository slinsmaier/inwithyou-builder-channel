# S16 Ep 12: Field Clinic 12: 6 Non-Coder Smoke Tests That Catch 90% Of AI Bugs Locally

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 2 · AI Coding IDE & Prompt Rescue Clinics)  
> **Mental Model:** Bridge Safety Inspector Driving Six Overloaded Trucks Across Before Opening Day  
> **Target Runtime:** ~4.2 min

---

## 1. The Workplace Incident

You do not need to know code to test like a world-class QA engineer! Clara and Sam walk through 6 brutal five-minute browser tests every corporate builder should run locally before inviting a single colleague.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Testing only one polite happy path in Chrome with clean English text, letting real users crash the app five minutes into the executive demo.
- **Production Rule:** Run the 6-Truck Non-Coder QA Checklist locally in 5 minutes before every demo: (1) Hard Refresh & Incognito Logout test, (2) Rapid Double-Click test, (3) Empty / Huge / Weird-Character input test, (4) DevTools URL-ID Swap (IDOR) test, (5) Offline / Throttled Network timeout test, and (6) Container Restart durability test.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before I demo this app, help me run and automate 6 ruthless QA smoke checks: incognito auth redirect (`401`), rapid double-submit deduplication (`Idempotency-Key`), weird/empty/oversized inputs (`400`), cross-user URL ID swap (`403`), network offline banner UX, and full server restart data survival.
```

### Architecture / InfoSec Review Question

> Have we tested what happens when a user double-clicks submit on slow Wi-Fi, swaps a URL ID in incognito, or uploads an empty/malformed file?

### Drop-In `AGENTS.md` Rule

- **S16-12:** Run 6 plain-English QA stress checks (Incognito/Refresh, Double-Click, Ugly/Empty Input, URL-ID Swap, Slow-Network Timeout, and Restart Durability) before every executive demo or pilot.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Happy-Path Clicking Misses Every Bug Your Boss Will Hit In 30 Seconds

**Clara:** Welcome to Clinic Twelve! Here is a huge secret senior engineers love: you do NOT need to write code to be a devastatingly effective QA tester! In fact, business builders often test BETTER than developers because you know the messy habits of real office workers! Run these six five-minute tests before every single executive demo!

**Sam:** Hold this mental model: A Bridge Inspector Driving Six Heavy Overloaded Trucks Across A Brand-New Bridge BEFORE Letting Commuters Drive Over! Better to find one loose bolt calmly alone than live on Zoom with the CFO!

### Act 2: Trucks 1 & 2: The Incognito Refresh Test & The Manic Double-Click Test

**Sam:** Truck One, Incognito & Hard Refresh: copy an internal record URL, paste it into a brand-new Chrome Incognito window! Does it force corporate login (`401`) or accidentally flash private data? Then press hard refresh mid-form! Truck Two, Manic Double-Click: click your main 'Approve' or 'Submit' button five times fast! Does the button lock instantly and create strictly ONE database row, or duplicate five charges?

**Clara:** Roughly eighty percent of fresh AI-built apps create duplicate rows on Truck Two until you demand `Idempotency-Key` locks and disabled-in-flight spinners!

### Act 3: Trucks 3 & 4: The Ugly Input Torture Test & The URL-ID Swap (IDOR) Test

**Clara:** Truck Three, Ugly Input Torture! Submit completely blank forms, negative dollar values like minus five hundred, a two-hundred-character German vendor name with umlauts, and an empty text file renamed `. pdf`! Your app must show calm plain-English errors, NEVER a white crash screen! Truck Four, URL-ID Swap: log in as User B, paste User A's record ID straight into the address bar, and confirm you get a clean HTTP `403`!

**Sam:** Editing one number in the browser address bar takes five seconds and immediately catches the number-one InfoSec vulnerability in corporate software!

### Act 4: Trucks 5 & 6: The Airport Wi-Fi Throttle Test & The Server Restart Test

**Sam:** Truck Five, Airport Wi-Fi: open Chrome DevTools Network tab, flip the dropdown to 'Offline,' and click Save! Does your screen lie with a fake green 'Saved! ' checkmark, or render an honest amber retry banner? Truck Six, Server Restart: stop and restart your backend server completely! Log back in, did every created record and uploaded file survive cleanly in Postgres and S3, or vanish from RAM?

**Clara:** Truck Six instantly exposes whether your AI coding agent secretly cheated using an in-memory Python list instead of real PostgreSQL! Let us add one quick corporate bonus check to your ten-minute ruthless QA pass: the Slow Network And Mobile Viewport Test. Open Chrome DevTools, switch network throttling to Slow 3G, and double-click your main Submit or Approve button. Does the button lock instantly with a calm spinner and send one single `Idempotency-Key`, or does it fire two duplicate payment rows while the screen looks frozen?

### Act 5: Turn Every Failed Truck Directly Into An Automated Test Before Demo Day

**Clara:** Every time a truck cracks something locally, paste that exact symptom to your agent and lock an automated test! When demo day arrives, you click every button with total executive poise! Keep your six-truck QA checklist pinned inside every Pull Request template as six mandatory checkboxes. Never mark a feature ready for stakeholder demo until you personally ran all six trucks on staging and pasted the screenshot of the clean 403 cross-user denial. That ten-minute habit makes you look ten times more reliable than teams twice your size.

**Sam:** Next up in Clinic Thirteen: what if you ALREADY built a wildly popular prototype inside Lovable, Replit, or v0, how do you graduate it safely onto corporate cloud?

### Act 6: Clinic 12 Prescribed: Drive All 6 QA Trucks Before Every Single Demo!

**Clara:** Clinic Twelve prescription locked! Drive all six QA trucks locally in five minutes so you tighten every loose bolt before your boss ever sees screen one! Next up in Clinic Thirteen: graduating a Lovable, Replit, or v0 prototype cleanly onto corporate cloud!

**Sam:** Grab our printable 6-Truck Non-Coder QA Checklist inside the Clinic Twelve study guide! See you in Clinic Thirteen!
