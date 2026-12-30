# S07 Ep 04: Post-Generation Verification: Why Right Pages Give Wrong Math

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 1 · Routing, Grounding & Verification)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An FP&A analyst asks an AI tool for Q3 operating margin from a 10-Q PDF; RAG retrieves the exact right table on page 14, yet the model reads the Q2 column and misreports margin by 420 basis points.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders assume high retrieval recall guarantees accurate answers, shipping AI financial summaries with zero post-generation numeric verification and rendering empty or speculative dashboard panels on partial data.
- **Production Rule:** Add Stage 8 Post-Generation Deterministic Verification after the LLM drafts any numeric or tabular claim: recompute ratios in code, verify fiscal period column alignment, strip boilerplate, anchor insights to exact quotes and timestamps, and hide unresolved panels instead of fabricating filler.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Add a deterministic post-generation claim verifier after our LLM response step: extract every number, unit, fiscal period, and derived ratio from the draft, check each against parsed table cells in Python, flag or block mismatches, anchor insights to exact quotes, and hide unresolved UI panels cleanly.
```

### Architecture / InfoSec Review Question

> If RAG retrieves the exact right financial table, what deterministic post-check stops the LLM from citing last quarter's column or miscalculating a margin before an executive sees it?

### Drop-In `AGENTS.md` Rule

- **S07-04:** Verify post-generation, not just pre-retrieval: run deterministic code over every drafted number, fiscal column, and ratio before display, anchor media insights to verbatim quotes, and hide unresolved UI sections instead of showing empty or speculative chrome.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [financial_claim_verifier](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/financial_claim_verifier) — Post-generation deterministic verification catching wrong fiscal columns and miscomputed margins
- [earnings_call_analyst_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent) — Boilerplate filtering, quote-anchored timestamps, and hiding unresolved panels instead of empty UI chrome

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: 100% Retrieval Accuracy And Still A 420-Basis-Point Error

**Sam:** Our FP and A team built a clean RAG tool over quarterly filings and checked every retrieval score. On Tuesday, an analyst asked for Q3 operating margin. RAG retrieved the exact right income statement on page fourteen! Yet the LLM pulled the Q2 column, divided the wrong line, and put a four-hundred-twenty-basis-point error into a board memo!

**Clara:** That is Universal Invariant Three from Shubham Saboo's Awesome LLM Apps repo, proven cleanly inside his Financial Claim Verifier project! Retrieval accuracy is NOT answer accuracy. Even when RAG hands the model the exact right table, LLMs routinely grab the adjacent fiscal column, drop a million-dollar unit, or fumble margin math.

**Sam:** If improving vector search cannot fix a wrong-column read, what happens AFTER the model generates its draft?

### Act 2: Stage 8: Deterministic Post-Generation Claim Auditing

**Clara:** Treat the LLM's financial summary as an unverified junior draft! Before showing that draft to an executive, a deterministic Python verifier parses every numeric claim, checks its unit and fiscal period label against the structured table cells. Recomputes every percentage or margin with real arithmetic.

**Sam:** And when the verifier catches a mismatch between the LLM's draft and the actual Q3 column, what should happen next?

**Clara:** You either trigger ONE structured self-correction pass feeding back the exact column mismatch, or surface an explicit verification warning alongside the exact raw table cell. Never let an unchecked number wear a green verified badge!

**Sam:** Think how often finance tables flip units between thousands and millions across pages! An LLM happily averages a number in thousands with a number in millions. Deterministic Python parses the exact table header unit first and blocks mixed-unit math cold.

### Act 3: Quote-Anchored Media Workspaces & Hiding Empty Chrome

**Sam:** What about unstructured audio and transcripts like investor earnings calls? Shubham Saboo's Earnings Call Analyst Agent adds three brilliant UI and grounding rules there too!

**Clara:** First, filter out boilerplate like operator greetings and legal safe-harbor speeches BEFORE analysis so tokens stay focused on real guidance. Second, anchor every insight card to a verbatim quote plus exact playback timestamp so an executive verifies the tone in one click!

**Clara:** Third, HIDE unresolved panels instead of rendering empty cards or speculative filler! If a CEO never discussed capital expenditures on the call, do not draw an empty CapEx box that tempts the LLM to invent commentary.

**Sam:** When an analyst clicks a revenue-guidance card. Jumps straight to minute thirty-four of the earnings call audio, they verify management's exact hesitation in five seconds instead of re-listening to an entire hour!

### Act 4: AI Default Trap vs. Post-Verified Executive Output

**Sam:** Picture walking into a CFO review and saying. 'Our AI extracts draft takeaways, deterministic Python audits every dollar and percentage against the source cells, and every quote jumps straight to the exact timestamp! ' That ends skepticism immediately.

**Clara:** Let the LLM read messy prose; let a real calculator sign off on every number before it leaves the floor!

**Clara:** Never display empty N-A boxes or speculative filler when a source document stays silent. Cleanly hide unresolved panels so executives see only verified evidence. Add unit tests covering mismatched units, swapped fiscal quarters, and missing totals so your post-verifier catches every classic board-deck error automatically.

### Act 5: Check The Numbers After The Model Finishes Talking

**Sam:** Never stop at retrieval checks! Verify numbers after generation in code, anchor insights to exact quotes, and hide unresolved panels.

**Clara:** Next in Episode Five: how native cross-modal embeddings search PDF charts, audio, and video with zero OCR loss, plus multi-hop knowledge graph citations!
