# S11 Ep 14: The Company Wiki AI Bot That Summarized Confidential Layoff & Executive Pay Docs

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Permission-Aware RAG & ACL Leaks)  
> **Mental Model:** NTSB Black-Box Investigation of Giving the Lobby Info Kiosk a Master Key to the CEO's Safe  
> **Target Runtime:** ~5.1 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An internal Ops team builds a helpful Company Wiki AI Bot by connecting a single Google Drive / SharePoint Admin Service Account to a vector database. Within 48 hours of launch, a curious employee asks 'what are our Q3 headcount restructuring plans and VP salary bands?' Because the crawler stripped folder permissions during embedding, the RAG bot summarizes two restricted Board and HR docs verbatim! Crediting Shubham Saboo's awesome-llm-apps (`rag_database_routing` & `agentic_typed_rag_pydanticai`), Clara and Sam lock down permission-aware RAG.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Ingesting Google Drive, Confluence, or SharePoint folders using one overprivileged Admin Service Account and storing document chunks in a shared vector index with zero per-user Access Control List (ACL) metadata filtering.
- **Production Rule:** Use strict allowlist-only folder ingestion (explicitly excluding HR/Legal/Board/M&A drives), isolate sensitive domains into separate collections/tables with Postgres `FORCE RLS`, mirror source ACL group IDs onto every vector chunk, filter `allowed_groups && user_okta_groups` BEFORE retrieval passes chunks to the LLM, and run automated cross-role leakage tests.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our internal RAG pipeline for authorization bypasses. Replace blanket admin-crawler indexing with allowlisted spaces, store Okta/Drive ACL group IDs on every `doc_chunks` row enforced via Postgres RLS before similarity ranking, and add a CI test confirming a standard employee receives zero chunks from HR/Board docs.
```

### Architecture / InfoSec Review Question

> If an intern asks our internal AI assistant about a restricted HR or M&A document stored in Drive or SharePoint, does our retrieval layer filter out unauthorized chunks BEFORE the prompt is ever assembled?

### Drop-In `AGENTS.md` Rule

- **S11-14:** Never index corporate knowledge bases with a god-mode service account into a flat shared vector store. Use allowlisted collections, enforce real-time user ACL filtering (or Postgres RLS) BEFORE sending chunks to the LLM, and fail closed with zero unauthorized citations.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [rag_database_routing](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/rag_database_routing) — Domain-isolated RAG collections with strict session scoping so restricted knowledge bases never bleed across roles
- [agentic_typed_rag_pydanticai](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/agentic_typed_rag_pydanticai) — Typed citation provenance and deterministic fail-closed refusals when zero authorized chunks match the caller

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box Hour 36: A Normal Question Pulls a Confidential Board Memo

**Clara:** Welcome to Autopsy Fourteen! Today we open the black box on the number-one reason CISOs shut down internal AI Wiki Copilots within forty-eight hours of launch: Permission-Blind RAG!

**Sam:** Black-box timeline: IT builds an awesome 'Ask Company Wiki' AI assistant! To index all corporate docs fast, the ingestion script authenticates using one God-Mode Admin Service Account that can read EVERY folder in Google Drive and SharePoint! Thirty-six hours later, a curious employee asks about Q3 reorganizations and VP salary bands. The bot cheerfully summarizes two locked HR and Board files verbatim!

**Clara:** Within twenty minutes the CISO pulls the plug, Legal opens an internal incident investigation, and every employee's trust in internal AI initiatives freezes for a year!

### Act 2: The Mental Model: Giving the Lobby Kiosk the Master Safe Key

**Clara:** Picture our mental model: Handing the Public Lobby Information Kiosk a Master Key to the CEO's Private Safe! Inside Google Drive or SharePoint, HR spent years carefully locking sensitive folders to `hr-execs` only! Then an admin crawler copies those files into a flat vector database WITHOUT enforcing folder permissions! You have effectively photocopied the CEO's safe straight onto the lobby bulletin board.

**Sam:** Watch out for the broken quick-patch! Teams retrieve the HR chunks anyway, stuff them into the LLM prompt, and write 'do not share confidential info with non-managers.' Once unauthorized text enters the LLM prompt, clever phrasing leaks it EVERY time!

### Act 3: Forensic Evidence: Blanket Ingestion + Unfiltered Vector Search

**Sam:** Opening the SQL vector query revealed zero `allowed_groups` check! Every employee searched the EXACT same global soup of chunks! Huge credit to Shubham Saboo and `awesome-llm-apps`! Look at `rag_database_routing` for domain-isolated collections, plus `agentic_typed_rag_pydanticai` for fail-closed refusals when zero authorized chunks match.

**Clara:** Remember stale permissions too! If a manager leaves the HR group on Tuesday, an old static snapshot from last month must NEVER keep showing them restricted HR docs on Wednesday!

### Act 4: The 4-Wall Permission-Aware RAG Architecture

**Clara:** Build enterprise wiki RAG safely using four hard walls! Wall One is Explicit Allowlist Ingestion: NEVER crawl all of Drive or SharePoint! Explicitly opt-in ONLY vetted spaces like Public Handbook and Product Docs, leaving HR, Legal, M&A, and Board drives completely outside the crawler!

**Sam:** Wall Two: sync each document's exact `allowed_okta_groups` array continuously via webhooks onto every Postgres `pgvector` chunk row! Wall Three: enforce `allowed_groups && session.okta_groups` inside Postgres `FORCE RLS` BEFORE vector similarity returns a single row to the LLM! Wall Four: when zero authorized chunks match, emit a clean deterministic refusal saying 'no accessible documentation found' instead of letting the model guess!

### Act 5: The Cross-Role Canary Test That Proves Zero Leakage

**Sam:** Add one brilliant automated Canary Test in CI! Plant a fake restricted document tagged `hr-execs-only` containing a unique secret phrase like `PROJECT_FALCON_COMP`. Log in as a normal `employee` test account, ask the bot directly about `PROJECT_FALCON_COMP`, and assert BOTH zero database chunks returned AND a clean deterministic refusal!

**Clara:** For ultra-sensitive folders, perform a fast live permission check against Google Drive or SharePoint right before rendering citations so a revoked folder permission takes effect in seconds, not hours.

### Act 6: God-Mode Flat Crawler vs. Pre-LLM ACL-Filtered RAG

**Sam:** Every corporate CISO asks ONE first question about internal RAG bots: does a user's retrieval boundary strictly match their existing Okta and SharePoint permissions? With pre-LLM RLS filtering and allowlisted spaces, the answer is an instant, verified YES!

**Clara:** Unauthorized text must NEVER enter the LLM prompt in the first place. Filter permissions in the database first, retrieve second.

### Act 7: Autopsy Closed: Allowlist Sources, Enforce Pre-LLM ACLs, Run Canaries

**Sam:** Allowlist safe document spaces, and isolate sensitive domains with fail-closed refusals inspired by Shubham Saboo's `awesome-llm-apps`! Enforce Okta group ACLs inside Postgres BEFORE calling the LLM, and run nightly Canary tests.

**Clara:** Grab our Case 14 Permission-Aware RAG Checklist in the guide. Next in Autopsy Fifteen, we open the black box on a nightly database backup job that silently wrote empty zero-byte files for nine months until ransomware hit!
