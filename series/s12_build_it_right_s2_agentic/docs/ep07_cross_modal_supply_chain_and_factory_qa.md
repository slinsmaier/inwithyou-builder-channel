# S12 Ep 07: Blueprint 23: Cross-Modal Supply Chain, Shipping Docs & Video QA Assistant

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Native Multimodal & Knowledge-Graph RAG)  
> **Mental Model:** Customs Inspector Matching Bill of Lading, X-Ray Photo & Dock Camera Timestamp Together  
> **Target Runtime:** ~8.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Global logistics, manufacturing, and warehouse ops do not live inside clean text documents: truth is scattered across scanned Bills of Lading, pallet damage photos, forklift camera clips, and supplier shift-handoff voice memos. Traditional OCR pipelines strip diagrams, miss damaged seals, and lose multi-hop supplier links. Inspired by Shubham Saboo's awesome-llm-apps (`multimodal_agentic_rag`, `multimodal_video_moment_finder`, and `knowledge_graph_rag_citations`), Clara and Sam build a Cross-Modal Supply Chain QA Hub.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Running brittle OCR and speech-to-text transcripts over warehouse PDFs, damage photos, and dock camera videos (destroying visual layout, labels, and timestamps) and dumping unlinked chunks into one flat text index.
- **Production Rule:** Use Native Cross-Modal Embeddings (`gemini-embedding-2`) directly into Postgres `pgvector` across PDF page renders, photos, audio clips, and 1fps video frames; link `supplier -> batch -> shipment -> dock_event` via a lightweight Knowledge Graph table carrying strict passage provenance; and render clickable media citations + timestamps in a clean side drawer separate from narrative prose.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our Cross-Modal Supply Chain & Factory QA Assistant using `multimodal_agentic_rag`, `multimodal_video_moment_finder`, and `knowledge_graph_rag_citations` from Shubhamsaboo/awesome-llm-apps: (1) native `gemini-embedding-2` ingestion of PDF pages, damage photos, shift audio, and 1fps video frames into Postgres `pgvector` + encrypted S3 media keys, (2) SQL entity-relation graph storing exact `source_doc_id` and `timestamp_sec` provenance on every edge, (3) tenant/plant RLS isolation, and (4) clean separated citation cards with instant video jump-to-second playback.
```

### Architecture / InfoSec Review Question

> How do we search across factory video, inspection photos, and scanned customs PDFs without losing visual defects to broken OCR, and how do we prove exact source provenance across multi-hop supplier recalls?

### Drop-In `AGENTS.md` Rule

- **S12-07:** For physical operations spanning PDFs, images, audio, and video, embed modalities natively into one shared vector space instead of lossy OCR chains, pair with a provenance-linked entity graph for multi-hop recall queries, and render media citations separately from prose.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [multimodal_agentic_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/multimodal_agentic_rag) — Native cross-modal retrieval embedding PDF pages, images, audio, and video directly with Gemini Embedding 2 and clean separated citations
- [multimodal_video_moment_finder](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_llm_apps/multimodal_video_moment_finder) — 1fps video frame + audio embedding returning exact clickable playback timestamps for physical inspection incidents
- [knowledge_graph_rag_citations](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/knowledge_graph_rag_citations) — Multi-hop entity-relation graph with passage provenance so supplier-to-part-to-shipment chains still cite exact source documents

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Tracing One Defective Batch Across 4 Media Types

**Clara:** Welcome to Episode Seven of Build It Right Season Two! Today we build Blueprint Twenty-Three: a Cross-Modal Supply Chain, Shipping Docs, and Factory Video QA Assistant! This blueprint weaves together three remarkable builds from Shubham Saboo's open-source `awesome-llm-apps`: `multimodal_agentic_rag`, `multimodal_video_moment_finder`, and `knowledge_graph_rag_citations`.

**Sam:** Walk onto a real factory floor or distribution dock! A customer reports water damage on Battery Lot 409! The evidence lives across FOUR completely different formats: a stamped German Bill of Lading PDF. Three phone photos of crushed shrink-wrap, a ninety-second shift-lead voice note, and four hours of loading-dock camera video! Traditional text-only search finds almost NONE of it!

**Clara:** Picture our mental model: A Veteran Customs Inspector Matching the Paper Manifest, the X-Ray Photo, and the Dock Camera Timestamp Side by Side on One Desk! One single search question pulls the exact PDF page, the damaged pallet photo, AND jumps the dock video straight to minute forty-two, second fourteen!

### Act 2: Why OCR Chains Break on Real Physical Operations

**Clara:** Old AI tutorials try to convert everything into plain text first. Run OCR on scanned PDFs, run an image captioner on photos, run speech-to-text on voice notes! That brittle telephone game destroys visual truth! An image captioner writes 'cardboard box on wooden pallet' and completely misses the torn red tamper seal in the corner! Following `multimodal_agentic_rag` and `multimodal_video_moment_finder`, we embed PDF page images, inspection photos, audio clips. 1fps video frames DIRECTLY using `gemini-embedding-2` into ONE unified cross-modal vector space!

**Sam:** Now a QA engineer types ONE English query: 'show broken tamper seals or wet shrink-wrap on Dock Four shipments from Supplier K! ' Because text, PDFs, photos, and video frames live in the exact same vector space. Retrieval surfaces the exact photo AND the exact video second natively, zero lossy captions!

### Act 3: Video Ingestion Without Blowing Up Compute (1fps Keyframes + S3 Pointers)

**Sam:** Wait: factory dock videos are gigabytes! How do we ingest video without stuffing blobs into Postgres or crashing our app server?

**Clara:** Follow our durable vault pattern! Raw MP4s, photos, and PDFs upload straight to encrypted Object Storage via presigned URLs, NEVER touching our app server RAM or SQL blobs! An async background worker pulls the S3 key, extracts scene-changed 1fps frames plus short audio windows (using `multimodal_video_moment_finder`), embeds each clip natively. Stores ONLY the lightweight vector, `s3_key`, `plant_id`, and exact `start_sec` / `end_sec` inside Postgres `pgvector`!

### Act 4: Multi-Hop Recall Queries: Adding a Provenance Knowledge Graph

**Clara:** Vector similarity is awesome for finding one photo or video clip, yet fails cold on multi-hop recall questions like. 'Which final customer orders contain valves from Sub-Supplier K's humid April lot? ' No single PDF contains BOTH Sub-Supplier K AND the final customer's name! Borrowing `knowledge_graph_rag_citations`, we extract clean `(entity_a, relation. Entity_b)` edges directly into a Postgres `kg_edges` table where EVERY single edge stores exact `source_doc_id` and `excerpt` provenance!

**Sam:** Notice our simplicity win from Module Ten! We do NOT spin up three exotic databases on Day One! One single managed Postgres database runs structured ERP shipment tables, `pgvector` cross-modal embeddings. Our recursive SQL `kg_edges` graph under ONE unified transaction and `FORCE RLS` wall!

### Act 5: Clean Operator UX: Separate Citations From Prose & Jump-to-Timestamp

**Sam:** Look at a tiny UX detail from `multimodal_agentic_rag` that operators immediately love! Never pollute readable incident prose with ugly raw chunk IDs like `[chunk_8812_frame_491]`! Keep the answer clean and human-readable on the left. Render rich visual Evidence Cards on the right: clickable PDF page thumbnails, high-res damage photos, and a video player pre-cued right to `42:14`!

**Clara:** And respect EU works-council and worker-privacy rules! Run automated face and license-plate blurring inside the video ingestion worker BEFORE saving inspection clips. Lock every plant's media behind plant-scoped Okta RLS so Plant Munich never queries Plant Austin's camera feeds!

### Act 6: Deterministic Recall Verification & Retention Governance

**Clara:** When safety or FDA/ISO recalls trigger, NEVER let an LLM list affected serial numbers from memory! Deterministic SQL walks `kg_edges` to produce the exact exhaustive manifest of affected serials. While cross-modal retrieval attaches the exact visual evidence and dock video timestamps for investigators!

**Sam:** Test offline in CI with ten sample shipments (scanned PDFs, blurry vs. crisp damage photos, 60-second test clips) asserting exact timestamp accuracy within two seconds and 100 percent multi-hop recall precision!

### Act 7: Lossy OCR Chains vs. Unified Cross-Modal Graph Hub

**Sam:** QA teams cut root-cause claim and recall investigations from three days of digging through shared drives and raw CCTV footage down to two minutes with indisputable visual proof!

**Clara:** When truth lives in pixels, audio, and timestamps, embed those modalities natively and anchor every multi-hop link to exact source provenance.

### Act 8: Blueprint 23 Approved: Native Cross-Modal Embeds + Provenance Graph

**Sam:** Embed PDFs, photos, audio, and 1fps video natively into Postgres `pgvector`. Pair with a provenance-linked Knowledge Graph inspired by Shubham Saboo's `awesome-llm-apps`, scrub worker faces, and render clean jump-to-second evidence drawers!

**Clara:** Grab our Blueprint Twenty-Three Cross-Modal Schema and `awesome-llm-apps` credit links in the guide! Next in Episode Eight, we build a Corporate Agent Skill Factory, Cross-IDE Plugin Hub, and 5-Tier Eval CI Pipeline!
