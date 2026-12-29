# S03 Ep 03: PII, PHI & PCI Without Legal Jargon

> **Series:** Corporate InfoSec, Privacy & Compliance (Phase 1 · Data Passports & Classification)  
> **Mental Model:** Three Special Diplomatic Seals  
> **Target Runtime:** ~5.8 min

---

## 1. The Workplace Incident

A Customer Success lead builds an AI support triage helper that reads customer tickets and logs full payloads for debugging. Because three tickets contained customer credit card numbers and one mentioned a medical accommodation, the plain log file suddenly triggered both PCI and PHI incident rules.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** AI-generated apps dump raw user payloads into debug logs, store credit card digits locally instead of delegating to a payment processor, and treat indirect identifiers (IP + zip + job title) as non-PII.
- **Production Rule:** Know the exact trigger for all three seals: minimize and scrub PII from logs, never touch raw PCI card numbers (use hosted Stripe/Adyen iframes), and isolate any health-linked PHI into dedicated approved vaults.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our schemas, logs, and API handlers for PII, PHI, and PCI exposure. Ensure zero raw payment card data touches our server, scrub emails/names from application logs, and list every table holding personal identifiers.
```

### Architecture / InfoSec Review Question

> Does your system store or log any direct or indirect PII, health information, or payment card numbers, and how do you keep raw card data completely out of scope?

### Drop-In `AGENTS.md` Rule

- **S03-03:** Never log raw PII payloads, never accept or store raw payment card numbers on application servers (delegate strictly to PCI-certified hosted elements), and explicitly document every personal-data column.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Innocent Debug Log That Triggered Two Audits

**Sam:** A Customer Success lead built an AI support ticket sorter that logged the full text of every incoming email so her team could debug misclassified tickets. Seemed totally harmless.

**Sam:** On week two, a frustrated customer typed their sixteen-digit credit card number straight into a ticket, and another mentioned a hospital stay for a refund request. Suddenly a casual log file triggered both PCI and health privacy incident rules.

**Clara:** Three acronyms freeze non-technical builders inside corporate reviews: PII, PHI, and PCI. Think of them as three special diplomatic seals at Airport Customs, each carrying its own strict legal border.

### Act 2: PII: Direct AND Indirect Personal Clues

**Clara:** Seal one: PII, Personally Identifiable Information. That is any piece of data that can identify a specific human being, either directly or when combined with two other clues. Direct PII is obvious: full name, email, phone number, home address, or government ID.

**Sam:** What catches builders off guard on indirect PII?

**Clara:** Even if you delete someone's name, combining their office city, hire date, and job title uniquely identifies the exact person in a two-hundred-person company. Under GDPR, IP addresses and browser cookie IDs count as personal data too.

### Act 3: PHI & PCI: The Two High-Voltage Fences

**Clara:** Seal two: PHI, Protected Health Information. Anytime a person's identity connects to a medical diagnosis, prescription, disability leave, or insurance claim, health privacy rules like HIPAA kick in. Keep health data completely out of general internal apps unless IT provides a certified health enclave.

**Sam:** And Seal three: PCI, Payment Card Industry rules. What is the single golden rule for every corporate builder touching payments?

**Clara:** Never let a raw credit card number touch your server, your database, or your logs for even one millisecond. Use a certified payment processor's hosted form like Stripe or Adyen so card digits flow straight from the user's browser to them, returning only a harmless token.

### Act 4: Where PII Quietly Leaks Inside AI-Built Apps

**Sam:** Even when my database is locked down tight, where does PII quietly spill sideways inside AI-built tools?

**Clara:** Four leaky pipes. First, raw server console logs dumping full request JSON. Second, sending customer names or emails inside prompts to unapproved AI APIs. Third, putting emails inside page URLs that land in browser history and analytics. Fourth, unencrypted CSV downloads sitting on laptops.

**Sam:** Logging user ID 4821 instead of Jane Smith's email gives engineers the exact same debugging trail with zero PII sitting in log storage.

**Clara:** Also check session replay and analytics tools before enabling them on internal HR or finance pages. Recording screen inputs can silently capture confidential employee data unless masked.

**Sam:** Turn off session replay on sensitive forms and stick to clean server-side error metrics with opaque user IDs.

### Act 5: Scrub Before You Log or Prompt

**Clara:** Put a deterministic redaction filter right at the customs door. Before writing any log line or sending support text to an LLM, strip credit card patterns, SSN patterns, emails, and phone numbers automatically.

**Sam:** Ten lines of redaction middleware would have turned our Customer Success team's two-audit compliance fire into a complete non-event.

### Act 6: Your PII/PHI/PCI Scope Check Prompt

**Clara:** Run this audit before pushing any app to staging. Inspect every table, URL parameter, log statement, and LLM prompt for PII, PHI, and PCI exposure. Verify zero card numbers touch our server and replace logged personal fields with opaque internal IDs.

**Sam:** Three seals mastered without a law degree. Next in Episode Four, we spotlight the number-one worry sitting on every CISO's desk this year: Shadow AI and where company data quietly leaks.
