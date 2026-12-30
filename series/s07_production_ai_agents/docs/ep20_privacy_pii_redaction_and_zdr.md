# S07 Ep 20: Privacy, PII Redaction & Zero Data Retention (ZDR)

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 3 · Cost, Observability, Privacy & Launch Gates)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A team sends real employee SSNs and customer MSAs through a consumer-tier API key with 30-day vendor retention and human abuse review; Legal freezes the launch for four months.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders wire consumer or free-tier LLM keys that retain prompts for 30 days or allow training, send raw SSNs and customer names straight to external APIs, and upload unredacted screenshots or contracts.
- **Production Rule:** Classify every data field by sensitivity tier first: sign contractual Enterprise Zero Data Retention (ZDR) with regional endpoints, scrub and tokenize PII before leaving your backend (re-hydrating locally), apply two-pass privacy redaction on media, and keep Tier 3 crown-jewel workloads on private VPC or local Ollama deployments.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Harden our AI privacy layer before Legal review: enforce Enterprise ZDR model endpoints with regional residency, add a deterministic pre-LLM PII tokenizer replacing SSNs, emails, and account IDs with placeholders (re-hydrating only inside our backend), verify zero raw PII enters logs or caches, and document a private VPC/local Ollama option for Tier 3 docs.
```

### Architecture / InfoSec Review Question

> Do we hold a signed Enterprise Zero Data Retention agreement for every external model endpoint, what PII is stripped BEFORE prompts leave our VPC, and where are prompts cached or logged?

### Drop-In `AGENTS.md` Rule

- **S07-20:** Never send corporate or customer data over consumer LLM tiers: require signed Enterprise ZDR with regional residency, deterministically redact or tokenize PII before inference, apply two-pass redaction on screenshots/media, and keep Tier 3 crown-jewel workloads inside private VPC or local models.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [plugins/open-capture](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/plugins/open-capture) — Automatic two-pass privacy redaction plus 100% local draft inspection before external sharing
- [ai_legal_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_legal_agent_team) — Local Ollama deployment option for sensitive legal contracts with human final sign-off
- [local_hybrid_search_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/local_hybrid_search_rag) — Fully private local hybrid search and reranking with zero cloud data egress

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Consumer API Key That Froze A Launch For Four Months

**Sam:** Nothing freezes an internal AI launch faster than a privacy surprise! An HR builder grabbed a personal developer API key to prototype an employee case summarizer. It worked cleanly until Legal read the vendor terms: thirty-day prompt retention plus human safety review! Because real employee medical notes and SSNs flowed through that key, the project stayed frozen for four months!

**Clara:** Passing Legal and Privacy review is completely predictable once you wire THREE concentric rings around our analyst floor. Contractual Zero Data Retention, Pre-LLM PII Masking, and Private Local Execution for crown-jewel documents!

**Sam:** Wait, tons of vendors claim 'we do not train on API data! ' Why does Corporate Legal still insist on formal Zero Data Retention, or ZDR?

### Act 2: Ring 1 & Ring 2: Signed ZDR & Deterministic Pre-LLM Masking

**Clara:** 'No training' often STILL keeps your prompts on vendor servers for thirty days for abuse monitoring, which can break HIPAA, GDPR, or attorney-client privilege! Signed Enterprise Zero Data Retention guarantees prompts and completions vanish from vendor memory the millisecond the response finishes, inside your approved EU or US region!

**Sam:** Even WITH signed ZDR, apply Ring Two: NEVER send raw SSNs, credit cards, or personal emails if the model does not need them! Deterministic code swaps 'Jane Doe' and her account ID into safe placeholder tokens like PERSON_1 and ACCT_1 before calling the LLM. Then swaps the real names back strictly inside your own private server!

**Clara:** And whenever your app touches screenshots or recordings, copy the two-pass privacy redaction inside Shubham Saboo's Open-Capture plugin. Scrub text secrets first, blur visual PII second, and keep every draft 100 percent local until a human approves!

### Act 3: Ring 3: Private VPC & Local Models For Crown-Jewel Data

**Sam:** When does a sensitive workflow warrant running models inside our own private cloud VPC or locally via Ollama?

**Clara:** Reserve private VPC or local Ollama for Tier Three crown-jewel workloads like unannounced M and A deals, board litigation, or regulated defense records! Look at Shubham Saboo's AI Legal Agent Team and Local Hybrid Search RAG inside Awesome LLM Apps. Both run end-to-end retrieval and drafting locally so zero bytes ever cross your corporate firewall.

**Sam:** Check regional data residency settings inside your cloud AI gateway too! Pin European employee traffic strictly to EU-region endpoints so prompts never bounce across borders during peak load.

**Clara:** Keep real customer files completely out of development laptops and test fixtures! Use synthetic fake contracts and fake names in every Git test suite so zero PII ever touches Staging.

### Act 4: AI Default Trap vs. 3-Ring Privacy Architecture

**Sam:** Check one sneaky hole too: NEVER share a semantic cache or vector index across tenants or permission groups! If an intern asks the same question a CFO asked ten minutes ago, tenant-scoped caching guarantees zero cross-user data bleed.

**Clara:** Bring Legal a one-page data-flow diagram showing signed ZDR, regional residency, pre-LLM PII tokenization. Tenant-scoped storage, and a four-month freeze becomes a one-week green light! Document every external AI sub-processor in your vendor registry so Procurement and GDPR data-processing addendums stay completely current year round.

### Act 5: Sign ZDR, Scrub Before Egress, And Keep Crown Jewels Private

**Sam:** Use signed Enterprise ZDR endpoints, tokenize PII before egress, redact media in two passes, and keep Tier Three crown jewels inside private VPC or local models.

**Clara:** Now your AI system is fast, safe, and private. Next in Episode Twenty-One: Measuring Real Enterprise AI ROI so your CFO funds Phase Two instead of cutting a vanity pilot!
