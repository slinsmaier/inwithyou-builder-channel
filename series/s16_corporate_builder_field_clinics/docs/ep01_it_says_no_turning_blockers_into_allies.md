# S16 Ep 01: Field Clinic 01: 'IT Said No!' Turning Gatekeepers Into Co-Architects

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 1 · Pitching, Politics & Winning Skeptics)  
> **Mental Model:** Walk-In Clinic Triage Diagnosing The Real Fear Behind Every Corporate 'No'  
> **Target Runtime:** ~4.4 min

---

## 1. The Workplace Incident

You built a genuinely useful internal workflow prototype, showed IT, and got a cold two-word rejection: 'Not supported.' Clara and Sam diagnose the 3 hidden fears behind IT rejections and give you the exact 4-step script turning blockers into co-architects.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Arguing passionately about business ROI while ignoring IT's real fears of 2 AM pager duty, unvetted data leaks, and orphan software.
- **Production Rule:** Pause defending your demo and ask IT one disarming question: 'What exact risk makes this unsafe today?' Then answer their three unspoken fears directly: SSO/data boundary, finite pilot blast radius, and clear ownership.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Draft a concise 1-page 'IT Partnership Pre-Read' for my internal workflow app addressing IT's 3 core fears: corporate OIDC SSO + data residency, 15-user capped sandbox blast radius, and explicit zero-pager-duty pilot ownership.
```

### Architecture / InfoSec Review Question

> Does this proposal ask IT to inherit 2 AM support overnight, or does it lock a bounded 15-user staging pilot behind existing SSO and clear exit gates?

### Drop-In `AGENTS.md` Rule

- **S16-01:** When corporate IT blocks an internal tool, diagnose their unspoken risk (pager burden, data leak, orphan ownership) and reply with a 1-page bounded pilot architecture rather than louder business pitches.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Welcome To Field Clinics: Fast 5-Minute Diagnosis & Prescription

**Clara:** Welcome to Series Sixteen: Corporate Builder Field Clinics! Across fifteen series, you mastered full systems architecture and built Meridian Global end-to-end. Now we open our fast walk-in clinic! Every five-minute episode tackles ONE messy real-world pain point corporate builders hit at two PM on a Wednesday! First patient: 'IT just killed my prototype with a two-word email! '

**Sam:** Hold this mental model: A Teaching Hospital Walk-In Clinic Running Fast Triage, Exact Root Diagnosis, And A Concrete Prescription You Can Use Today! Never treat an IT rejection as personal hostility! Every corporate 'no' hides a specific operational scar!

### Act 2: Diagnosing The 3 Unspoken Fears Behind 95% Of Corporate IT Rejections

**Sam:** Most IT and Security leaders carry three painful scars! Scar One: the last eager manager who built a side app quit six months later, dumping 2 AM pager duty straight onto IT! Scar Two: someone pasted customer data into a random SaaS wrapper with zero Zero Data Retention contract! Scar Three: fifty orphan tools already sit unpatched in their cloud console!

**Clara:** When builders respond to a 'no' by shouting louder about business ROI. IT hears only 'More risk with zero accountability! ' Turning up business volume NEVER solves an operational trust deficit!

### Act 3: The 1-Question Reset That Instantly Changes The Temperature In The Room

**Clara:** Here is your exact disarming reply to send within twenty-four hours! 'Thank you for flagging the risk early! I do NOT want to ship anything unsafe or hand your team surprise support load. Could I get fifteen minutes to ask which three guardrails would make a capped fifteen-person pilot safe to test? ' Watch how instantly the tone shifts!

**Sam:** IT leaders hear that respectful question maybe twice a year! Immediately they stop playing defense and start telling you the exact checklist needed for approval!

### Act 4: The 3-Box Safe-Pilot Compromise That Opens A 'Yes' In One Meeting

**Sam:** Walk into that fifteen-minute meeting carrying ONE clean page locking three promises! Promise One: zero custom passwords, using IT's existing Okta SSO and approved cloud AI region! Promise Two: read-only scope capped at fifteen named pilot users with zero production ERP writes! Promise Three: YOU own daytime support during the sixty-day pilot with an automatic Day-Sixty sunset unless Core Engineering co-signs graduation!

**Clara:** Offering an automatic Day-Sixty sunset date eliminates IT's nightmare of inheriting an immortal zombie app! Suddenly approving a clean sandbox costs IT almost zero risk! Let us run the exact pushback you will hear on Tuesday. The IT manager says, 'Our backlog is booked until Q4, so we cannot even review this. ' Do not argue timeline. Say calmly, 'Totally fair. We are not asking IT to build or staff a single ticket. Send us your standard ten-point sandbox checklist. We will pass every automated check first and send back one green evidence packet in a week. '

### Act 5: Prescription Summary: Ask First, Shrink Blast Radius, Share Credit

**Clara:** Step Four seals the alliance permanently! When your sixty-day pilot saves real cash, thank your IT and InfoSec reviewer BY NAME inside your CFO memo! Next time you pitch an idea, they will offer you a sandbox before you even finish asking! Watch what happens when you send that green packet with zero client secrets, Okta SSO wired, and a sixty-day auto-shutdown date. You just moved out of the risky hobbyist pile into the top one percent of business partners IT loves sponsoring. Even better, invite that IT lead into the pilot Slack channel as co-architect so their leadership sees their name on a clean enterprise win.

**Sam:** Treating Security and IT as valued co-architects beats shadow workarounds every single time!

### Act 6: Clinic 01 Prescribed: Diagnose Scars, Shrink Scope, Credit Your Allies!

**Clara:** Clinic One prescription locked! Diagnose the operational scar, ask for three exact guardrails, cap pilot blast radius, and share credit loudly! Next up in Clinic Two: pricing internal AI projects honestly so Finance never slashes your budget halfway through the year!

**Sam:** Grab the copy-paste 'IT Partnership Email' inside the Clinic One study guide! See you in Clinic Two!
