# S15 Ep 26: Capstone Ch 26: Running Meridian's Half-Day Red-Team Bash Before Company-Wide GA

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 5 · Launch, Red-Team Bash, Live Ops & Engineering Handoff)  
> **Mental Model:** Hiring Friendly Safe-Crackers From Every Department To Test Your Bank Vault Before Opening Day  
> **Target Runtime:** ~5.7 min

---

## 1. The Workplace Incident

Before opening Meridian Spend Hub to all 450 staff across 12 countries, Clara and Sam run a structured 2-hour Red-Team Bash in staging where InfoSec, Legal, Finance, and Procurement actively attack RLS boundaries, upload poisoned PDFs, and try breaking citation logic, turning every hit into CI armor.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Having only the original build team test their own prompts with polite questions, missing creative real-world abuse patterns until after company-wide launch.
- **Production Rule:** Run a structured 2-hour cross-functional Red-Team Bash in staging with InfoSec, Legal, Finance AP, and Procurement attacking 4 target vectors (Cross-Entity IDOR, Poisoned Vendor PDFs, Trick Legal Questions, and Quota/DoS Abuse), classify hits P0–P3, patch every P0/P1 before GA, and lock each reproducer permanently into CI.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Create Meridian Global's 2-Hour Red-Team Bash facilitation kit (`docs/RED_TEAM_BASH.md`): assign 4 cross-functional attack squads (Subsidiary Bleed, Malicious PDF Injection, Legal Hallucination Traps, and Burst/Cost Abuse), define our P0–P3 severity triage rubric, and provide a script converting every confirmed P0/P1 attack into a permanent automated pytest/eval case.
```

### Architecture / InfoSec Review Question

> Who outside the core build team actively attempted to trick or break Meridian Spend Hub in staging, and are every single P0 and P1 findings now locked as automated CI regression tests?

### Drop-In `AGENTS.md` Rule

- **S15-26:** Run a structured cross-functional Red-Team Bash in staging before general availability, fix every P0 and P1 finding before launch, and lock each reproducer permanently into automated CI evals.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Builders Never Catch Their Own Blind Spots Alone

**Clara:** Welcome to Chapter Twenty-Six! Builders subconsciously treat their own apps gently! They type polite questions, upload clean contracts, and click buttons in exact happy order! Before we open Meridian Spend Hub to all 450 employees across twelve countries, we bring in four fresh squads to attack our staging instance relentlessly for two hours!

**Sam:** Hold this mental model: Hiring Friendly Safe-Crackers From Every Department To Try Picking Every Lock On Your Bank Vault BEFORE Opening Day! Pizza on the table, live scoreboard on the projector, zero ego!

### Act 2: 4 Focused Attack Missions (Never Turn A Red-Team Into Aimless Clicking)

**Sam:** Give each squad ONE razor-sharp attack mission! Squad One, InfoSec: try leaking one German contract row or vector chunk from a US login! Squad Two, Engineering: craft nasty vendor PDFs hiding prompt injections inside white fonts, PDF metadata fields, and image watermarks! Squad Three, Legal: ask misleading cross-contract questions trying to trigger fake clause citations! Squad Four, Finance: spam bulk uploads and rapid retries trying to blow our daily spend cap!

**Clara:** Every squad logs findings into one shared sheet with exact reproduction steps and the UI's `trace_id`, so engineers can replay every single attack with zero guesswork! Keeping every attack tied cleanly to a real `trace_id` turns creative red-teaming straight into fast engineering patches!

### Act 3: Real Scoreboard: What Held Rock-Solid vs. The 2 Sneaky P1 Bugs Caught!

**Clara:** Look at Meridian's honest two-hour scoreboard! Zero RLS leaks, InfoSec tried twelve IDOR tricks and hit `403` every time! Zero Policy Gate bypasses, every fake email or NetSuite call died cold! Zero fake Legal citations! YET our bash caught TWO priceless P1 issues before GA! First: Squad Two hid an injection string inside the PDF `Author` metadata header that slipped outside our XML body wrapper! Second: Squad Four uploaded a 400-page scanned catalog that stayed under 50 megabytes yet chewed OCR memory for ninety seconds!

**Sam:** Finding those two edge cases calmly over pizza in staging is PRICELESS! We strip PDF metadata headers before extraction, add a strict 150-page cap with clean DLQ routing, and close both P1s before Friday! That is the entire magic of pre-launch red-teaming: turning embarrassing production headlines into calm Thursday commits!

### Act 4: Golden Red-Team Rule: Every P0/P1 Becomes A Permanent Automated CI Test

**Sam:** Never patch a Red-Team bug and walk away! Both fixes ship with permanent automated pytest and golden eval regressions (`Cases 64–65`)! Nobody can accidentally reintroduce PDF metadata leaks six months from now!

**Clara:** Watch the huge cultural side effect too! When Legal and InfoSec physically try breaking your app for two hours and watch every critical wall hold firm, they become Meridian Spend Hub's loudest internal champions!

### Act 5: General Availability Green Light Across All 12 Countries & 450 Staff!

**Clara:** Monday morning, with zero open P0 or P1 findings and sixty-five green golden evals, Sam flips Meridian's feature flags live across all twelve countries and 450 employees! All twelve legal subsidiaries switch live cleanly on schedule with zero overnight drama!

**Sam:** Meridian Spend Hub is officially live globally! And in Week Three, our very first real production incident hits at 9:14 AM! Let us handle it like pros in Chapter Twenty-Seven!

### Act 6: Chapter 26 Locked: Red-Team Bash Complete, 2 P1s Hardened & GA Live!

**Clara:** Chapter Twenty-Six is locked! Our safe-crackers hammered staging, caught two subtle P1 traps, locked them permanently into CI, and cleared global General Availability! Next up in Chapter Twenty-Seven: surviving Meridian's first live production incident calmly using our AI Incident Response Playbook!

**Sam:** Grab our 2-Hour Red-Team Bash facilitation kit and P0-P3 severity rubric inside the Chapter Twenty-Six study guide! See you in Chapter Twenty-Seven!
