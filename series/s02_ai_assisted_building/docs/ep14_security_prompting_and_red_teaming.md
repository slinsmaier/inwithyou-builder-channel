# S02 Ep 14: Making Your AI Red-Team Its Own Code

> **Series:** AI-Assisted Building & Context Engineering (Phase 3 · Verification Without a CS Degree)  
> **Mental Model:** Hiring an Independent Home Inspector  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Procurement Operations lead finishes building a supplier RFP portal and asks a fresh AI session to attack it like a hostile InfoSec reviewer. In forty seconds, the red-team pass catches an IDOR leak where any logged-in vendor could download a rival vendor's bid PDF by changing one URL number.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ask the same coding thread that just wrote the feature whether the code is secure, triggering polite confirmation bias that rubber-stamps obvious IDOR, injection, and secret-exposure bugs.
- **Production Rule:** Open a brand-new, read-only chat thread framed as a hostile corporate InfoSec reviewer and run a structured five-point attack sweep (IDOR, client-trust bypass, secret leaks, SQL/XSS injection, and missing rate limits) before opening any PR.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Act as a skeptical corporate InfoSec security engineer. Read our API routes and database queries with zero trust. Try to break this app across five attacks: cross-user IDOR, client-side cap bypass, leaked frontend secrets, SQL or HTML injection, and missing rate limits. Report exact file paths and concrete exploits.
```

### Architecture / InfoSec Review Question

> What independent adversarial review did you run against your own endpoints before requesting corporate security sign-off?

### Drop-In `AGENTS.md` Rule

- **S02-14:** Before any staging deploy or PR, run a separate read-only adversarial security audit checking IDOR ownership, server-side cap enforcement, zero client secrets, parameterized SQL, and rate limits.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Forty-Second Catch That Saved a Supplier Launch

**Sam:** Here is a story with a happy ending. A Procurement Operations lead finished an AI-built supplier RFP portal and had twenty minutes before her InfoSec intake meeting.

**Sam:** Instead of praying, she opened a brand-new chat thread and told the AI to attack her repo like a hostile security auditor. Forty seconds later, it flagged an IDOR bug where any logged-in supplier could download a rival vendor's bid PDF just by changing one number in the URL.

**Clara:** She fixed that bug in three minutes, added an automated 403 test, and walked into her InfoSec review showing the exact issue she caught and closed herself. Her security team signed off the very next afternoon.

### Act 2: Hiring an Independent Home Inspector

**Clara:** Never ask the contractor who just wired your house to sign their own safety certificate. You hire an independent home inspector with fresh eyes whose sole job is finding every loose wire.

**Sam:** Wait. Why does asking the same AI chat thread, hey, is our code secure, almost always return a cheerful yes?

**Clara:** Because the builder thread is packed with its own earlier explanations justifying every shortcut it took. When you ask that thread to judge itself, it anchors on its own work and defends it. A fresh read-only thread with an adversarial role has zero emotional investment in yesterday's code.

### Act 3: The Five-Attack Corporate Red-Team Sweep

**Sam:** Give me the exact five corporate attack checks to hand my fresh red-team thread every single week.

**Clara:** Attack one: cross-user IDOR. Check every route accepting an ID to confirm the server verifies exact user ownership and tenant scope. Attack two: client bypass. Verify every dollar cap and role gate lives on the backend.

**Clara:** Attack three: frontend secrets. Scan every browser-bundled file for private keys or internal URLs. Attack four: injection. Confirm one hundred percent parameterized SQL and escaped HTML. Attack five: abuse controls. Check rate limits on login, search, export, and AI routes.

### Act 4: Demand Concrete Exploits, Not Vague Advice

**Sam:** Sometimes when I ask an AI for a security review, it gives me twenty generic bullet points like consider rotating passwords and monitor traffic. How do I stop that noise?

**Clara:** Force it to report only findings backed by an exact file path, line number, and step-by-step exploit path showing how an employee could actually abuse your route today. No concrete exploit means no noise.

**Sam:** Should I run this hostile audit with the strongest reasoning model I have access to, even if I built the screens with a faster model?

**Clara:** Always pick your strongest reasoning model for security audits. Spending fifty cents on one thorough red-team pass is the cheapest insurance in enterprise software.

### Act 5: Close Every Red-Team Finding With a Guardrail Test

**Clara:** Once the inspector hands you a ranked list of findings, fix the top severity bugs immediately. Then write one automated test per finding proving that attack now returns 403 or 400.

**Sam:** Walking into corporate InfoSec with a short table showing three self-caught exploits and three passing regression tests builds instant trust with your security team.

### Act 6: Your Hostile Inspector Prompt

**Clara:** Open a brand-new thread before every staging release and run this prompt. Act as a skeptical corporate InfoSec engineer with zero trust. Attack our API routes and queries for IDOR, client-only caps, leaked secrets, injection, and missing rate limits. Report exact files and concrete exploits only.

**Sam:** Catch your own bugs before InfoSec ever opens the ticket. Next in Episode Fifteen, we cover the simplest safety net in software: using Git commits as fearless jobsite checkpoints.
