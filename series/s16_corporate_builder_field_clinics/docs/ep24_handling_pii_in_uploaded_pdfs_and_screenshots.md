# S16 Ep 24: Field Clinic 24: Redacting SSNs, IBANs & Sensitive Screenshots Before Any AI Sees Them

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 4 · AI Security, Cost Blowups & Day-2 Survival)  
> **Mental Model:** Airport Mail X-Ray Stamping Thick Black Marker Over Account Numbers Before Handing To Analysts  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Even with a Zero Data Retention AI contract, your DPO says 'Never send employee SSNs, credit cards, or bank IBANs to an external LLM!' Clara and Sam prescribe deterministic Two-Pass Privacy Redaction for both PDFs and screenshots.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Telling an LLM inside the prompt 'Please ignore any SSNs or bank numbers in this uploaded PDF', AFTER you already transmitted raw PII across the wire to the LLM.
- **Production Rule:** Run deterministic local Pre-LLM Redaction BEFORE any outbound API call: Pass 1 applies fast regex + checksum validators (SSN, credit card Luhn, IBAN, emails, API keys); Pass 2 runs local NER/OCR bounding-box masking (Presidio / `open-capture` two-pass screenshot redaction pattern from `Shubhamsaboo/awesome-llm-apps`) swapping raw strings for reversible session placeholders (`[IBAN_1]`).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Implement a deterministic Pre-LLM PII Redaction layer (`governance/pii_scrubber.py`) inspired by `plugins/open-capture` in `Shubhamsaboo/awesome-llm-apps`: run Pass 1 regex/checksum detection (SSN, Luhn cards, IBAN, bearer tokens) + Pass 2 local NER/image-box masking BEFORE calling `gateway.py`, replacing matches with clean tokens (`[IBAN_1]`) and testing zero-leak proof offline.
```

### Architecture / InfoSec Review Question

> Does PII redaction happen locally inside our backend BEFORE any bytes leave our cloud VPC to an LLM, or are we relying on the LLM itself to ignore sensitive fields?

### Drop-In `AGENTS.md` Rule

- **S16-24:** Never ask an LLM to ignore PII after sending it; scrub SSNs, credit cards, IBANs, tokens, and sensitive screenshot regions locally via deterministic two-pass redaction BEFORE any outbound model call.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [plugins/open-capture](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/plugins/open-capture) — Two-pass automated privacy redaction masking sensitive text and screenshots before external LLM calls

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why 'Please Ignore Any SSNs' Inside A Prompt Fails Privacy Law Instantly!

**Clara:** Welcome to Clinic Twenty-Four! Watch a mistake well-meaning builders make every week! They write inside their system prompt: 'Please ignore any Social Security numbers, bank IBANs, or passwords in uploaded files! ' Too late! The second you called the external LLM API, raw restricted PII ALREADY left your secure cloud boundary!

**Sam:** Hold this mental model: A Cleared Mailroom Officer Stamping Thick Black Permanent Marker Over Every Account Number BEFORE Handing The Page To An Outside Analyst! Redaction MUST happen deterministically INSIDE your backend BEFORE a single byte leaves!

### Act 2: Pass 1: Lightning-Fast Deterministic Regex + Checksum Scrubbing (<2ms!)

**Sam:** Pass One runs locally in under two milliseconds using deterministic regex PLUS math checksums! It hunts credit card numbers using Luhn checksum validation, Social Security numbers, European bank IBANs, corporate bearer tokens. Phone numbers, swapping every hit cleanly with clean numbered tokens like `[IBAN_1]` or `[CARD_1]`!

**Clara:** Notice why numbered tokens (`[PERSON_1]`, `[IBAN_1]`) beat blanking everything to `****`! The LLM still understands sentence structure ('[VENDOR_1] updated [IBAN_1] on Page 4') WITHOUT ever seeing one real sensitive digit!

### Act 3: Pass 2: Local NER & Two-Pass Screenshot Redaction (Crediting awesome-llm-apps!)

**Clara:** What if staff upload SCREENSHOTS of ERP screens or support tickets containing visible names and API keys? Apply the exact two-pass privacy redaction pattern highlighted in `plugins/open-capture` inside Shubham Saboo's `awesome-llm-apps` repository! Pass One runs fast local OCR finding text bounding boxes matching secrets, emails, or account numbers. Pass Two paints opaque black rectangles straight over those exact pixels BEFORE any multimodal vision LLM sees the image!

**Sam:** For strict European HR or medical text. Layer a fast local container like Microsoft Presidio right inside Pass Two to catch free-text patient or employee names without calling any external cloud!

### Act 4: Bonus: Keep The Reversible Vault Map Strictly In Short-Lived Memory If Needed

**Sam:** Even better: for ninety percent of workflows like contract clause search or ticket triage, you NEVER even need to put the raw SSN or IBAN back! Keep restricted numbers cleanly inside your encrypted Postgres Vault, completely outside the AI lane!

**Clara:** Add one fast CI test passing a fake SSN, German IBAN. API key through your pipeline and asserting ZERO raw restricted strings appear in outbound mock gateway payloads! Keep one vital operational detail in mind when you swap raw PII for reversible placeholders like `[SSN_1]` or `[IBAN_1]` before calling an external LLM. Never store that plaintext mapping table in unencrypted logs or browser cookies. Keep the placeholder map strictly in short-lived server request memory or an encrypted ephemeral Redis entry with a five-minute TTL. Restore placeholders server-side only for authorized users holding the right RBAC role.

### Act 5: DPOs & European Works Councils Immediately Love Deterministic Pre-Scrubbing

**Clara:** Pair a signed Zero Data Retention contract WITH deterministic pre-LLM scrubbing, and Data Protection Officers stop stalling your launches, you gave them defense-in-depth! Add a dedicated CI Privacy Regression Test suite with twenty synthetic traps. Fake Visa Luhn numbers, German IBANs, US Social Security strings, AWS secret keys, and a test PNG screenshot containing a fake API token. Assert that zero raw trap strings survive past your scrubber into the mocked outbound LLM request. That automated test turns privacy from a verbal promise into verifiable proof.

**Sam:** Next up in Clinic Twenty-Five: OpenAI, Anthropic, Slack, or Salesforce suddenly goes red at eleven AM. How do you keep your employees smoothly working instead of staring at a broken white screen?

### Act 6: Clinic 24 Prescribed: Two-Pass Local Redaction Before A Single Byte Leaves!

**Clara:** Clinic Twenty-Four prescription locked! Stamp thick black marker locally in two deterministic passes BEFORE outbound AI calls ever fire! See you in Clinic Twenty-Five!

**Sam:** Grab our `pii_scrubber. py` starter module and CI zero-leak test inside the Clinic Twenty-Four study guide! See you in Clinic Twenty-Five!
