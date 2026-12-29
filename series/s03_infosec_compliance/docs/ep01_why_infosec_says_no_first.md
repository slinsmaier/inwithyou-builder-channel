# S03 Ep 01: Why InfoSec Says No First (And How to Flip It)

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 1 · Data Passports & Classification)  
> **Mental Model:** International Airport Customs & Cleared Checkpoints  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Marketing director asks InfoSec on Thursday afternoon to rubber-stamp an AI-built customer analytics app launching Monday morning. Security immediately rejects the ticket, stalling the launch for six weeks, not because the app was malicious, but because nobody brought a basic customs declaration.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders treat InfoSec as a rubber stamp at the very end of a sprint and show up with zero data map, zero auth summary, and zero vendor list, forcing security engineers to block the release by default.
- **Production Rule:** Treat InfoSec like Airport Customs: bring a clean one-page Data & Access Declaration two weeks before pilot launch answering four exact questions (what data enters, who can touch it, where it leaves, and how access dies).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Draft a one-page InfoSec Pre-Review Declaration for this repository answering four questions: data classification tier, SSO and role boundaries, every external API or LLM vendor receiving data, and offboarding/audit log mechanics.
```

### Architecture / InfoSec Review Question

> What data classification tier enters this tool, which external services receive it, and what is your blast radius if one employee account is compromised?

### Drop-In `AGENTS.md` Rule

- **S03-01:** Maintain a living SECURITY_SUMMARY.md file in every corporate repo documenting data classification tier, SSO/RBAC boundaries, third-party data flows, and audit retention before requesting InfoSec review.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Thursday Ticket That Froze Launch for Six Weeks

**Sam:** Welcome to Series Three: Corporate InfoSec, Privacy, and Compliance. Picture a Marketing director who builds a slick internal campaign tool with an AI agent and files an InfoSec review ticket on Thursday afternoon for a Monday launch.

**Sam:** InfoSec rejected the ticket in twenty minutes and put the launch on hold for six weeks. Business teams walk away thinking security hates innovation. Why does InfoSec default to NO so fast?

**Clara:** InfoSec does not hate speed. InfoSec hates invisible risk. When you drop a mystery app in their queue forty-eight hours before launch, saying NO is the only responsible answer until they know what data lives inside.

### Act 2: International Airport Customs & Cleared Checkpoints

**Clara:** Across all twenty episodes of Series Three, hold onto one clear physical picture: International Airport Customs. Every byte of company data carries a passport tier, crosses inspected borders, and passes cleared security checkpoints.

**Sam:** Aha. Walk up to customs with an unlabeled locked suitcase saying trust me, my flight leaves in ten minutes, and officers pull you into a two-hour secondary search.

**Clara:** Walk up with a clean passport, a pre-filled customs declaration, and zero prohibited goods, and you breeze straight through the Global Entry lane in sixty seconds. Corporate InfoSec works the exact same way.

### Act 3: The Four Questions Every Security Reviewer Asks First

**Sam:** What are the exact four questions inside an InfoSec Global Entry declaration?

**Clara:** Question one: what data enters, and what is its passport tier? Public brochures, internal ops metrics, customer PII, or regulated financial records? Question two: who logs in, and how are role boundaries enforced on the server?

**Clara:** Question three: where does data leave the building? List every external API, cloud host, and AI model vendor receiving payloads. Question four: how fast does access die when an employee leaves, and where are audit logs stored?

### Act 4: Late Surprise vs. Early Partnership

**Sam:** When is the sweet spot to share that one-page declaration without getting bogged down in meetings before I even know if the tool is useful?

**Clara:** Prototype freely with fake synthetic data on your own. The exact day you plan to connect a single real employee record, real customer email, or real company API, send your one-page declaration to InfoSec before wiring production credentials.

**Sam:** Security teams are shocked in the best way when a non-technical builder shows up early with a one-page data map. They stop playing traffic cop and start helping you pick pre-approved building blocks.

**Clara:** Include a direct link to your repository's SECURITY_SUMMARY.md and passing test log right at the top of your intake ticket. Reviewers read clear tables in two minutes instead of chasing answers over five meetings.

### Act 5: The Pre-Approved Shortcut: Use Company Rails

**Clara:** Want to cut an eight-week review down to forty-eight hours? Ride your company's already-approved rails. Use corporate Okta or Entra SSO, your company's approved cloud database, and your company's contracted zero-data-retention AI endpoint.

**Sam:** Every shiny new startup SaaS tool you introduce triggers a six-week Legal and Third-Party Risk contract review. Sticking to cleared rails skips that queue entirely.

### Act 6: Your InfoSec Declaration Prompt

**Clara:** Drop this prompt into your repository before filing any corporate security ticket. Draft a crisp one-page SECURITY_SUMMARY.md covering our data classification tier, SSO and role boundaries, every external vendor or LLM API receiving data, and how access revokes on offboarding.

**Sam:** Bring the customs form and walk right through Global Entry. Next in Episode Two, we decode the four corporate data classification tiers so you immediately know which passport every column wears.
