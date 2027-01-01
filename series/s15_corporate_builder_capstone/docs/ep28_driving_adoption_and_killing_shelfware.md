# S15 Ep 28: Capstone Ch 28: Driving Real Global Adoption & Killing Corporate Shelfware

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 5 · Launch, Red-Team Bash, Live Ops & Engineering Handoff)  
> **Mental Model:** Installing A New Highway Exit Right On Commuters' Existing Route Instead Of Asking For A Detour  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Great architecture still fails if busy Procurement buyers keep saving PDFs in SharePoint! Clara and Sam execute Meridian's 30-day global adoption playbook: zero-detour workflow integration, regional champion networks, weekly real-usage telemetry, and sunsetting legacy email spreadsheets.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Assuming 'if we build a great app and send a launch memo, 450 employees will use it forever,' while leaving old SharePoint folders and manual Excel trackers open indefinitely.
- **Production Rule:** Embed Meridian Spend Hub directly into existing daily work (Slack/Teams renewal alerts with 1-click jump links, NetSuite AP dispute handoffs, and DocuSign auto-ingestion), train 12 regional peer champions, track weekly active workflows (not one-time logins), and formally retire the legacy Excel renewal tracker at Day 45.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create Meridian Global's 45-Day Global Adoption & Change Management Playbook (`docs/ADOPTION_PLAYBOOK.md`): map zero-detour workflow hooks (Slack renewal nudges, DocuSign intake, AP queue links), outline our 12-country regional champion model, define true weekly active workflow KPIs, and plan the Day-45 sunset of legacy SharePoint renewal spreadsheets.
```

### Architecture / InfoSec Review Question

> Sixty days after launch, are Procurement and Finance AP actually completing rate confirmations and dispute audits inside Spend Hub weekly, or quietly drifting back to old spreadsheets?

### Drop-In `AGENTS.md` Rule

- **S15-28:** Drive real adoption by wiring zero-detour workflow triggers (Slack alerts, DocuSign intake), empowering peer champions, measuring weekly completed workflows, and setting an explicit retirement date for legacy spreadsheets.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Silent Killer Of Great Internal Apps: 'Build It And They Will Come'

**Clara:** Welcome to Chapter Twenty-Eight! You can pass InfoSec, nail Postgres `FORCE RLS`, and survive a live outage, yet STILL watch an internal app quietly become corporate shelfware! Why? Busy employees have twenty open tabs already! Nobody wakes up excited to log into 'Yet Another Internal Portal' unless it eliminates work right inside their existing day!

**Sam:** Hold this mental model: Putting A New Highway Exit Directly On Commuters' Daily Route Instead Of Asking Them To Drive Ten Miles Out Of Their Way! Today we wire Meridian Spend Hub straight into how Procurement, Finance, and Legal already work!

### Act 2: Zero-Detour Integrations: DocuSign Auto-Intake & 1-Click Slack/Teams Nudges

**Sam:** Look at the biggest adoption friction point our pilot revealed: asking busy buyers to download PDFs from DocuSign and re-upload manually! We wire ONE clean HMAC-signed DocuSign completion webhook. The instant a vendor signs, Spend Hub pulls the PDF to S3, drafts the rate card asynchronously, and pings the buyer in Slack!

**Clara:** Same rule for renewal alerts and AP variances! Instead of hiding warnings inside a dashboard nobody checks, deterministic cron sends crisp Slack or Microsoft Teams nudges linking straight to the highlighted PDF page! Zero detours! When an alert drops directly in Slack with the vendor name, dollar variance, and one-click PDF page link, busy staff actually act within ten minutes!

### Act 3: The 12-Country Peer Champion Network (3-Minute Looms Beat 60-Min Webinars!)

**Clara:** Never force 450 staff into a boring sixty-minute training webinar! Equip ONE respected peer champion inside each of Meridian's twelve regional offices, starting with our fifteen pilot veterans! Pair them with three punchy ninety-second screen clips (one for Procurement, one for AP, one for Legal) plus an optional fifteen-minute Friday office hours room!

**Sam:** Frankfurt's peer champion shares how she caught a 60,000-euro shipping overcharge in three minutes during Meridian's monthly town hall! That exact afternoon, every other regional office asks to migrate their contract backlog immediately!

### Act 4: Track Completed Workflows, Never Vanity Logins, And Sunset Old Spreadsheets!

**Sam:** Check our adoption scorecard weekly inside our Gold mart! Ignore empty page views and measure strictly completed work: active weekly buyers, total vendor spend covered, and thirty-four-second median confirmation time! Real business value shows up unmistakably in weekly workflow completion!

**Clara:** Here is the executive move that seals adoption permanently! Once coverage passes eighty-five percent on Day Forty-Five, the VP of Procurement switches the old SharePoint Excel tracker strictly to readonly! One clean highway, zero split roads!

### Act 5: Crossing 50 Daily Active Staff Triggers Our Planned Core Engineering Handoff!

**Clara:** Look at what just happened in Week Six! Meridian Spend Hub crossed eighty daily active employees and 1,140 live contracts across twelve countries! Under Meridian's Hub-and-Spoke charter from Chapter Twenty, crossing fifty daily staff triggers our planned graduation handoff to Core Platform Engineering!

**Sam:** Instead of tossing messy undocumented code over the wall, Chapter Twenty-Nine walks through our crisp, zero-drama Engineering Handoff Pack! Scaling from pilot champions to global daily habit requires zero-detour workflow hooks plus clean sunsetting of legacy spreadsheets! Real workflow habits turn software launches into lasting P&L engines!

### Act 6: Chapter 28 Locked: Zero-Detour Hooks, 89% WAU & Legacy Excel Retired!

**Clara:** Chapter Twenty-Eight is locked! Zero-detour DocuSign and Slack hooks, twelve peer champions, and retiring the legacy Excel sheet drove eighty-nine percent weekly adoption across twelve countries! Next up in Chapter Twenty-Nine: handing Meridian Spend Hub cleanly into Core Platform Engineering co-ownership with zero friction!

**Sam:** Grab our 45-Day Adoption Playbook and Champion Rollout Kit inside the Chapter Twenty-Eight study guide! See you in Chapter Twenty-Nine!
