# S08 Ep 16: Blueprint 16: Enterprise Knowledge Wiki & Permission-Aware Verified RAG Hub (Capstone)

> **Series:** Build It Right: Corporate App Blueprints (Season 1 · Production AI & Operations Blueprints)  
> **Mental Model:** The National Library With Badge-Locked Wings & Verified Footnote Clerks  
> **Target Runtime:** ~5.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

In our Season 1 Finale, Clara and Sam unite every database, security, integration, cloud-ops, and agentic AI pattern across all 16 blueprints to architect a company-wide Enterprise Knowledge Wiki & Verified RAG Hub: Okta ACL-synchronized Postgres + pgvector hybrid search, native cross-modal PDF/diagram indexing, Pydantic verbatim chunk_id citations & honest refusal, document freshness/owner badges, 50-case Golden Eval CI, and a 1-page Production Runbook.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders index Confluence, Notion, and Google Drive into one flat global vector store ignoring per-document permissions, letting stale 2022 policies outrank 2026 rules, returning uncited guesses, and skipping Golden Evals.
- **Production Rule:** Architect a single-Postgres (+ pgvector) Knowledge Hub enforcing live Okta group ACLs via Postgres FORCE RLS BEFORE vector similarity ranking runs, combining BM25 + dense + native cross-modal embeddings, requiring typed verbatim chunk_id citations or fail-closed refusal, surfacing explicit doc owner & 90-day staleness badges, and gating every prompt/index edit on 50 Golden Evals.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Scaffold our Enterprise Knowledge Wiki & Verified RAG Hub cleanly: single Postgres + pgvector schema (wiki_docs, doc_chunks, acl_groups, doc_owners, refusal_logs) with FORCE RLS matching live Okta group claims BEFORE retrieval scoring, BM25 + dense hybrid search + reranker, native multimodal PDF page support, Pydantic verbatim chunk_id & min_relevance refusal validator, 90-day doc staleness badges, Enterprise ZDR + prompt caching, and a 50-case Golden Eval CI suite.
```

### Architecture / InfoSec Review Question

> When an employee is removed from the Finance Okta group at 10:00 AM, prove they cannot retrieve a single chunk from Finance wiki pages at 10:02 AM, and prove outdated 2023 policies cannot silently override 2026 rules.

### Drop-In `AGENTS.md` Rule

- **S08-16:** Build enterprise knowledge RAG strictly on permission-first retrieval (Postgres FORCE RLS filtering Okta ACLs before vector ranking), hybrid + cross-modal search, typed verbatim citation refusal, mandatory doc owner & freshness governance, Enterprise ZDR, and 50-case Golden Eval CI.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Typed Pydantic @model_validator enforcing verbatim chunk_id quotes and deterministic refusal
- [local_hybrid_search_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/local_hybrid_search_rag) — BM25 keyword + dense vector hybrid retrieval with reranking
- [multimodal_agentic_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/multimodal_agentic_rag) — Native cross-modal PDF/diagram retrieval with clean evidence trays separated from prose

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Season 1 Finale: One Company Brain That Never Leaks Or Lies

**Clara:** Welcome to Episode Sixteen, our Season One Grand Finale of Build It Right! Across fifteen blueprints, we engineered Finance portals, Tier-3 HR safes, SOC2 WORM vaults, offline field apps, and zero-token cron agents. Today we unite EVERY single layer into the flagship internal app every company dreams of: an Enterprise Knowledge Wiki and Permission-Aware Verified RAG Hub!

**Sam:** Right now our company knowledge sits scattered across Confluence, Notion, Google Drive, and Slack! Half the wiki pages are stale 2022 graveyards. Our first naive AI search bot accidentally surfaced a private Finance board memo to a new engineering hire! Leadership wants ONE trusted Knowledge Hub that respects every permission, flags stale docs, and cites verbatim truth!

**Clara:** Picture our Finale mental model: The National Library With Badge-Locked Wings, Stamped Edition Dates, And Verbatim Footnote Clerks! Your Okta badge physically unlocks ONLY your authorized wings BEFORE the clerk even walks the shelves. Every answer points straight to the stamped current edition, or calmly says 'not in our library! '

### Act 2: Layer 1: Single Postgres + pgvector & Pre-Retrieval FORCE RLS ACLs

**Clara:** Skip spinning up three exotic vector databases on Day One! One managed Postgres database running pgvector PLUS full-text search handles millions of corporate chunks cleanly inside ONE ACID perimeter! Here is the non-negotiable security law. Sync document Access Control Lists from Drive, Notion, and Okta groups into Postgres, and enforce ENABLE plus FORCE ROW LEVEL SECURITY BEFORE vector similarity runs! If an employee leaves the Finance Okta group at 10:00 AM, Finance chunks physically vanish from their search at 10:02 AM!

**Sam:** Remember why pre-filtering inside Postgres beats filtering AFTER retrieval! Post-filtering wastes top-ten vector slots on secret docs you throw away, leaving employees with empty results. AND one bug in app code leaks secret snippets straight into the LLM prompt!

**Clara:** Store a SHA-256 content hash on every ingested wiki page! Nightly sync workers re-chunk and re-embed ONLY pages whose hash actually changed, keeping embedding bills tiny and updates live inside five minutes.

### Act 3: Layer 2: Hybrid BM25 + Cross-Modal Search & Typed Verbatim Refusal

**Sam:** Now climb cleanly up the RAG ladder from Shubham Saboo's Awesome LLM Apps repo! Combine BM25 exact keyword matching (so exact policy codes like 'POL-409' never disappear) with dense vectors. Native cross-modal embeddings for architectural diagrams and PDF charts. Then rerank strictly to the top six authorized chunks!

**Clara:** Wrap generation inside a Pydantic model validator straight from Typed RAG PydanticAI. If top relevance scores below minimum threshold, fail closed immediately to 'No verified current company policy found: click here to notify Wiki Owners! ' Whenever answered equals true, require verified chunk_id verbatim quotes rendered cleanly in a side evidence tray beside readable prose!

### Act 4: Layer 3: Killing The Wiki Graveyard (Doc Owners & 90-Day Freshness)

**Sam:** Even perfect AI search returns garbage if your wiki is full of conflicting 2022 and 2026 travel policies! How do we keep the library spotless automatically?

**Clara:** Three tiny database rules change company culture overnight! First, every single canonical wiki doc requires a non-null human owner_id. If that employee offboards via Okta SCIM, ownership automatically reassigns to their manager! Second, docs unverified past ninety days display an Amber Stale badge and send ONE crisp Slack ping to their owner. Third, publishing a 2026 policy stamps superseded_by_id onto the 2024 doc, immediately excluding the old policy from default RAG retrieval!

**Sam:** New hires stop interrupting ten Slack channels to ask which PTO policy or deploy guide is current! Every answer shows the stamped current edition, real owner name, and clickable source passage.

### Act 5: Layer 4: Enterprise ZDR, FinOps Routing, Scrubbed Traces & Golden CI

**Clara:** Route routine wiki answers through signed Enterprise ZDR Flash models with static prompt caching on top and hard per-user daily caps! Log every trace PII-scrubbed with retrieved chunk_ids. Prompt_version, AND export weekly 'Top Unanswered Refusals' straight to Wiki Owners so missing handbook topics get written fast!

**Sam:** Lock main behind automated CI proofs. Cross-group ACL isolation under FORCE RLS, superseded 2024 policy never outranks 2026, fifty Golden Evals covering happy paths, missing-policy refusals. Prompt injections, plus a timed PITR restore drill and one-page RUNBOOK. md!

### Act 6: Season 1 Complete: All 16 Corporate App Blueprints Built Right

**Sam:** Sixteen complete end-to-end corporate app blueprints built right. From Expense Portals, HR Safes, Deal Desks, Legal Redlines. SOC2 WORM Vaults all the way to Offline Field Apps and our Verified Enterprise Knowledge Wiki!

**Clara:** Bookmark our complete 16-Blueprint Study Library and drop-in AGENTS. md pack! Pick the blueprint closest to your next corporate build, swap in your team's nouns, and ship production software InfoSec celebrates!
