# S07 Ep 03: The 8-Stage RAG Ladder & Typed Citation Refusal

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 1 · Routing, Grounding & Verification)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An employee Benefits bot retrieves three HR paragraphs mentioning dental plans, misses the new orthodontics cap, and confidently invents a $3,000 benefit limit that triggers forty angry HR tickets.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders wire a basic chunk-and-vector RAG chain with a polite prompt asking the model to 'only answer from context,' which still hallucinates confident answers whenever retrieval returns weak matches.
- **Production Rule:** Climb the 8-Stage RAG Ladder only as far as accuracy demands (Hybrid + Rerank -> DB Routing -> Corrective RAG -> Typed Citations), and enforce Pydantic validators so answered=True fails closed without verbatim chunk_id quotes above a minimum relevance threshold.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Upgrade our RAG pipeline with hybrid BM25 plus vector reranking and a typed output schema: enforce a deterministic validator requiring non-blank verbatim Citation(source, chunk_id, quoted_span) verified against retrieved chunks whenever answered=True, and emit an automatic insufficient_evidence refusal below min_relevance.
```

### Architecture / InfoSec Review Question

> What happens in deterministic code when a user asks about a policy that is missing from your knowledge base, and how do you prove every cited quote actually exists in the retrieved chunk?

### Drop-In `AGENTS.md` Rule

- **S07-03:** Never rely on prompt politeness to prevent RAG hallucinations: enforce typed citation schemas with deterministic validators mapping every quote to a retrieved chunk_id, and fail closed to insufficient_evidence below minimum relevance.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Pydantic @model_validator enforcing verbatim Citation(source, chunk_id, quoted_span) and deterministic refusal
- [local_hybrid_search_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/local_hybrid_search_rag) — BM25 keyword + dense vector hybrid retrieval with reranking for private docs
- [corrective_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/corrective_rag) — Grading retrieved chunks for relevance before rewriting queries or falling back
- [rag_database_routing](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/rag_database_routing) — Domain-collection routing with session isolation

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Confident $3,000 Orthodontics Hallucination

**Sam:** Our HR team launched an internal Benefits Q and A bot with a system prompt screaming: 'ONLY answer from uploaded handbooks! ' Day three, an employee asked about adult orthodontics coverage. Vector search grabbed three generic dental paragraphs, and the bot cheerfully invented a three-thousand-dollar reimbursement cap!

**Clara:** Language models are trained to be helpful! When you hand a model three vaguely related paragraphs and ask a question, politeness prompts lose to helpfulness every single time. The fix lives inside the RAG tutorials in Shubham Saboo's Awesome LLM Apps repository on GitHub.

**Sam:** There are dozens of RAG tutorials out there! How does Shubham Saboo's repo organize them into a practical upgrade path?

### Act 2: Climbing The RAG Ladder Only As High As Accuracy Needs

**Clara:** Think of RAG as an eight-stage ladder where you stop climbing the moment your accuracy target is met! Stage One is a basic chunk-and-vector chain, strictly a baseline. Stage Two is Hybrid Search plus Reranking, combining exact keyword matching with vector meaning so exact policy IDs stop disappearing.

**Sam:** Stage Three adds Database Routing so an HR question hits only the HR collection instead of mixing in Sales slide decks. And Stage Four is Corrective RAG, where a grader scores retrieved chunks first and rewrites weak queries before drafting any answer!

**Clara:** Those four rungs fix retrieval quality. Yet for any high-stakes corporate bot, you MUST jump straight to Stage Seven: Typed Citation-Enforced RAG!

### Act 3: Typed Citations & Deterministic Refusal In Code

**Clara:** Look at the Typed RAG PydanticAI build in Shubham Saboo's Awesome LLM Apps repo! Instead of trusting raw text, deterministic Python enforces a strict output contract using a model validator. First, if top retrieval relevance falls below a hard minimum threshold, code immediately emits a structured insufficient-evidence refusal without letting the model riff!

**Sam:** And even when relevance passes, answered equals true is rejected by code unless every citation carries a real source name. A real chunk ID from this exact retrieval call, and a non-blank verbatim quoted span!

**Clara:** On our analyst floor, an analyst cannot hand the CFO a memo with a made-up footnote! Code literally checks whether the quoted sentence sits on the retrieved page before showing one word to the employee.

**Sam:** What if HR or Legal refuses to upload sensitive drafts to an external cloud vector database? In Awesome LLM Apps, the Local Hybrid Search RAG build runs BM25 keyword plus dense embeddings plus reranking locally with upload caching. Private documents stay inside your firewall!

### Act 4: AI Default Trap vs. Fail-Closed Typed RAG

**Sam:** That gives us a super clean launch test! Feed the bot ten questions whose answers are NOT in the handbook. A production RAG app must fail closed ten out of ten times with insufficient evidence.

**Clara:** Employees forgive 'This policy is not in the 2026 handbook, contact HR' in one second. One fake three-thousand-dollar benefit destroys trust across the whole company!

**Clara:** Here is an operational bonus: log every insufficient-evidence refusal into a weekly dashboard! Within two weeks, HR sees the exact five policy gaps employees keep asking about and fixes the real handbook! Drop that typed refusal check straight into your pull request CI checks so nobody silently weakens the threshold next quarter.

### Act 5: Cite Verbatim Chunks Or Refuse Deterministically

**Sam:** Climb the RAG ladder only as high as accuracy demands, keep retrieval narrow, and lock answers behind deterministic citation and refusal validators.

**Clara:** Yet even when RAG retrieves the exact right financial table on page fourteen, models STILL grab the wrong column! Next in Episode Four: Post-Generation Claim Verification!
