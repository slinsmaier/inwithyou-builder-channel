# S03 Ep 04: Shadow AI: Where Company Data Quietly Leaks

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 1 · Data Passports & Classification)  
> **Mental Model:** Unmarked Courier Vans at the Loading Dock  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A well-meaning Sales director pastes an unreleased enterprise customer list and pricing sheet into a personal free AI coding site on a Sunday night to build a quick quota chart. That personal account had model-training opt-in turned on and zero corporate DPA, triggering a major customer contract breach.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders paste confidential spreadsheets, customer exports, or internal source code into personal consumer AI chat accounts or unvetted browser plugins that log prompts and train on inputs.
- **Production Rule:** Use only enterprise-contracted AI workspaces and Zero Data Retention (ZDR) API endpoints for real company data, keep personal accounts strictly synthetic, and audit every browser extension and third-party AI SDK.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scan this repository for every outbound HTTP call, AI SDK client, telemetry hook, and third-party analytics snippet. List the exact destination domains so InfoSec can verify corporate DPA coverage.
```

### Architecture / InfoSec Review Question

> Which AI model providers and third-party tools receive user prompts or company files from this workflow, and are all of them covered by an enterprise Zero Data Retention agreement?

### Drop-In `AGENTS.md` Rule

- **S03-04:** Route all AI API calls strictly through company-approved enterprise endpoints with Zero Data Retention enabled; never paste real corporate data into personal consumer AI accounts.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Sunday Night Pricing Upload

**Sam:** On a quiet Sunday night, a Sales director wanted a clean territory heatmap for Monday's forecast call. Because his corporate AI seat was still pending IT approval, he uploaded the real enterprise customer pricing spreadsheet into a personal free AI builder site.

**Sam:** His personal account had model training turned on by default and zero enterprise data protection agreement. When Security spotted the outbound upload Monday morning, Legal had to evaluate a customer NDA breach. Why does Shadow AI terrify CISOs more than almost anything else?

**Clara:** Because Shadow AI looks completely harmless from a builder's desk while silently copying your company's crown jewels onto external servers outside corporate visibility, legal contracts, and deletion control.

### Act 2: Unmarked Courier Vans at the Loading Dock

**Clara:** Picture our Airport Customs loading dock. Approved enterprise AI providers are bonded armored trucks with signed Data Processing Agreements, encryption guarantees, and Zero Data Retention seals.

**Sam:** Pasting real customer contracts into a personal AI web app or free Chrome extension creates huge risk. You are tossing company boxes into an unmarked van with no license plate.

**Clara:** Notice something critical: the exact same AI vendor often sells two totally different products. Their consumer plan may log prompts for human review or training, while their enterprise API workspace guarantees zero training and zero retention. The contract tier matters as much as the brand name.

### Act 3: The Four Quiet Leak Paths Nobody Thinks About

**Sam:** Where are the four places well-meaning builders accidentally create Shadow AI leaks?

**Clara:** Path one: personal consumer chat logins used for real work memos or spreadsheets. Path two: unvetted browser extensions that silently read every open Salesforce or Gmail tab. Path three: pasting real customer exports into an unapproved AI coding editor. Path four: wiring a personal credit-card API key into an internal app.

### Act 4: How to Build Fast Without Ever Triggering Shadow AI

**Sam:** Hold on. What if my team genuinely wants to prototype a new idea this week while our enterprise AI API key is still moving through procurement?

**Clara:** Prototype freely with one hundred percent fake synthetic data and public non-confidential patterns. Never let a single real customer name, real employee record, or proprietary pricing sheet touch any tool until IT issues your contracted enterprise workspace key.

**Sam:** And because we store API endpoints and keys inside environment variables, switching from your sandbox key to the approved corporate gateway takes one ten-second config swap.

**Clara:** Keep a separate clean Chrome profile strictly for corporate work with zero personal consumer AI extensions installed. One clean browser profile eliminates accidental tab scraping overnight.

**Sam:** Five minutes to separate browser profiles, zero accidental leaks from a weekend extension.

### Act 5: Audit Every Outbound Domain in Your App

**Clara:** Watch out for hidden outbound doors inside third-party packages too. Some open-source templates ship with built-in analytics, error trackers, or unapproved AI wrappers sending prompts to outside domains you never noticed.

**Sam:** One thirty-second scan listing every external domain your app talks to gives InfoSec total confidence that zero mystery vans are parked at your loading dock.

**Clara:** Keep an explicit outbound domain allowlist right inside SECURITY_SUMMARY.md so any new third-party API jumps out during pull requests immediately.

### Act 6: Your Outbound-Domain Audit Prompt

**Clara:** Run this scan on every AI-assisted repo before connecting live data. Scan our codebase for every outbound HTTP call, AI SDK client, and telemetry script. List every destination domain, and verify each maps to an approved Zero Data Retention endpoint.

**Sam:** Zero unmarked vans at the dock. Next in Episode Five, we close Phase One with the ultimate privacy superpower: data minimization, because the cheapest data to protect is data you never store.
