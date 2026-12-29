# S03 Ep 16: The 10-Minute Threat Model Any Builder Can Run

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 4 · Threat Modeling & Incident Readiness)  
> **Mental Model:** Walking the Perimeter Like a Burglar  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

Before shipping an internal vendor dispute portal, an Ops manager spends ten minutes asking four simple threat-modeling questions with her team and discovers that an unverified email attachment upload could overwrite another vendor's claim file.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders think threat modeling requires a formal security architect and a two-week diagramming workshop, so they skip it altogether and miss obvious abuse cases until staging.
- **Production Rule:** Run Adam Shostack's Four Questions in ten minutes on one page: (1) What are we working on? (2) What can go wrong? (3) What are we going to do about it? (4) Did we do a good job?

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Run a 10-minute plain-English threat model on SPEC.md using four questions: map our trust boundaries, list the top five realistic abuse scenarios (spoofing, tampering, data leak, denial of service, privilege escalation), assign one concrete code control to each, and name the test proving it.
```

### Architecture / InfoSec Review Question

> Walk me through your top five realistic abuse scenarios for this tool and the specific control mitigating each one.

### Drop-In `AGENTS.md` Rule

- **S03-16:** Include a concise 5-row Threat Model table inside SECURITY_SUMMARY.md mapping top realistic abuse paths to concrete server controls and automated tests before launch.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Ten Minutes That Caught a File-Overwrite Bug

**Sam:** Welcome to Phase Four: Threat Modeling and Incident Readiness. Right before launching a vendor dispute portal, an Operations manager paused for ten minutes and ran a whiteboard threat model with two teammates.

**Sam:** They asked one blunt question: how would a dishonest vendor abuse this upload form? In three minutes they spotted a major bug. Uploading a PDF with the same filename as another claim silently overwrote the original evidence file. Nobody needed a security degree to spot that.

**Clara:** Threat modeling is simply walking around your finished building for ten minutes thinking like a clever burglar before you hand out keys.

### Act 2: Four Plain-English Questions (No Security PhD Needed)

**Clara:** The gold standard across corporate InfoSec comes down to just four plain-English questions popularized by Adam Shostack. One: what are we building? Two: what can go wrong? Three: what are we going to do about it? Four: did we do a good enough job?

**Sam:** Question one is already done if you drew our five Bank Rooms or wrote SPEC.md. Who talks to the app, where does data live, and which outside APIs touch it?

**Clara:** Question two is where real clarity happens. Pick three specific actors: a busy employee making a typo, a curious insider poking URLs, and a hostile outsider with a stolen link. Ask what each one could break.

### Act 3: The Five Classic Ways Apps Get Abused

**Sam:** Security teams throw around acronyms like STRIDE. Can you translate that into five plain human verbs I can actually remember?

**Clara:** Five crisp verbs. One: Pretend, someone impersonates another employee or vendor. Two: Tamper, someone edits a price, filename, or status in flight. Three: Peek, someone views a rival tenant's or exec's record. Four: Flood, a loop or bot overwhelms your API or AI bill. Five: Escalate, a Viewer triggers an Approver action.

**Sam:** Pretend, Tamper, Peek, Flood, and Escalate. Write those five verbs across a whiteboard and any business team spots real risks in ten minutes flat.

### Act 4: The One-Page Five-Row Threat Table

**Clara:** Capture your entire ten-minute workshop in one five-row Markdown table inside SECURITY_SUMMARY.md. List three columns: Realistic Threat, Concrete Server Control, and Automated Test Proving It.

**Sam:** For that dispute portal, row one is crystal clear. Threat: duplicate filename overwrites a rival claim PDF. Control: store every upload under a random UUID key scoped by tenant_id. Test: upload two files named invoice.pdf and confirm both stay isolated.

**Clara:** When a non-technical builder brings a crisp five-row threat table to InfoSec, the entire conversation shifts from skepticism to high-trust collaboration. Reviewers immediately see that you think about abuse paths before shipping.

### Act 5: When to Re-Run the 10-Minute Check

**Sam:** We do not need to threat-model every CSS tweak or button color. When does a change justify ten fresh minutes?

**Clara:** Three clear triggers. Re-run whenever you open an internal tool to external partners or customers. Re-run whenever you store a higher data classification tier. And re-run whenever you connect a new AI write tool or money payout route.

**Sam:** If the trust boundary moves, spend ten minutes updating the five rows. Otherwise keep shipping.

### Act 6: Your 10-Minute Threat Model Prompt

**Clara:** Run this workshop prompt right after locking SPEC.md. Run a plain-English threat model on SPEC.md across Pretend, Tamper, Peek, Flood, and Escalate. Output a five-row table mapping each realistic threat to its mitigating server control and automated test.

**Sam:** Ten minutes thinking like a burglar catches bugs before code exists. Next in Episode Seventeen, we examine open-source dependencies and software supply-chain security so one poisoned package never compromises your repo.
