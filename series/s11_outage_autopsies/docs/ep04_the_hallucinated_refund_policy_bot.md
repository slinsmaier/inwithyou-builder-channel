# S11 Ep 04: The AI Support Bot That Invented a 90-Day Refund Policy ($180K Legal Bill)

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · AI Hallucination & Commercial Liability)  
> **Mental Model:** NTSB Black-Box Investigation of a Junior Clerk Signing Unauthorized Checks  
> **Target Runtime:** ~5.9 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A travel and software vendor launches a friendly LLM helpdesk widget wired to basic RAG over its public help center. When a frustrated customer asks about bereavement and downgrade refunds, the retriever pulls an outdated 2021 draft memo and the LLM smoothly invents a '90-day full refund guarantee.' Screenshots go viral, regulators cite apparent authority, and Legal eats $180,000 in honored refunds. Inspired by typed citation verification patterns in Shubham Saboo's awesome-llm-apps, Clara and Sam trace the exact refusal and verification gates that prevent AI liability.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Wiring a polite customer-facing LLM directly to an uncurated vector index with free-text output and zero citation enforcement, refusal floor, or post-generation numeric policy verification.
- **Production Rule:** Index only approved, effective-dated policy documents, enforce a typed response schema (`answered=True` requires verbatim `chunk_id` + `quoted_span` verified against retrieved chunks; below `min_relevance`, emit a deterministic refusal handing off to a human), and run a deterministic post-generation verifier on every dollar amount, day window, and eligibility rule.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Harden our customer-facing policy RAG bot against commercial hallucination: add effective-date document metadata filtering, a Pydantic typed output validator requiring verbatim retrieved citations or deterministic human handoff refusal, and a deterministic post-check for every number, day window, and refund commitment.
```

### Architecture / InfoSec Review Question

> If a customer asks an edge-case policy question not clearly answered in our current signed Terms of Service, does our bot fail closed with a deterministic refusal and human escalation, or can it improvise a legally binding promise?

### Drop-In `AGENTS.md` Rule

- **S11-04:** Never ship a customer-facing policy bot without typed citation validation, effective-dated source indexing, deterministic fail-closed refusals below relevance thresholds, and post-generation verification of all numbers and commitments.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Typed Pydantic @model_validator enforcing verbatim chunk citations and deterministic insufficient_evidence refusals
- [financial_claim_verifier](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/financial_claim_verifier) — Post-generation deterministic verification of numbers, dates, and policy claims against authoritative sources

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box: One Viral Screenshot Triggers $180,000 in Binding Claims

**Clara:** Welcome to Autopsy Four! Today we examine a meltdown every General Counsel and VP of Support loses sleep over: an AI support chatbot that politely invented a legally binding refund guarantee!

**Sam:** Black-box timeline: Tuesday evening, a customer asks the brand-new AI support widget whether an annual contract qualifies for a retroactive ninety-day cancellation refund. The bot replies warmly, 'Yes! Submit your ticket within ninety days and we guarantee a full refund!' The customer takes a screenshot, cancels, and posts the chat transcript on Reddit! Within forty-eight hours, dozens of accounts cite the exact same bot transcript!

**Clara:** And here is the legal reality proven in real court rulings: telling a judge 'our chatbot made a mistake, it is a separate legal entity' fails completely! Your company owns every word published on your official website!

### Act 2: The Mental Model: A Polite Junior Clerk Who Hates Saying 'I Do Not Know'

**Clara:** Picture our mental model: A Brand-New Front-Desk Clerk Trained Only To Make Customers Smile! Large language models are reward-trained to be helpful, fluent, and reassuring. When a customer asks a tricky refund question, an unguarded LLM hates saying 'I am not sure, let me transfer you to a human.' Instead, it blends two fuzzy document fragments and writes a confident, eloquent check your CFO never signed!

**Sam:** Forensic audit found THREE stacked failures! Failure One: the team dumped their ENTIRE Google Drive into the vector store, including an archived 2021 COVID temporary-relief draft! Failure Two: there was zero similarity cutoff, so weak matches still fed the prompt. Failure Three: zero code checked whether the bot's '90 days' number actually existed in the live 2026 Terms of Service!

### Act 3: Forensic Evidence: Free-Text RAG Without a Refusal Contract

**Sam:** Look at the three lines of tutorial code that went straight to production! Search the vector store, tell the LLM 'be helpful and answer warmly,' and ship raw free-text directly to the customer's browser! Zero refusal threshold, zero verbatim quote verification, zero policy check!

**Clara:** Shout-out here to Shubham Saboo and the open-source `awesome-llm-apps` repository! Two canonical patterns in that repo, `agentic_typed_rag_pydanticai` and `financial_claim_verifier`, nail the exact architectural cure for this meltdown!

### Act 4: The 3-Layer Cure: Typed Citations, Fail-Closed Refusal & Claim Verifier

**Clara:** Layer One is Curated, Effective-Dated Indexing: only signed, currently active policy documents enter the index, tagged with `status=active` and `effective_date`! Layer Two is Typed Citation Enforcement! Deterministic code requires structured JSON where `answered=true` MUST carry a real `chunk_id` and verbatim `quoted_span` verified against the retrieved text. If relevance falls below threshold or the quote fails exact-string verification, code forces a deterministic refusal and opens a human support ticket!

**Sam:** And Layer Three is Post-Generation Claim Verification! Even when retrieval finds the right page, LLMs still misread tables or mix up fourteen-day trial windows with ninety-day enterprise terms! A deterministic post-verifier inspects every single number, percentage, day window, and dollar promise in the draft reply against the cited clause BEFORE the customer ever sees a single word!

### Act 5: Why Red-Teaming Refusals Beats Testing Happy Questions

**Sam:** Look at the Golden Eval mistake that let this bot ship! The team tested thirty normal FAQ questions and cheered at ninety-seven percent accuracy. They wrote ZERO negative trap questions asking about made-up discounts, expired 2021 rules, or grey-area legal exceptions!

**Clara:** Half of your Golden Eval suite MUST be unanswerable traps where the ONLY passing grade is `answered=false` plus a polite human escalation! One single invented promise blocks deployment automatically.

### Act 6: Free-Text Improvisation vs. Fail-Closed Typed Verification

**Sam:** Customers respect an honest bot that says, 'That cancellation needs a specialist, I opened priority ticket 482 right now.' That beats a smooth lie sparking a billing fight every single time!

**Clara:** If deterministic code cannot verify the exact active policy clause and every single number inside the draft, the reply never leaves your server.

### Act 7: Autopsy Closed: Cite Verbatim, Verify Numbers, or Escalate Cleanly

**Sam:** Index only active signed policies and enforce verbatim citations plus deterministic refusal contracts inspired by Shubham Saboo's `awesome-llm-apps`! Verify every number post-generation and gate deploys on refusal evals.

**Clara:** Grab our Case 04 Policy Bot Safety Checklist and links to `awesome-llm-apps` in the guide. Next in Autopsy Five, we open the black box on two polite AI agents. Stuck in a holiday-weekend retry loop, they burned forty-eight thousand dollars in tokens before Monday!
