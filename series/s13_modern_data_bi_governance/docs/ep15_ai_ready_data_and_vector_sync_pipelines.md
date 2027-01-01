# S13 Ep 15: AI-Ready Data Platforms: Syncing Vector Indexes, Chunks & ACLs

> **Series:** Modern Data Platforms, dbt, Warehouses & BI Governance (Phase 5 · Streaming, Experiments, AI Data & FinOps)  
> **Mental Model:** Library Card Catalog Automatically Pulling Every Index Card The Second A Book Is Retired  
> **Target Runtime:** ~6.6 min

---

## 1. The Workplace Incident

A team embeds 10,000 SharePoint PDFs once during a pilot, then forgets to sync updates. six months later the AI assistant confidently quotes expired pricing and leaks revoked docs. Clara and Sam build incremental AI ingestion pipelines with content hashing, hard delete propagation, and live ACL sync.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Running a one-off Python script to chunk and embed corporate documents for launch day, with zero incremental refresh, zero delete propagation, and stale static permissions frozen from launch week.
- **Production Rule:** Treat unstructured AI indexing like a real ELT pipeline: track `doc_id`, `content_sha256`, `updated_at`, and `acl_group_ids` in a manifest table; re-embed ONLY changed files via content hashing; propagate source deletions atomically to vector chunks; and sync document ACL changes on a fast cadence.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our production RAG document ingestion pipeline: (1) maintain a Postgres `doc_manifest` table tracking `doc_id`, `content_sha256`, `source_updated_at`, and `acl_groups`, (2) embed ONLY new or hash-changed documents incrementally, (3) delete orphaned vector chunks atomically when a source file is removed or archived, and (4) alert on sync lag over 60 minutes.
```

### Architecture / InfoSec Review Question

> When HR deletes a confidential memo or restricts a SharePoint folder to executives only, how many minutes until our AI vector index removes those chunks and blocks unauthorized searchers?

### Drop-In `AGENTS.md` Rule

- **S13-15:** Never run one-off embedding scripts for production RAG; maintain a manifest-driven incremental sync pipeline propagating content updates, deletions, and ACL revocations on an enforced SLA.

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The One-Off Pilot Script That Turned Into A Stale Zombie RAG Index

**Clara:** Welcome to Episode Fifteen! Look at the quietest reason enterprise RAG bots lose trust after month three. During the pilot, a builder runs a quick script that chunks and embeds five thousand SharePoint and Notion docs. Launch day looks awesome! Six months later, pricing changed twice, HR deleted an old severance draft, and nobody re-ran the script. so the AI confidently quotes deleted 2025 policies!

**Sam:** Hold this mental model: A Smart Library Card Catalog That Automatically Pulls Every Index Card The Second A Book Gets Revised Or Pulled From The Shelf! Unstructured AI data needs the EXACT same disciplined incremental ELT lifecycle as your financial warehouse!

### Act 2: The Document Manifest Table: Content Hashing Beats Blind Re-Embedding

**Clara:** Put one clean Postgres `doc_manifest` table in front of your vector index! For every file in Drive, SharePoint, or Confluence, store its `doc_id`, `content_sha256` hash, `acl_group_ids`, and `last_synced_at`! On every hourly run, skip ninety-eight percent of unchanged files for zero cents! Re-chunk and re-embed ONLY files whose SHA-256 content hash actually changed!

**Sam:** Instead of burning five hundred dollars re-embedding fifty thousand PDFs every night, incremental content-hash syncing updates the thirty files edited today in forty seconds for pennies!

### Act 3: Atomic Delete Propagation & Zero-Orphan Chunk Replacement

**Sam:** Watch out for the orphan-chunk bug! If your sync job appends newly updated chunks of `Pricing_2027. pdf` without deleting the old `2026` chunks first, your RAG search retrieves BOTH versions at once and hallucinates a blended price! Always wrap `DELETE WHERE doc_id = $1` plus inserting fresh chunks inside one atomic Postgres transaction!

**Clara:** And reconcile deleted source IDs on every sync sweep! The moment HR deletes a confidential memo from SharePoint, its chunks must vanish from your vector table on the very next cycle. zero zombie citations left behind!

### Act 4: Fast-Lane Permission (ACL) Sync Separate From Heavy Re-Embedding

**Clara:** Here is an awesome speed optimization! Suppose Finance locks a folder down from `all_staff` to `exec_only` without editing a single word inside the PDFs! Never re-embed those documents just to update access! Run a fast five-minute ACL metadata sync that updates `acl_group_ids` straight in Postgres in milliseconds!

**Sam:** Notice why `pgvector` right alongside `doc_manifest` and RLS tables shines here! Content, embeddings, deletes, and permissions update atomically in ONE database with zero sync lag! Keep a lightweight canary document updated every morning so an automated health test proves fresh text reaches your vector search within sixty minutes!

### Act 5: Monitoring AI Data Freshness Like A Tier-1 Financial Table

**Sam:** Log every broken password-protected PDF or corrupted scan into a dead-letter review queue instead of silently skipping it! And display each cited document's `source_updated_at` date right on the AI answer chip so employees spot stale policies immediately!

**Clara:** Structured warehouse marts and unstructured RAG corpora are two pipes leaving the EXACT same governed corporate data reservoir! Treat both with the same rigor! Run a weekly automated drift test comparing total active SharePoint documents against indexed manifest rows! Catching a silent OAuth connector expiry early keeps your AI assistant sharp and accurate!

### Act 6: Takeaway: Manifest + Hash Diff + Atomic Deletes + Fast ACLs

**Clara:** Lock in Episode Fifteen! Drive every RAG index from a manifest table using SHA-256 hash diffs, atomic delete-and-replace transactions, and fast-lane ACL syncing so zombie docs never haunt your AI! Next up in Episode Sixteen: Picking BI Tools and Embedded Analytics without getting trapped in vendor lock-in!

**Sam:** Grab our `doc_manifest` SQL schema and incremental RAG sync checklist inside the Episode Fifteen study guide!
