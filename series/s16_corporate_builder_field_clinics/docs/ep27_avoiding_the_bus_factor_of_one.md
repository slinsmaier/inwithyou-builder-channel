# S16 Ep 27: Field Clinic 27: Killing Bus-Factor-Of-One Before Vacation Or Your Next Promotion

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 4 · AI Security, Cost Blowups & Day-2 Survival)  
> **Mental Model:** Leaving A Labeled House-Sitter Binder With Spare Keys, Alarm Codes & Emergency Vet Number  
> **Target Runtime:** ~4.1 min

---

## 1. The Workplace Incident

You built an awesome internal app that saves $300K/year, and now you cannot take a real vacation without carrying your laptop because nobody else holds access or knows how to restart a stuck job! Clara and Sam prescribe the 4-File Bus-Factor Cure.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Keeping cloud credentials, domain renewals, vendor portals, and restart commands inside one builder's personal browser bookmarks and head.
- **Production Rule:** Kill Bus-Factor-Of-One cleanly in one afternoon with 4 shared assets: (1) Zero personal accounts, move GitHub, cloud IAM, Okta admin, and Secret Manager onto shared team groups, (2) 1-Page `RUNBOOK.md` covering top 5 alert actions + AI kill switch, (3) Working `make dev` README verified by a second human, and (4) A 30-minute recorded deputy drill BEFORE you leave.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create a lean 1-Page `docs/RUNBOOK.md` and Bus-Factor-Of-One Audit for our internal app: verify zero credentials live in personal accounts, list step-by-step commands for our top 5 failure modes (DLQ replay, AI kill switch, rollback, PITR restore, secret rotation), and script a 30-minute deputy dry-run.
```

### Architecture / InfoSec Review Question

> If the primary builder is completely unreachable for two weeks starting tomorrow, can a named deputy rotate an expired API key, replay stuck jobs, or trigger an AI kill switch within 15 minutes?

### Drop-In `AGENTS.md` Rule

- **S16-27:** Eliminate Bus-Factor-Of-One on every production tool using shared group IAM/Secret Manager ownership (zero personal accounts), a concise 1-page `RUNBOOK.md`, and a tested named deputy before taking leave.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Hidden Career Trap: Being 'Irreplaceable' Means You Can Never Get Promoted!

**Clara:** Welcome to Clinic Twenty-Seven, our penultimate episode before the 25-Hour Channel Finale! Watch a trap ambitious builders accidentally build for themselves! Your app is a smash hit, yet ONLY you know how to rotate the NetSuite token, replay the DLQ, or flip the AI flag! Suddenly you cannot take a beach vacation without Slack AND your VP hesitates promoting you because nobody else can run your tool!

**Sam:** Hold this mental model: Leaving A Crisp Two-Page House-Sitter Binder With Spare Keys, Alarm Code, Water Shutoff Location, And Emergency Plumber Number! One calm afternoon kills Bus-Factor-Of-One forever!

### Act 2: Step 1: Evict Every Single Personal Account & Bookmark Into Shared Team Groups!

**Sam:** Step One takes thirty minutes: list EVERY service your app touches, GitHub, AWS or GCP, Postgres, Okta, LLM console, domain DNS, and Slack webhooks! Confirm ZERO credentials or billing cards sit under your personal login! Every single console must belong to a shared corporate IAM group (`spend-hub-admins`) and corporate Secret Manager!

**Clara:** Check vendor portals specifically! If your LLM provider sends API-key expiry emails ONLY to your personal inbox instead of a shared team distribution alias, fix that alias today!

### Act 3: Step 2: Write One Ruthlessly Scannable `docs/RUNBOOK.md` (Strictly 1 Page!)

**Clara:** Step Two: commit ONE ruthlessly scannable `docs/RUNBOOK. md` right inside Git! Nobody reads a forty-page wiki during an outage! Write exact copy-paste commands for strictly FIVE emergencies. Flip the AI kill switch, replay stuck DLQ contracts, roll back the last deploy in thirty seconds, rotate an expired vendor key. Kick off a Postgres PITR restore!

**Sam:** Put direct links to your 5-light health cockpit, log search, and escalation contacts right in lines one through five!

### Act 4: Steps 3 & 4: Record One 5-Minute Walkthrough & Run A 30-Minute Deputy Drill!

**Sam:** Step Three: record ONE crisp five-minute screen video walking through the architecture diagram, Git repo, health cockpit, and Secret Manager! Step Four, the real test! Sit beside your named deputy for thirty minutes while THEY flip the staging AI kill switch and replay a test DLQ job using ONLY `RUNBOOK. md` while your hands stay behind your back!

**Clara:** That thirty-minute drill ALWAYS uncovers one missing IAM role or dead bookmark! Fix it on the spot, and you can actually leave your laptop completely at home on vacation! Here is the ultimate career paradox most builders miss until year two. Being the only person who knows how a critical internal tool runs feels like job security at first, until promotion season arrives. Leadership cannot promote you into a bigger role if moving you breaks Finance's monthly close! Killing Bus-Factor-Of-One is not just good operations; it is your personal ticket to upward mobility.

### Act 5: True Leadership Builds Systems That Thrive Without You In The Room

**Clara:** Junior contributors guard tribal knowledge to feel needed; true corporate leaders build clean, documented systems that thrive effortlessly while they step up to bigger challenges! Run your quarterly twenty-minute Vacation Drill right before every holiday season. Hand your named deputy your four governance files, step completely away from your keyboard. Watch them roll back a staging deploy, rotate a test secret, and replay one failed queue job using only `RUNBOOK. md`. Fix every missing command on the spot, then take your vacation with your laptop safely left at home.

**Sam:** And now we stand at the doorstep of our historic milestone: Clinic Twenty-Eight, officially crossing TWENTY-FIVE FULL HOURS of the InWithYou Corporate Builder Channel!

### Act 6: Clinic 27 Prescribed: Shared Groups, 1-Page Runbook & 30-Min Deputy Drill!

**Clara:** Clinic Twenty-Seven prescription locked! Build your house-sitter binder, evict personal logins, and test a named deputy in staging! Next up: Clinic Twenty-Eight, celebrating twenty-five full hours with our Corporate Builder Oath and complete 16-Series Atlas!

**Sam:** Grab our 1-Page `RUNBOOK. md` starter inside the Clinic Twenty-Seven study guide! See you at the 25-Hour Finish Line!
