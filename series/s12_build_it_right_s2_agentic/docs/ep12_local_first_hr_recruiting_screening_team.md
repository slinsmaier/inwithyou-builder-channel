# S12 Ep 12: Blueprint 28: Local-First Private HR Recruiting & Resume Screening Team

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Local-First PII & High-Risk Compliance)  
> **Mental Model:** Sealed HR Reading Room Where Resumes Never Leave The Building And Only Humans Sign Offers  
> **Target Runtime:** ~7.4 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Recruiters drown in 800 resumes per open role, yet uploading candidate PII to public LLM APIs triggers GDPR, NYC Local Law 144, and EU AI Act high-risk employment traps. Inspired by Shubham Saboo's awesome-llm-apps (`ai_recruitment_agent_team` and `local_hybrid_search_rag`), Clara and Sam build a local-first HR screening assistant with blind rubric scoring, zero external PII egress, and strict human-only hiring decisions.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Sending candidate PDFs straight to a consumer cloud LLM with a vague prompt like 'pick the top 10 and auto-email rejections,' violating employment-bias laws, GDPR, and EU AI Act rules.
- **Production Rule:** Run local/private-VPC inference (Ollama/vLLM) + `local_hybrid_search_rag` with zero external egress, deterministically strip names/photos/dates/zip codes before LLM rubric extraction, show structured evidence matches against job requirements without auto-rejecting anyone, keep invite/decline buttons strictly human-triggered, and auto-purge raw resumes on retention schedules.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our Private HR Screening Team based on `ai_recruitment_agent_team` and `local_hybrid_search_rag` from Shubhamsaboo/awesome-llm-apps: (1) local/VPC model runtime + hybrid BM25/vector search with outbound internet blocked at firewall level, (2) deterministic PII-redaction pre-processor stripping name, address, graduation year, and gender proxies before structured rubric matching, (3) zero auto-rejection or auto-email capability (human-only ATS decision), and (4) immutable EU AI Act bias-audit log + 90-day auto-purge.
```

### Architecture / InfoSec Review Question

> Can our HR screening tool ever auto-reject a candidate or send an interview email without a human recruiter review, and how do we prove to Legal that zero candidate PII left our private VPC?

### Drop-In `AGENTS.md` Rule

- **S12-12:** For regulated HR and employment workflows, run inference inside private VPC/local runtimes with outbound egress blocked, strip demographic proxies deterministically before rubric extraction, forbid automated rejections, and retain immutable human-decision audit logs.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai_recruitment_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_recruitment_agent_team) — Role-bound recruiting team where agents extract, compare, and draft while humans strictly retain final approve, invite, and decline decisions plus local Ollama privacy option
- [local_hybrid_search_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/local_hybrid_search_rag) — 100% private local/VPC hybrid BM25 + dense vector retrieval with reranking so sensitive HR resumes never egress to third-party SaaS APIs

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: 800 Resumes Meets EU AI Act High-Risk Law

**Clara:** Welcome to Episode Twelve of Build It Right Season Two! Today we build Blueprint Twenty-Eight: a Local-First Private HR Recruiting and Resume Screening Team! This design builds on `ai_recruitment_agent_team` and `local_hybrid_search_rag` from Shubham Saboo's `awesome-llm-apps` repository.

**Sam:** Our Talent team receives eight hundred resumes in forty-eight hours for every product manager opening! They desperately want help spotting qualified builders quickly! Yet Recruiting sits squarely inside EU AI Act High-Risk rules, GDPR privacy law, and New York bias-audit regulations! One sloppy auto-reject bot triggers a million-dollar lawsuit!

**Clara:** Hold this mental model: A Sealed HR Reading Room Where Resumes Never Leave The Building And Only Humans Sign Offers! Notice two hard locks: ZERO candidate data exits your corporate network, and ZERO candidate gets auto-rejected by an algorithm!

### Act 2: Zero-Egress Local / VPC Runtime + Hybrid Search

**Sam:** Borrow the local-first stack from `local_hybrid_search_rag` and the Ollama mode in `ai_recruitment_agent_team`! Run an open-weights model inside your company's private VPC or dedicated GPU box with outbound public internet blocked at the firewall! Pair keyword BM25 search with local dense embeddings so exact skills like `SQL`, `SOC2`, and `NetSuite` match alongside semantic role history!

**Clara:** When your Data Protection Officer verifies zero third-party AI subprocessors receive candidate resumes, a six-month privacy review shrinks to two weeks!

### Act 3: Deterministic Blind-Redaction Pre-Processor Before Scoring

**Clara:** Before the local LLM reads a single resume, run a deterministic Python redaction pass! Strip candidate full name, email, phone, street address, zip code, photos, graduation years, and pronouns, replacing them with an opaque token like `CANDIDATE_4092`! That cuts bias proxies BEFORE scoring even begins!

**Sam:** And forbid mystery '87 out of 100' black-box scores! Instead, the Extractor Agent maps each job requirement to exact verbatim resume quotes! For example: 'Managed SOC2 Type II audit' -> matched verbatim to line fourteen of `CANDIDATE_4092`! If a requirement is missing, it marks 'Not Mentioned' cleanly!

### Act 4: The Human-Only Decision Gate (Invite, Hold, Decline)

**Sam:** Look at the strict permission split in `ai_recruitment_agent_team`! Our AI team holds read-only access to the ATS! It can extract skills, compare evidence side by side, and draft personalized interview questions! It holds ZERO credentials to change candidate status, send rejection emails, or book calendars!

**Clara:** Every single candidate stays visible in the recruiter's queue! A human recruiter reviews the evidence matrix, inspects the original resume on click, and triggers every Invite or Decline inside Greenhouse or Workday directly!

### Act 5: Bias Audit Logs & Automated GDPR Retention Purge

**Clara:** Wire two final governance jobs before going live! First: log the exact prompt version, model hash, rubric criteria, and human decision code for every requisition so Legal can run quarterly disparate-impact audits effortlessly! Second: enforce an automated ninety-day hard purge across Postgres, vector indexes, and Object Storage so deleted GDPR applicants truly vanish!

**Sam:** Add a clear two-sentence AI disclosure notice on the careers page. State plainly that human recruiters make every hiring decision, and let candidates opt out of AI summarization anytime!

### Act 6: Testing For Bias Drift & Redaction Leaks Offline

**Sam:** Run a Paired Resume Swap test inside CI! Feed two identical resumes carrying different names, universities, and graduation dates into your pre-processor! Your test asserts both produce the EXACT same stripped text and identical evidence matrix! If outputs differ by one line, the build fails!

**Clara:** Pair that with a unit test confirming zero outbound HTTP calls outside `localhost` or your private VPC model endpoint! That single test suite gives Employment Counsel concrete proof instead of hand-waving!

### Act 7: Takeaway: Local Runtime + Blind Rubric + Human Gate

**Clara:** Lock in Blueprint Twenty-Eight! Keep candidate data inside private local runtimes, strip bias proxies deterministically, show verbatim evidence instead of black-box scores, and reserve every hiring decision strictly for humans! Next up: Blueprint Twenty-Nine, building a HIPAA Clinical Triage Desk where safety rules override AI instantly!

**Sam:** Grab the `ai_recruitment_agent_team` and `local_hybrid_search_rag` attribution links plus our blind-rubric checklist in the Episode Twelve study guide!
