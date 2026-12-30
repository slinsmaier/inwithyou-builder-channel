# S07 Ep 05: Native Cross-Modal RAG & Knowledge Graph Provenance

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 1 · Routing, Grounding & Verification)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A Manufacturing QA team runs text-only OCR across 300 plant inspection PDFs and training videos; OCR scrambles every valve diagram and skips every video clip, missing a critical hazard during an audit.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run brittle text-only OCR over slide decks, architectural diagrams, and recorded calls, losing chart structure and visual cues, or build knowledge graphs that drop links back to the original proof paragraph.
- **Production Rule:** Use native cross-modal embeddings (such as Gemini Embedding 2) to embed PDF pages, images, audio, and 1fps video directly without OCR loss; render citations outside body prose for readability; and preserve exact passage provenance on every Knowledge Graph entity edge.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our multimodal search and multi-hop Q&A pipeline: embed PDF pages, images, audio, and 1fps video frames directly with native cross-modal embeddings (zero OCR text flattening), separate citation badges from readable prose, and store source passage provenance on any extracted Knowledge Graph relation.
```

### Architecture / InfoSec Review Question

> If a critical safety limit only appears inside an engineering diagram or a training video frame, can your RAG pipeline retrieve and cite that exact page or timestamp without OCR mangling it?

### Drop-In `AGENTS.md` Rule

- **S07-05:** Use native cross-modal embeddings for visual PDFs, charts, audio, and video instead of lossy text-only OCR, render citations outside main prose flow, and attach exact source passage provenance to every Knowledge Graph relationship.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [multimodal_agentic_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/multimodal_agentic_rag) — Native cross-modal retrieval over PDFs, images, audio, and video using Gemini Embedding 2
- [multimodal_video_moment_finder](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_llm_apps/multimodal_video_moment_finder) — Direct 1fps video frame and audio indexing for exact moment retrieval
- [knowledge_graph_rag_citations](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/knowledge_graph_rag_citations) — Multi-hop entity-relation extraction preserving exact passage provenance

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Text-Only OCR Goes Blind On Charts, Slides & Video

**Sam:** Most real corporate knowledge does NOT live in clean text files! It lives in slide decks, valve diagrams, scanned invoices, and recorded Zoom trainings. Last quarter a Manufacturing QA team ran classic text-only OCR on three hundred inspection PDFs. OCR scrambled every flowchart and ignored every video clip, missing a valve diagram during an audit!

**Clara:** That is why Stages Five and Six inside Shubham Saboo's Awesome LLM Apps repo matter so much! Look at his Multimodal Agentic RAG, Multimodal Video Moment Finder, and Knowledge Graph RAG with Citations. They solve the two hardest search problems text RAG cannot touch.

**Sam:** Wait, how can a search engine find a chart inside a PDF or a moment inside a training video without converting everything to broken text first?

### Act 2: Stage 6: Native Cross-Modal Embeddings (Zero OCR Loss)

**Clara:** With native cross-modal models like Gemini Embedding Two, PDF pages, photos, audio clips. One-frame-per-second video all land directly inside ONE shared mathematical search map! You skip OCR and transcription loss completely. When a technician types 'red pressure gauge behind turbine two,' the search engine jumps straight to the exact video second or slide image!

**Sam:** I also love one tiny UX detail from Shubham Saboo's Multimodal Agentic RAG! It renders citation chips in a dedicated evidence tray beside the answer instead of stuffing ugly bracketed chunk IDs mid-sentence. Humans read clean prose AND click the exact proof page in one tap!

**Clara:** Think beyond factory floors! Product teams record hundreds of customer interviews, and Support records screen shares of tricky software bugs. Direct one-frame-per-second video indexing jumps straight to the exact twelve seconds showing the checkout error without manual tagging!

### Act 3: Stage 5: Multi-Hop Knowledge Graphs With Passage Provenance

**Sam:** Now what about multi-hop questions across twenty different documents? Like 'Which European plants depend on a subcontractor owned by Acme Holdings? ' Plain vector search never connects all three hops!

**Clara:** That is Stage Five: Knowledge Graph RAG! You extract entities like Vendor, Component, and Plant, plus the links between them, so the engine walks multi-hop chains reliably. Here is the catch from Shubham Saboo's Knowledge Graph RAG Citations build: every single graph edge MUST carry passage provenance!

**Sam:** Without provenance, a graph whispers 'Plant B uses Supplier X' with zero proof! Storing the exact original paragraph ID on every edge means every multi-hop answer hands the auditor a verified receipt.

**Clara:** Store both the document version and paragraph ID on every Knowledge Graph edge! Whenever Procurement uploads a renewed supplier contract, deterministic code retires old edges from the superseded document automatically.

### Act 4: AI Default Trap vs. Native Multimodal & Provenance Graph

**Clara:** Remember our ladder rule: only build a Knowledge Graph if real users ask multi-hop relationship questions across docs. Only add 1fps video indexing if visual media actually holds business answers. Keep every extra index justified by real failures!

**Sam:** Having working code for both Multimodal Video Moment Finder. Knowledge Graph Citations inside Awesome LLM Apps lets any team test them on ten real corporate files in one afternoon.

**Sam:** Keep ingestion smart too: filter duplicate frames and skip blank title slides before embedding, so your multimodal index stays fast, cheap, and crisp!

### Act 5: Embed Rich Media Directly And Keep Every Proof Link

**Sam:** Embed visual PDFs, audio, and video natively with zero OCR loss, separate citations from prose, and bind every graph hop to source passage provenance.

**Clara:** Retrieval is locked down! Next in Episode Six, our analysts reach outside the vault with tools: MCP Bridges and Least-Privilege Intent Routers!
