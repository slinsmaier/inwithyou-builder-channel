# S12 Ep 15: Blueprint 31: Multi-Hop Knowledge Graph Enterprise Search & Explorer

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Multi-Hop Knowledge Graphs & Corrective RAG)  
> **Mental Model:** Museum Investigation Wall Connecting Red Strings Strictly Through Numbered Evidence Folders  
> **Target Runtime:** ~7.5 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Plain vector search nails single-document questions, yet collapses completely on multi-hop executive questions like 'Which EMEA customers buy a product that depends on Supplier X whose contract expires before Q3?' Inspired by Shubham Saboo's awesome-llm-apps (`knowledge_graph_rag_citations`, `ai-knowledge-explorer`, and `corrective_rag`), Clara and Sam build a permission-filtered Knowledge Graph Explorer with passage provenance on every hop.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Building a flashy global entity graph with zero ACL tags on edges (allowing unauthorized users to infer confidential M&A deals through 2-hop neighbors) and zero source passage links on graph relationships.
- **Production Rule:** Store every extracted entity edge with mandatory `source_doc_id`, verbatim `passage_excerpt`, and `acl_group_ids` (`knowledge_graph_rag_citations`), filter EVERY hop by the caller's SSO groups BEFORE graph expansion, pair with Corrective RAG grading/rewrite (`corrective_rag`), and surface clickable provenance cards inside an interactive shared-state graph canvas (`ai-knowledge-explorer`).

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our Enterprise Knowledge Graph Explorer combining `knowledge_graph_rag_citations`, `ai-knowledge-explorer`, and `corrective_rag` from Shubhamsaboo/awesome-llm-apps: (1) Postgres/graph edge schema requiring `source_doc_id`, `passage_excerpt`, and `acl_group_ids` on every relation, (2) pre-traversal SSO ACL filtering at EVERY hop so restricted nodes never leak indirectly, (3) CRAG relevance grader with single-step query rewrite and strict refusal when low-score, and (4) interactive shared-state node explorer displaying exact passage citations on click.
```

### Architecture / InfoSec Review Question

> If an intern lacks permission to view a secret acquisition memo, could a 2-hop graph query reveal that hidden link indirectly via shared executive names or summary counts?

### Drop-In `AGENTS.md` Rule

- **S12-15:** In Knowledge Graph RAG, bind document ACLs and verbatim passage provenance to every edge, filter graph hops by the caller's SSO permissions BEFORE traversal, grade retrieved subgraphs with Corrective RAG, and fail closed when evidence is weak.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [knowledge_graph_rag_citations](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/knowledge_graph_rag_citations) — Entity and relation extraction carrying mandatory passage provenance so multi-hop graph answers cite the exact source excerpt behind every edge
- [ai-knowledge-explorer](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-knowledge-explorer) — Interactive shared-state knowledge graph UI where users inspect, prune, and click nodes alongside streaming agent synthesis
- [corrective_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/corrective_rag) — Corrective RAG (CRAG) relevance grading, automatic query rewrite on weak retrieval, and explicit fallback when evidence stays thin

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Answering 3-Hop Executive Questions Vector Search Fails

**Clara:** Welcome to Episode Fifteen of Build It Right Season Two! Today we build Blueprint Thirty-One: a Multi-Hop Knowledge Graph Enterprise Search Explorer! This architecture blends `knowledge_graph_rag_citations`, `ai-knowledge-explorer`, and `corrective_rag` from Shubham Saboo's `awesome-llm-apps` repository.

**Sam:** Standard vector search crushes simple single-doc lookups like 'What is our parental leave policy?' Now ask a real multi-hop executive question! 'Which European enterprise customers run a product module depending on Supplier Vega whose MSA expires before July?' No single document holds all three links. that answer spans Salesforce, Jira, and Legal contracts!

**Clara:** Picture our mental model: A Museum Investigation Wall Connecting Red Strings Strictly Through Numbered Evidence Folders! Every single red string on that board has a verified document ID and verbatim quote stapled directly to the pin!

### Act 2: Climb The RAG Ladder Only When Multi-Hop Truly Demands Graphs

**Sam:** First, respect the RAG Ladder from `awesome-llm-apps`! Never spin up a knowledge graph on day one just for an HR FAQ bot! Climb only as high as accuracy demands: hybrid search first, domain routing second, Corrective RAG third. Reach for Knowledge Graph RAG ONLY when multi-hop joins drive real value!

**Clara:** Here is a huge cost saver too! For millions of corporate edges, indexed Postgres `entities` and `edges` tables using recursive SQL queries beat paying for a standalone graph cluster!

### Act 3: Mandatory Passage Provenance On Every Single Graph Edge

**Clara:** Look at why naive knowledge graphs fail corporate trust audits: they store bare triples like `Product A -> uses -> Vendor B` with zero memory of WHERE that claim came from! Following `knowledge_graph_rag_citations`, every extracted edge MUST carry its `source_doc_id`, `chunk_id`, exact verbatim `passage_excerpt`, and ingestion timestamp! When a contract gets amended next month, we cleanly retire stale edges from the superseded PDF!

**Sam:** Keep executive prose clean on screen and render clickable source chips right underneath each hop. One click on 'Hop 2: MSA Clause 14' opens the exact highlighted sentence!

### Act 4: The Hidden Graph Security Trap: 2-Hop Permission Leakage

**Sam:** Now watch the nastiest InfoSec bug in graph search: two-hop permission leakage! Suppose an intern cannot open a confidential M&A deck, yet the ingestion job extracted an edge `CEO -> acquiring -> TargetCorp` into the global graph! If your traversal only checks permissions on the final summary document, the graph path still leaks the secret acquisition!

**Clara:** Prevent that completely by tagging EVERY edge with its source document's `acl_group_ids` and enforcing Postgres Row-Level Security at EVERY hop of traversal! If a user lacks access to an edge's source doc, that edge simply does not exist in their query universe. zero leakage, zero indirect counts!

### Act 5: Corrective RAG Grading + Interactive Knowledge Explorer Canvas

**Clara:** Layer `corrective_rag` right on top of subgraph retrieval! A fast Grader scores whether the retrieved hops actually answer the executive's question! If scores are weak because the user used an internal nickname like 'Project Helios,' CRAG rewrites the query once using canonical aliases! If evidence stays thin, it fails closed instead of guessing!

**Sam:** And borrow `ai-knowledge-explorer` for the frontend! Executives see the live clickable relationship map beside the written answer, prune out an outdated subsidiary node with one click, and re-run synthesis in three seconds!

### Act 6: Offline Graph Tests: ACL Zero-Leak & Stale-Edge Retirement

**Sam:** Ship two mandatory offline CI tests! Test One seeds a secret M&A edge restricted to `[exec_board]` and runs a three-hop search as `[intern_sales]`. The test asserts zero nodes, edges, or counts expose that deal! Test Two deletes a superseded contract and asserts every derived graph edge disappears atomically inside the same Postgres transaction!

**Clara:** Keeping `source_doc_id` foreign-keyed directly to your document catalog guarantees expired contracts never linger as zombie facts inside your company graph!

### Act 7: Takeaway: Provenance + Per-Hop ACLs + Corrective Grading

**Clara:** Lock in Blueprint Thirty-One! Use Knowledge Graphs only when multi-hop questions demand them, and staple verbatim provenance plus SSO ACLs to EVERY edge. Grade subgraphs with CRAG so executives inspect every link live! Next up: our Season-Two Blueprint Finale. locking all Twelve Universal Production Agent Invariants into one 15-minute audit checklist!

**Sam:** Grab the `knowledge_graph_rag_citations`, `ai-knowledge-explorer`, and `corrective_rag` links plus our Postgres edge schema inside the Episode Fifteen study guide!
