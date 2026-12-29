# S03 Ep 18: What to Do in the First 30 Minutes of a Security Incident

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 4 · Threat Modeling & Incident Readiness)  
> **Mental Model:** Airport Fire Pull-Station & Preserve the Scene  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

An Operations app owner notices weird unauthorized CSV downloads in her dashboard at 4 PM on Friday. Panicking, she tries to quietly fix the bug and wipe the server logs before telling InfoSec, destroying the forensic trail Security needed to determine whether customer data leaked.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Panicked app owners try to quietly debug and clean up a suspected leak alone for hours, accidentally destroying audit logs and burning legal breach-notification clocks (like GDPR's 72-hour rule).
- **Production Rule:** Follow the calm 30-Minute Playbook: (1) Pull the InfoSec fire alarm immediately (zero shame, zero delay), (2) Contain active bleeding (revoke keys / pause public route / kill sessions), (3) Preserve every log untouched for forensics, (4) Keep comms strictly inside the incident channel.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Write a crisp 1-page INCIDENT_RUNBOOK.md for this app showing exact one-click steps to pause traffic, revoke API keys, rotate database passwords, export immutable audit logs, and page corporate InfoSec.
```

### Architecture / InfoSec Review Question

> If you spot suspicious data access in this tool at 4 PM Friday, who do you page, how do you cut off bleeding in two minutes, and where are the preserved logs?

### Drop-In `AGENTS.md` Rule

- **S03-18:** Include a 1-page INCIDENT_RUNBOOK.md in every production repo documenting emergency kill switches, key rotation paths, preserved log locations, and corporate InfoSec escalation contacts.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Quiet Cleanup That Destroyed Forensic Proof

**Sam:** Picture four PM on a Friday. An internal app owner spots fifty strange bulk CSV downloads from an employee account who is currently on vacation in Italy. Her stomach drops.

**Sam:** Afraid of getting in trouble, she spends three hours trying to fix the route quietly, restarts the containers, and clears the error logs before finally messaging Security. Why is trying to hide and clean up alone the worst possible move?

**Clara:** Because Security teams NEVER fire someone for pulling the fire alarm fast. They get deeply worried when forensic logs vanish. Without logs proving what actually leaked, Legal must assume the worst and notify every customer under GDPR's seventy-two-hour clock.

### Act 2: Airport Fire Pull-Station & Preserve the Scene

**Clara:** At an airport, if you smell smoke near a baggage chute, you do not grab a mop and hide the soot. You pull the red alarm in ten seconds, close the fire door to contain the spread, and step back so investigators see the intact scene.

**Sam:** Walk me through the exact four moves in order during minutes zero to thirty.

**Clara:** Minute one: page corporate InfoSec or your security-incident Slack alias immediately with plain facts, zero speculation. Minute five: contain active bleeding with InfoSec's okay. Disable the compromised account, revoke a leaked API key, or flip into maintenance mode. Minute ten: preserve every database audit log, cloud access log, and screenshot untouched.

### Act 3: Three Things NEVER to Do During an Active Incident

**Sam:** What communication mistake catches business leaders off guard during an incident?

**Clara:** Three strict nevers. Never post guesses like 'I think we got hacked badly' inside wide public Slack channels. Keep all facts inside the private Legal-and-InfoSec incident channel. Never delete logs or force-push Git history, and never email external customers before Legal approves the exact notice.

**Sam:** Right: speculative Slack messages can be pulled into legal discovery years later. Sticking to timestamped, verified facts inside the private incident channel protects the company, your customers, and your own team.

### Act 4: Build Your Emergency Kill Switches Before Launch Day

**Sam:** It is way easier to stay calm at four PM Friday when you already know where the shutoff valves live.

**Clara:** Wire three shutoff valves into your one-page INCIDENT_RUNBOOK.md before launch. Document how to flip your app into read-only maintenance mode in thirty seconds. Include how to force-expire active user sessions and exact links to rotate your cloud API keys.

**Sam:** Bookmark that single page right beside your dashboard URL so you never hunt through old Slack threads while your pulse is racing.

### Act 5: Blameless Postmortems Turn Scares Into Stronger Steel

**Clara:** Once InfoSec closes the incident, write a crisp one-page blameless postmortem. Record the exact timeline, root cause, what worked, and two permanent guardrails added to code and AGENTS.md so that leak can never repeat.

**Sam:** Inside mature organizations, raising your hand in minute five with preserved logs and a ready kill switch earns massive executive credibility.

**Clara:** Strong teams never punish fast reporting. They fix the underlying systems and automated tests so the next app owner stays even safer. Calm transparency beats silent panic every single time.

### Act 6: Your Incident Runbook Prompt

**Clara:** Add this file to every production repo today. Generate a crisp one-page INCIDENT_RUNBOOK.md showing exact steps to pause traffic, revoke active sessions, rotate all external API keys, locate preserved audit logs, and contact corporate InfoSec.

**Sam:** Stay calm, pull the alarm early, preserve the scene. Next in Episode Nineteen, we walk straight through the fifteen classic InfoSec intake questionnaire items so you answer every single one effortlessly.
