# S14 Ep 13: The Corporate AI Incident Response Playbook (When An Agent Goes Rogue)

> **Series:** Enterprise AI Governance, Legal, Procurement & Org Playbooks (Phase 4 · Org Design, Training & Red-Teaming)  
> **Mental Model:** Hospital Code-Blue Crash Cart With One Red Shutoff Valve And Pre-Written Roles  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

At 2:14 PM on Tuesday, a prompt regression causes your support agent to promise unauthorized refunds and expose private order notes. Nobody knows who can pull the plug, whether Legal must notify regulators in 72 hours, or how to preserve forensic traces. Clara and Sam build a calm 15-minute AI Incident Response Playbook.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Having zero tested AI kill switch, overwriting broken prompt logs while panicking, and letting Support or Sales improvise external apologies before Legal assesses breach-notification rules.
- **Production Rule:** Wire a 1-click Feature-Flag Kill Switch reverting any agent to safe human-queue fallback in 30 seconds; classify AI incidents into Sev-1 (Data/Money/Safety), Sev-2 (Wrong Policy/Hallucination), and Sev-3 (Latency/Quality); freeze immutable trace snapshots before rollback; and run a pre-drilled Legal/PR 72-hour notification clock.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Write a 1-page AI Incident Response Runbook for our production agent: define Sev-1/2/3 criteria, wire a 30-second kill-switch flag reverting cleanly to human queue fallback, specify exact forensic traces to preserve before prompt rollback, include GDPR 72-hour Legal escalation triggers, and schedule a 30-minute quarterly tabletop drill.
```

### Architecture / InfoSec Review Question

> If our customer-facing agent starts leaking another tenant's data at 2 AM, who on-call can disable it in under 60 seconds without a code deploy, and where are the forensic prompt/tool traces preserved?

### Drop-In `AGENTS.md` Rule

- **S14-13:** Ship every production AI agent with a tested 30-second kill switch reverting to human fallback, clear Sev-1/2/3 escalation owners, preserved forensic traces, and pre-approved Legal notification triggers.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Tuesday 2:14 PM: The Viral Screenshot Nobody Practiced For

**Clara:** Welcome to Episode Thirteen! Picture Tuesday at 2:14 PM. A support rep drops a terrifying screenshot into `#incidents`. Your customer AI bot just promised ten angry buyers free annual upgrades AND echoed another customer's shipping address! Five teams jump on Zoom yelling, nobody knows how to turn the bot off without redeploying the entire site, and Legal is screaming about GDPR clocks!

**Sam:** Hold this mental model: A Hospital Code-Blue Crash Cart With One Big Red Shutoff Valve And Pre-Assigned Roles! You never invent an emergency checklist AFTER the alarm rings! You wire a calm fifteen-minute AI Incident Playbook BEFORE launch day!

### Act 2: Minute 0 To 2: Pull The 30-Second Kill Switch (Zero Code Deploy)

**Clara:** Step One happens in under sixty seconds: STOP THE BLEEDING! Never rely on a twenty-minute Git rollback to shut down a misbehaving AI agent! Every production agent must sit behind a runtime feature flag (`AGENT_MODE = live | read_only | disabled`)! One click flips a refund bot straight to `read_only` or routes users calmly to a standard human ticket form while the rest of your app stays 100 percent online!

**Sam:** Put a second emergency toggle right beside it: one-click scoped credential revocation for outbound write tools like Stripe, Slack, or Zendesk! Even if a weird queue worker keeps retrying old jobs, revoking its write token freezes outbound actions cold!

### Act 3: Classify Severity In 3 Minutes: Sev-1 vs. Sev-2 vs. Sev-3

**Sam:** Classic IT severity rules miss AI bugs, so define three crisp AI severity tiers! Sev-One means cross-tenant data leakage, unauthorized money movement, or medical/safety harm. Page the Incident Commander, CISO, and General Counsel immediately! Sev-Two means hallucinated pricing or policy errors with no data leak. Flip to fallback and fix inside business hours! Sev-Three is slow responses or awkward wording. Log it into next week's eval backlog!

**Clara:** Why page Legal on minute five of a Sev-One PII leak? Because GDPR and state privacy laws start a strict seventy-two-hour regulatory notification clock the moment your company confirms personal data exposure! Early clarity protects the board!

### Act 4: Preserve Forensic Traces BEFORE Rolling Back Prompts Or Indexes

**Clara:** Watch out for a classic panic mistake: overwriting the bad prompt or wiping the vector index BEFORE saving the evidence! Export an immutable Forensic Snapshot capturing the exact `trace_id`, pinned model version, prompt commit hash, retrieved document chunks, and tool-call parameters! That proves to Legal EXACTLY how many customers were affected. often three accounts instead of thirty thousand!

**Sam:** Knowing the EXACT blast radius lets you email only the three impacted customers transparently with a real fix instead of triggering a scary company-wide apology blast!

### Act 5: Blameless Postmortem + Locking The Regression Eval + 30-Min Drills

**Sam:** Within forty-eight hours, publish a calm one-page blameless postmortem explaining which guardrail failed and lock that exact trigger input permanently inside your CI golden eval suite! Then run ONE thirty-minute tabletop fire drill every quarter where a junior engineer actually flips the staging kill switch live!

**Clara:** Untested runbooks fail under pressure! Drilled teams turn scary front-page headlines into calm fifteen-minute recoveries! Post the kill-switch link right inside your `#incidents` Slack bookmark bar so any on-call engineer finds it in two seconds flat!

### Act 6: Takeaway: 30-Sec Kill Switch, Preserve Traces, Drill Quarterly

**Clara:** Lock in Episode Thirteen! Wire a thirty-second runtime shutoff valve on every AI agent, classify Sev-One leaks fast for Legal, preserve exact forensic traces before rolling back, and drill quarterly! Next up in Episode Fourteen: training non-technical corporate builders safely with a 30-Day AI Builder Guild!

**Sam:** Download our 1-Page AI Incident Response Runbook and Quarterly Tabletop Script inside the Episode Thirteen study guide!
