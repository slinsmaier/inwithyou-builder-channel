# S15 Ep 14: Capstone Ch 14: Permissioned Hybrid RAG, Verbatim Page Citations & Clean Refusals

> **Series:** The Corporate Builder Capstone: Meridian Global End-to-End Build (Phase 3 · Guarded AI Layer, Verified RAG, Blind Panels & Evals)  
> **Mental Model:** Cleared Law Librarian Passing Only Your Entity's Folders With Sticky-Noted Exact Page Quotes  
> **Target Runtime:** ~5.7 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Legal Counsel wants to ask 'Which German logistics contracts include uncapped indemnity?' across 1,200 MSAs. Clara and Sam build Meridian's permissioned Hybrid RAG combining pgvector + keyword BM25 under Postgres FORCE RLS, Pydantic citation validators, and deterministic insufficient-evidence refusals.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Dumping every subsidiary's PDFs into an un-permissioned vector store, relying purely on semantic embeddings that miss exact SKU/clause numbers, and letting the LLM guess answers without verbatim citations.
- **Production Rule:** Run Hybrid Search (Postgres `pgvector` semantic similarity + full-text BM25 keyword search + reranking) strictly inside the user's `FORCE RLS` transaction, enforce a typed Pydantic citation schema (`agentic_typed_rag_pydanticai` pattern from `Shubhamsaboo/awesome-llm-apps`), verify quoted spans exist verbatim in retrieved chunks, and emit deterministic refusals below relevance threshold.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Build Meridian Global's Legal Clause Search RAG pipeline (`agents/clause_rag.py`) inspired by `agentic_typed_rag_pydanticai` in `Shubhamsaboo/awesome-llm-apps`: combine Postgres `pgvector` + `tsvector` BM25 inside the user's `FORCE RLS` session, enforce Pydantic `CitedAnswer(answered, citations=[{doc_id, page, verbatim_quote}])`, programmatically verify every quote appears in retrieved text, and return `insufficient_evidence` when relevance drops below threshold.
```

### Architecture / InfoSec Review Question

> Can a Chicago user's RAG query ever retrieve a chunk from a Frankfurt contract, and what stops the model from inventing a fake contract page number?

### Drop-In `AGENTS.md` Rule

- **S15-14:** Run enterprise RAG inside database RLS permissions using Hybrid Search (BM25 + vector), enforce typed verbatim citations verified against retrieved chunks, and fail closed with a deterministic refusal when evidence is absent.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Typed verbatim citation validation and deterministic refusal when retrieval relevance falls below threshold
- [local_hybrid_search_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/local_hybrid_search_rag) — Hybrid BM25 keyword + dense vector search with reranking for high-recall enterprise retrieval

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Basic Vector Search Breaks Legal & Procurement Questions

**Clara:** Welcome to Chapter Fourteen! Now we wire Journey Four for Meridian's General Counsel: searching twelve hundred supplier contracts for indemnity, auto-renewal, or termination clauses in three seconds! Watch why basic vector-only tutorials fail here! Pure semantic embeddings struggle with exact contract IDs like `MSA-4092` or exact clause numbers like `Section 14. 2`!

**Sam:** Hold this mental model: A Cleared Law Librarian Searching ONLY Your Subsidiary's Vault By Both Exact Index Number And Concept, Handing Back Sticky-Noted Exact Page Quotes! And if no contract mentions it, the librarian truthfully says 'Not found' instead of guessing!

### Act 2: Step 1: Hybrid Search Inside Postgres FORCE RLS (Zero Permission Drift!)

**Sam:** Remember Chapter Two when we chose single Postgres with `pgvector`? Watch it pay off hugely right now! Every search executes inside the user's `FORCE RLS` transaction! We run Hybrid Search combining Postgres full-text BM25 keyword matching for exact IDs PLUS `pgvector` cosine search for legal concepts, then merge and rerank the top six chunks!

**Clara:** Because Postgres applies our `FORCE RLS` subsidiary prefilter BEFORE ranking chunks, a Chicago lawyer's search NEVER even loads a German contract vector into memory! And archived contracts drop out cleanly inside the exact same SQL transaction!

### Act 3: Step 2: Typed Verbatim Citation Enforcement (Crediting awesome-llm-apps!)

**Clara:** Now we apply the typed citation pattern documented in Shubham Saboo's open-source `awesome-llm-apps` repository (`agentic_typed_rag_pydanticai`)! Our gateway requires a strict Pydantic `CitedAnswer` response! Whenever `answered` is true, the model MUST return at least one `Citation` object containing `contract_id`, `page_number`, and a verbatim `quoted_span`!

**Sam:** Then deterministic Python checks EVERY citation BEFORE showing a word to Legal! Does `contract_id` actually belong to the retrieved top-six chunks? Does that exact verbatim quote substring exist on that exact PDF page? If the model fabricated or misquoted even one citation, our validator rejects the output automatically!

### Act 4: Step 3: Fail-Closed Deterministic Refusals When Evidence Is Weak

**Sam:** What if Legal asks 'Do any suppliers carry a force-majeure cyber exclusion?' and zero uploaded contracts contain that phrase? Standard chatbots cheerfully improvise plausible legal advice! Meridian checks retrieval relevance FIRST! If top rerank scores sit below our threshold, deterministic code short-circuits and returns a clean `insufficient_evidence` refusal!

**Clara:** And when evidence IS verified, our UI renders clean prose alongside clickable page chips (`Acme MSA · p.14`) opening the exact highlighted PDF paragraph side-by-side! Notice we keep raw chunk IDs completely out of prose so Legal reads cleanly! Lawyers verify every quote straight against signed PDF ink in one click!

### Act 5: 3 Mandatory RAG Regressions Wired Straight Into CI Gate Six

**Clara:** Four crisp automated tests stay permanently locked in CI! Cross-subsidiary query returns zero foreign chunks. Unanswerable question triggers clean refusal. Fabricated citation fails Pydantic validation. And exact contract IDs always rank Top One via BM25!

**Sam:** Legal now answers cross-country indemnity audits in ten seconds instead of five days, clicking straight to signed PDF ink every single time! That turns Legal from a nervous skeptic into Meridian Spend Hub's loudest champion during executive steering reviews! Every single clause check stays auditable, private, and grounded straight in original signed pages!

### Act 6: Chapter 14 Locked: RLS Hybrid RAG, Verbatim Quotes & Honest Refusals

**Clara:** Chapter Fourteen is locked! Meridian's Legal search runs Hybrid BM25 plus `pgvector` inside Postgres `FORCE RLS`, verifies verbatim quotes deterministically, and refuses cleanly when evidence is missing! Next up in Chapter Fifteen: extracting messy supplier rate cards from PDFs using LLM Proposers plus a Deterministic Post-Generation Claim Verifier!

**Sam:** Grab `clause_rag. py` and our Pydantic citation validator inside the Chapter Fourteen study guide! See you in Chapter Fifteen!
