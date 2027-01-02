# S16 Ep 22: Field Clinic 22: Fixing A Corporate RAG Bot That Keeps Hallucinating Policy Answers

> **Series:** Corporate Builder Field Clinics: Rapid-Fire Troubleshooting & Q&A (Block 4 · AI Security, Cost Blowups & Day-2 Survival)  
> **Mental Model:** Optometrist Testing Four Exact Lenses Until The Eye Chart Snaps Into Razor Focus  
> **Target Runtime:** ~4.1 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

You uploaded 300 HR and expense PDFs into a vector database, and your RAG chatbot STILL invents fake travel limits and cites expired 2022 policies! Clara and Sam diagnose the 4 exact failure stages and prescribe the verified cure from awesome-llm-apps.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Blaming the LLM model and endlessly tweaking temperature or system-prompt adjectives while feeding stale, poorly chunked, un-reranked retrieval snippets.
- **Production Rule:** Fix retrieval BEFORE blaming the model using 4 concrete upgrades modeled on `Shubhamsaboo/awesome-llm-apps` (`local_hybrid_search_rag`, `agentic_typed_rag_pydanticai`, `financial_claim_verifier`): (1) Prune expired docs & chunk by section headings (not blind 500-char splits), (2) Upgrade vector-only to Hybrid BM25 + vector + reranker, (3) Enforce Pydantic verbatim citations verified against chunks, and (4) Short-circuit deterministic refusals below relevance threshold.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Diagnose our hallucinating policy RAG bot by logging the exact top-6 retrieved chunks first: prune expired policy versions, switch from naive character chunking to section-aware chunks with metadata, enable Hybrid BM25 + vector reranking, and add Pydantic verbatim quote validation plus deterministic insufficient-evidence refusal (inspired by `agentic_typed_rag_pydanticai` in `Shubhamsaboo/awesome-llm-apps`).
```

### Architecture / InfoSec Review Question

> Before tuning prompts, did we inspect the actual retrieved chunks to prove stale documents were pruned and that weak retrieval triggers a hard refusal?

### Drop-In `AGENTS.md` Rule

- **S16-22:** Debug RAG hallucinations by inspecting retrieved chunks first: remove expired docs, chunk by logical sections, upgrade to Hybrid BM25 + vector + reranking, verify verbatim quotes in code, and fail closed when relevance is weak.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Verbatim citation assertion and strict threshold refusal curing policy RAG hallucinations
- [local_hybrid_search_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/local_hybrid_search_rag) — Hybrid BM25 + vector retrieval and reranking for exact policy codes and exceptions

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Stop Tweaking The Prompt! 80% Of RAG Hallucinations Are Retrieval Bugs

**Clara:** Welcome to Block Four: AI Security, Cost Blowups, and Day-Two Survival! First emergency patient: 'We uploaded three hundred HR and travel policy PDFs into a RAG bot. It STILL tells staff they can expense business-class flights on two-hour hops! ' Stop tweaking temperature! Eighty percent of RAG hallucinations are retrieval bugs, NEVER model bugs!

**Sam:** Hold this mental model: An Optometrist Clicking Four Exact Diagnostic Lenses Until The Blurry Eye Chart Snaps Into Razor Focus! First step in every RAG clinic: print the exact top-six chunks handed to the model!

### Act 2: Fixes 1 & 2: Delete Stale 2022 Docs & Upgrade To Section Chunks + Hybrid Search

**Sam:** Print those retrieved chunks and watch two instant culprits jump right off the screen! Culprit One: your vector index STILL contains three conflicting outdated 2021 and 2022 PDFs alongside 2027 rules! Purge expired versions and filter strictly on `status = 'active'`! Culprit Two: naive 500-character chopping sliced a travel-limit table cleanly in half!

**Clara:** Switch immediately to section-aware chunking keeping tables intact. Upgrade vector-only search to Hybrid BM25 keyword plus dense vector search with a fast reranker. Following `local_hybrid_search_rag` in Shubham Saboo's open-source `awesome-llm-apps` repository!

### Act 3: Fixes 3 & 4: Typed Verbatim Citations & Hard Deterministic Refusal!

**Clara:** Now snap Lenses Three and Four in place using the `agentic_typed_rag_pydanticai` pattern from `awesome-llm-apps`! Lens Three: require a typed `CitedAnswer` carrying an exact verbatim `quoted_span` verified by Python substring match against the retrieved chunk! Lens Four: if top rerank relevance drops below your threshold, short-circuit in deterministic code returning 'Not found in active policy documents' BEFORE the LLM even tries guessing!

**Sam:** And whenever answers cite dollar caps or mileage rates, add a tiny deterministic post-check confirming the exact number exists verbatim on the cited policy page!

### Act 4: Measure Before & After On A 25-Question Golden Policy Sheet

**Sam:** Build a quick twenty-five-question test sheet containing fifteen real employee questions, five tricky version-change traps, and five completely unanswerable questions! Run it before and after our four fixes and watch fabricated policy answers plummet straight to ZERO!

**Clara:** Pair that with nightly manifest sync deleting vector chunks whenever HR retires a SharePoint policy, and your RAG bot stays accurate all year! Here is the fastest twenty-minute diagnostic when an executive screenshots a wrong answer from your RAG policy bot. Never start by rewriting the system prompt! Open your retrieval trace log for that exact `trace_id` and inspect the raw Top-Six text chunks actually handed to the LLM. Eight times out of ten, you will see immediately either that an expired 2022 policy PDF outranked the current 2027 update. Or that the vital exception paragraph was sliced off at a naive token boundary.

### Act 5: Always Inspect Retrieved Chunks First, Every Single Time!

**Clara:** Keep this reflex forever: whenever a RAG bot says something crazy, NEVER edit the prompt until you read the exact six chunks retrieved! Ninety percent of the time, the culprit stares right back at you! Fix retrieval first with heading-aware chunks, active-status metadata filters, and hybrid BM25 plus dense reranking. Then add our deterministic Citation Validator from `Shubhamsaboo/awesome-llm-apps`. Assert every quoted policy clause appears verbatim inside the retrieved source chunk before returning a single word to the employee. Zero fake policy quotes can ever slip past deterministic code.

**Sam:** Next emergency patient walking into Clinic Twenty-Three. Finance emails at eight AM screaming 'Why did our OpenAI and Vertex token bill just TRIPLE overnight?! ' Let us triage it in five minutes!

### Act 6: Clinic 22 Prescribed: Prune Stale Docs, Hybrid Search, Verbatim Quotes & Refusal!

**Clara:** Clinic Twenty-Two prescription locked! Click all four optometrist lenses into place, clean chunks, hybrid reranking, verbatim quote checks, and deterministic refusals, and hallucinations evaporate! See you in Clinic Twenty-Three!

**Sam:** Grab our 4-Fix RAG Diagnostic Checklist inside the Clinic Twenty-Two study guide! See you in Clinic Twenty-Three!
