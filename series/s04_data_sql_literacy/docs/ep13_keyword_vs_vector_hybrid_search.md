# S04 Ep 13: Keyword Search vs. Vector Embeddings vs. Hybrid Search

> **Series:** Data Modeling, SQL & Analytics Literacy for Builders (Phase 3 · Pipelines, Search & Modern AI Data)  
> **Mental Model:** Exact Part-Number Index vs. Librarian Who Understands Meaning  
> **Target Runtime:** ~6.0 min

---

## 1. The Workplace Incident

A field technician types exact part code 'VALVE-409B' into an AI-built vector-only knowledge base, and the bot ignores the exact manual page while returning five generic valve safety essays instead.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders replace keyword search completely with pure vector embeddings, breaking lookups for exact invoice numbers, SKU codes, policy IDs, and employee names.
- **Production Rule:** Use Hybrid Search inside single Postgres (`tsvector` full-text keyword search + `pgvector` semantic embeddings merged with Reciprocal Rank Fusion), always filtered by tenant/user ACLs BEFORE ranking.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Implement Hybrid Search inside PostgreSQL combining full-text keyword matching (`tsvector` / BM25) with `pgvector` embeddings via Reciprocal Rank Fusion, enforcing user permission WHERE filters before scoring, and test both exact SKU codes and natural-language queries.
```

### Architecture / InfoSec Review Question

> Does your search architecture handle exact identifiers like SKU codes and contract IDs cleanly without requiring a separate third-party vector database?

### Drop-In `AGENTS.md` Rule

- **S04-13:** Default to PostgreSQL Hybrid Search (full-text keyword + pgvector semantic search merged via RRF) with pre-search ACL filters instead of pure vector search or unnecessary standalone vector databases.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Vector Search Bar That Could Not Find 'VALVE-409B'

**Sam:** An Operations lead upgraded her team's internal equipment wiki to shiny new AI vector search. Ten minutes after launch, a field technician typed exact part code VALVE-409B into the search bar.

**Sam:** Instead of pulling up the exact manual page titled VALVE-409B, the AI search returned five vague general essays about hydraulic safety! How can a smart AI model miss an exact part number staring it in the face?

**Clara:** Because pure vector search is like asking a thoughtful librarian who remembers broad themes instead of checking the exact printed index in the back of the book. Corporate apps need BOTH.

### Act 2: Keyword Search vs. Vector Embeddings in Plain English

**Clara:** Keyword search, like Postgres full-text search or BM25, matches exact letters and numbers at lightning speed. Type VALVE-409B, invoice 88421, or 'Section 4.2(b)', and keyword search nails page one every single time. Yet type 'broken pipe fix' when the manual says 'conduit repair', and pure keyword search finds zero hits.

**Sam:** Vector embeddings flip the superpower! An AI embedding model turns every paragraph into coordinates on a meaning map. 'Broken pipe fix' lands right beside 'conduit repair' even with zero shared words.

**Clara:** The catch? Random part codes like VALVE-409B and VALVE-409C carry zero everyday English meaning, so vector coordinates smear them together. Pure vector search regularly fails corporate IDs, error codes, legal clauses, and people's last names.

### Act 3: Hybrid Search: Merging Both Rankings With RRF

**Sam:** So how do real production search bars combine exact keyword precision with vector meaning without writing messy scoring weights?

**Clara:** Run Hybrid Search! Send the user's query to BOTH keyword search and vector search at the same time, grabbing the top twenty results from each. Then merge both lists using a dead-simple formula called Reciprocal Rank Fusion, or RRF. Any document ranking high on either list floats straight to the top.

**Sam:** So the technician typing VALVE-409B hits page one instantly, while the new hire typing 'broken pipe' finds 'conduit repair' on the exact same search bar! Everybody wins.

### Act 4: Do You Need a Separate Vector Database? Almost Never.

**Sam:** Wait: every AI tutorial tells me to spin up a brand-new standalone vector database alongside Postgres. Should corporate builders actually do that?

**Clara:** Up to millions of document chunks, keep everything inside ONE Postgres database using built-in tsvector for keyword search plus the pgvector extension for embeddings. Zero extra vendor contract, zero sync lag when a document gets deleted, and your Postgres Row-Level Security walls filter permissions BEFORE ranking automatically!

### Act 5: Always Test Your Search Bar With Two Golden Query Buckets

**Clara:** Before launching any internal search or RAG tool, build a twenty-query golden test list split down the middle. Ten exact-match queries like SKU codes, vendor names, and invoice numbers. Ten fuzzy conceptual questions like 'how do I expense a client dinner in Berlin?' Verify top-three hit rate across BOTH buckets.

**Sam:** Testing both buckets catches broken pure-vector search in five seconds before a single field technician complains, giving your team rock-solid search accuracy from launch day.

### Act 6: Your Postgres Hybrid Search Prompt

**Clara:** Use this prompt whenever adding search or RAG to a corporate app. Build Hybrid Search inside single Postgres combining tsvector full-text search and pgvector embeddings merged with Reciprocal Rank Fusion. Enforce tenant and role ACL filters BEFORE ranking, and verify both exact SKU codes and plain-English queries pass.

**Sam:** Exact part numbers plus human meaning in one clean Postgres vault. Next in Episode Fourteen, we show how to turn messy corporate PDFs, contracts, and emails into clean, structured SQL rows you can actually sum and query.
