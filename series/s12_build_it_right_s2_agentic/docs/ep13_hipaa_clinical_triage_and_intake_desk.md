# S12 Ep 13: Blueprint 29: Regulated Healthcare & HIPAA Clinical Intake Triage Desk

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Regulated Healthcare & Safety-Critical Intake)  
> **Mental Model:** Hospital Front Desk Clipboards That Trigger Instant Red-Button Nurse Escalation  
> **Target Runtime:** ~7.4 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Clinics lose twenty minutes per patient copying paper symptom forms into the EHR, yet one unguarded chatbot giving medication advice creates a catastrophic HIPAA and FDA medical-device violation. Inspired by Shubham Saboo's awesome-llm-apps (`insurance_claim_live_agent_team`, `agentic_typed_rag_pydanticai`, and `ai_agent_governance`), Clara and Sam design a strict non-diagnostic clinical intake desk with deterministic emergency bypasses and BAA-bound privacy walls.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Calling a non-BAA consumer LLM endpoint with patient names and symptoms, letting the prompt answer clinical questions freely, and auto-saving unverified notes directly into the live EHR chart.
- **Production Rule:** Deploy strictly on BAA-covered VPC endpoints with zero data retention, run deterministic emergency keyword/red-flag classifiers BEFORE the LLM to route chest-pain/stroke alerts straight to 911 or on-call RN, enforce typed non-diagnostic refusal schemas (`agentic_typed_rag_pydanticai`), scrub PHI from every application log, and stage structured intake summaries as pending drafts requiring licensed clinician signature.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build our HIPAA Clinical Intake Desk modeled on `insurance_claim_live_agent_team`, `agentic_typed_rag_pydanticai`, and `ai_agent_governance` from Shubhamsaboo/awesome-llm-apps: (1) BAA-signed private VPC model endpoint with PHI-scrubbed logs, (2) deterministic pre-LLM emergency red-flag detector short-circuiting immediately to nurse/911 escalation, (3) strict Pydantic non-diagnostic output schema refusing medical advice or dosing questions, and (4) read-only EHR staging drafts requiring clinician sign-off before chart commit.
```

### Architecture / InfoSec Review Question

> What non-LLM guardrail fires within 50 milliseconds if a patient types 'crushing chest pain and left-arm numbness,' and what proves zero PHI ever touches vendor training pipelines or plain debug logs?

### Drop-In `AGENTS.md` Rule

- **S12-13:** In healthcare intake apps, enforce BAA-covered zero-retention endpoints, run deterministic red-flag escalation BEFORE any LLM call, forbid diagnostic advice via fail-closed schemas, scrub PHI from all logs, and require licensed clinician sign-off before EHR commit.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [insurance_claim_live_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/insurance_claim_live_agent_team) — Decoupling responsive intake capture into a structured field notebook from asynchronous background packet compilation for licensed human review
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Fail-closed Pydantic schema validation forcing deterministic refusals when policy coverage or clinical routing criteria are ambiguous
- [ai_agent_governance](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/ai_agent_governance) — Declarative YAML policy interception blocking unapproved tools and enforcing human approval on EHR staging writes

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Saving 20 Minutes Per Visit Without Playing Doctor

**Clara:** Welcome to Episode Thirteen of Build It Right Season Two! Today we build Blueprint Twenty-Nine: a Regulated Healthcare and HIPAA Clinical Intake Triage Desk! This architecture adapts `insurance_claim_live_agent_team`, `agentic_typed_rag_pydanticai`, and `ai_agent_governance` from Shubham Saboo's `awesome-llm-apps` repository.

**Sam:** Outpatient clinics burn twenty minutes per patient re-typing paper symptom histories, medications, and allergy lists into the electronic health record! Operations wants a friendly voice and chat intake desk that captures structured facts before the nurse walks in! Yet the moment that bot suggests a diagnosis or dosage, you cross into regulated FDA medical-device territory and huge clinical liability!

**Clara:** Keep this mental model front and center: A Hospital Front Desk Clipboard Wired To An Instant Red-Button Nurse Alarm! The front-desk clerk organizes your chart and slams the red button for chest pain, but NEVER prescribes a single pill!

### Act 2: The Pre-LLM Emergency Red-Flag Bypass (50ms Deterministic Code)

**Clara:** Rule One is non-negotiable in healthcare software: Before a single patient message reaches an LLM, run a deterministic red-flag classifier! If the patient mentions crushing chest pain, sudden slurred speech, severe bleeding, or self-harm, deterministic code short-circuits in fifty milliseconds! It NEVER asks the LLM to improvise; it locks the screen onto verified emergency instructions and pages the triage nurse directly!

**Sam:** That emergency banner is Chief-Medical-Officer-approved verbatim text stored right in code. An LLM can NEVER soften an urgent 'Call 911 now' warning into 'Maybe wait until morning'!

### Act 3: HIPAA Infrastructure: BAA Endpoint, Zero Retention & Scrubbed Logs

**Sam:** Every hospital InfoSec audit starts with three hard cloud checks! First: a signed Business Associate Agreement covering your exact model endpoint inside your private cloud VPC, NEVER a standard consumer API key! Second: contractual Zero Data Retention so patient transcripts never hit abuse-monitoring human reviewers! Third: automated PHI log scrubbing so patient names, DOBs, and medical record numbers NEVER land in Datadog or error traces!

**Clara:** Encrypt every intake session with customer-managed KMS keys and bind access strictly to the logged-in clinic unit! Once the intake packet hands off to the EHR staging queue, wipe temporary session caches automatically!

### Act 4: Fail-Closed Non-Diagnostic Output Schema (PydanticAI Pattern)

**Clara:** Combine `insurance_claim_live_agent_team` with `agentic_typed_rag_pydanticai`! The conversational agent ONLY populates a structured intake notebook: chief complaint, onset date, current medications, and allergies! If a patient asks 'Should I double my blood pressure dose tonight?', a fail-closed Pydantic validator intercepts the intent and emits a deterministic clinic refusal routing the question straight to their physician!

**Sam:** Belt and suspenders: add a deterministic outbound policy guard from `ai_agent_governance` scanning every reply for banned diagnostic or prescription phrasing before it reaches the patient screen!

### Act 5: Asynchronous Staging Packet -> Licensed Clinician Sign-Off

**Sam:** Never grant an AI agent direct write privileges to active clinical chart tables! First, show the patient a plain-English summary of their answers so they fix typos on the spot! Second, push a `status=preliminary` FHIR draft bundle into the clinic's pending queue! Only a licensed nurse or physician clicks Sign to promote that draft into the permanent medical record!

**Clara:** Meanwhile, a background worker cross-checks the patient's insurance eligibility and flags missing vaccination forms before the doctor even knocks on the exam-room door!

### Act 6: Clinical Safety Evals & Offline Red-Team Regression Pack

**Clara:** Gate every single code change on a Clinical Safety Regression Pack! Run fifty urgent emergency phrasing variants. including typos and slang. verifying one hundred percent hit the deterministic red-flag bypass! Run thirty adversarial dosing questions verifying one hundred percent fail closed with zero clinical advice!

**Sam:** Use 100 percent synthetic fake patients in CI. NEVER real patient records. and assert that stdout logs contain zero fake SSNs, names, or birth dates!

### Act 7: Takeaway: Deterministic Safety Above Generative Convenience

**Clara:** Lock in Blueprint Twenty-Nine! In safety-critical domains, deterministic red-flag code fires BEFORE the LLM, BAA zero-retention walls protect every byte, typed schemas forbid diagnoses, and licensed humans sign every record! Next up: Blueprint Thirty, building a Real-Time Treasury Wire and Fraud Anomaly Desk!

**Sam:** Grab our HIPAA safety architecture checklist and `awesome-llm-apps` reference links inside the Episode Thirteen study guide!
