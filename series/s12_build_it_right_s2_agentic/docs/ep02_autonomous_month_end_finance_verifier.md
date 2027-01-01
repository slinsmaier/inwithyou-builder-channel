# S12 Ep 02: Blueprint 18: Month-End Finance Close & Earnings Claim Verifier

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Finance Close & Deterministic Verification)  
> **Mental Model:** Forensic CPA Red-Penciling Every Draft Footnote Against the Signed General Ledger  
> **Target Runtime:** ~8.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Every month-end close, FP&A teams spend four stressful nights explaining budget variances across 25 business units. When a team asks an LLM to draft the CFO board memo, the model pulls the right spreadsheet tab yet picks Q2 instead of Q3 and miscomputes YoY margin by 140 basis points. Inspired by Shubham Saboo's awesome-llm-apps (`financial_claim_verifier` & `earnings_call_analyst_agent`), Clara and Sam build a bullet-proof Finance Close Verifier.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Feeding raw ERP CSV exports or earnings transcripts into an LLM and pasting its fluent financial commentary straight into an executive board deck without deterministic arithmetic or fiscal-column verification.
- **Production Rule:** Separate math from prose completely: (1) compute every variance, YoY delta, and gross margin in deterministic SQL/Python over integer-cent ERP tables, (2) let the LLM draft narrative referencing explicit typed `metric_id` tokens only, (3) run a post-generation deterministic Financial Claim Verifier over every extracted number, percentage, and period before rendering, and (4) hide unresolved variance panels cleanly for human FP&A comment instead of letting the LLM speculate.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our Month-End Finance Close & Narrative Verifier using `financial_claim_verifier` and `earnings_call_analyst_agent` patterns from Shubhamsaboo/awesome-llm-apps: (1) deterministic SQL/Python engine computing all `BIGINT` cent totals and bps margins, (2) LLM narrative generator anchored strictly to verified `metric_id` citations and exact quote spans, (3) post-generation Python numeric/column verifier failing closed on any mismatch > 0.01%, and (4) UI hiding unresolved variance explanations rather than rendering speculative filler.
```

### Architecture / InfoSec Review Question

> Can a single misread fiscal column or hallucinated margin percentage ever reach a CFO board memo without deterministic Python code flagging and blocking that sentence first?

### Drop-In `AGENTS.md` Rule

- **S12-02:** Never trust LLM arithmetic or table column reads in financial reporting. Compute every KPI deterministically in SQL/Python, run a post-generation Financial Claim Verifier over every draft number and period, and hide unresolved explanations for human input.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [financial_claim_verifier](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/financial_claim_verifier) — Post-generation deterministic verification catching wrong fiscal column picks, unit errors, and miscomputed margins
- [earnings_call_analyst_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/earnings_call_analyst_agent) — Boilerplate filtering, quote-anchored insight cards with exact source timestamps, and hiding unresolved panels instead of fabricating chrome

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Turning 4 Nights of Variance Memos Into 40 Minutes

**Clara:** Welcome to Episode Two of Build It Right Season Two! Today we architect Blueprint Eighteen: a Month-End Finance Close and Earnings Claim Verifier! This build draws directly from two brilliant open-source implementations by Shubham Saboo in `awesome-llm-apps`: `financial_claim_verifier` and `earnings_call_analyst_agent`.

**Sam:** Every FP&A Director wants AI to speed up month-end variance memos across twenty-five cost centers! So a builder feeds the NetSuite trial balance and Slack department updates into an LLM! The draft reads like Goldman Sachs prose. Then the CFO spots it five minutes before the Board meeting: the model retrieved the EXACT right page. Yet read Q2 instead of Q3 and overstated gross margin by one hundred forty basis points!

**Clara:** Picture our mental model: A Forensic CPA Red-Penciling Every Draft Footnote Against the Signed General Ledger! The junior writer drafts crisp executive prose, while deterministic Python acts as the merciless CPA ticking and tying every single dollar sign, basis point. Fiscal quarter BEFORE the page leaves the printer!

### Act 2: The Core Discovery: Perfect Retrieval Still Fails Without Post-Verification

**Clara:** Here is the crucial insight highlighted in `financial_claim_verifier`! Most teams think hallucinations happen because RAG retrieved the wrong document. In finance, EVEN WHEN retrieval finds the 100 percent exact right 10-Q table or trial balance. LLMs routinely pick the adjacent fiscal column, confuse millions with thousands, or miss a minus sign on negative margin deltas! Pre-retrieval RAG alone NEVER solves financial accuracy!

**Sam:** So our Rule One in Blueprint Eighteen is ruthless: the LLM computes ZERO math! Deterministic SQL and Python compute every actual, budget, dollar variance, percentage delta. Gross margin in `BIGINT` cents FIRST, stamping each verified number with a unique `metric_id` like `M_EMEA_GM_Q3`!

### Act 3: Layer 1 & 2: Certified Ledger Snapshot + Quote-Anchored Context

**Sam:** Step One freezes an immutable Postgres close snapshot tagged `close_period = '2026-Q4'` and `snapshot_hash`, so numbers never shift mid-review while accountants post late accruals! Step Two ingests department heads' Slack updates or earnings-call transcripts using the exact pattern from `earnings_call_analyst_agent`. Filter out safe-harbor boilerplate and greetings first, then anchor every qualitative driver card to an exact verbatim quote plus source message link or playback timestamp!

**Clara:** Stripping legal safe-harbor boilerplate and feeding pre-computed metric JSON cuts token noise by sixty percent! It also removes the messy multi-column ASCII tables that trip up language models.

### Act 4: Layer 3: The Post-Generation Deterministic Financial Claim Verifier

**Clara:** Now watch the magic of Layer Three: the Deterministic Post-Generation Verifier! The LLM drafts a clean executive paragraph embedding explicit tags like `[M_EMEA_REV_Q4]` alongside every figure. Before any human sees that draft, pure Python scans the text for EVERY dollar figure, percentage, basis-point shift, and quarter name! It matches each one against the certified Postgres ledger! If the prose wrote `14. 2%` when `M_EMEA_GM_Q4` is `12. 8%`, or wrote `Q2` instead of `Q4`, Python rejects that claim with a red `NUMERIC_MISMATCH` flag and triggers one bounded repair pass!

**Sam:** If the second repair pass still fails verification, the sentence is quarantined with a loud yellow human-edit banner and NEVER ships into the board PDF export! Zero silent drift, zero embarrassing boardroom corrections!

### Act 5: Invariant 12 in Action: Hide Unresolved Chrome Instead of Fabricating

**Sam:** What if EMEA travel spend spiked four hundred twenty thousand dollars this quarter, yet zero Slack messages or transcripts explain WHY? A standard chatbot panics and invents plausible-sounding fluff like 'seasonal conference activity! '.

**Clara:** Follow Invariant Twelve from `earnings_call_analyst_agent`: hide unresolved narrative panels completely instead of fabricating filler! Render ONLY the verified numeric variance (`+$420,000`) plus one crisp button: `Request Explanation From EMEA VP`! Finance leaders trust software that admits cleanly what it does not know!

### Act 6: Vault Schema, SOX Audit Trail & Zero-Data-Retention Security

**Clara:** Pre-release quarterly financials are Material Non-Public Information under SEC insider-trading rules! So four security locks are mandatory: Okta SSO restricted strictly to the `fpa-close-insider` group, Postgres `FORCE RLS` separating divisional views. An enterprise Zero-Data-Retention LLM endpoint so zero earnings figures ever touch provider logs or training sets. An append-only `narrative_claims` audit table recording every verified calculation and human CFO sign-off!

**Sam:** Build an offline Golden Eval set from four prior closed quarters with deliberate traps: negative margin swings, currency conversions from EUR to USD, and swapped Q2/Q3 columns! Assert 100 percent verifier catch rate in CI before any prompt update ships!

### Act 7: Raw Spreadsheet Chat vs. Verified CPA Close Workbench

**Sam:** FP&A cuts variance commentary prep from four late nights down to forty calm minutes. Every single digit inside the board deck carries clickable SQL lineage plus a verified CPA checksum!

**Clara:** Let LLMs explain verified variances in clean executive English, NEVER let an LLM own a calculator or invent an unverified reason.

### Act 8: Blueprint 18 Approved: Compute in SQL, Verify Every Digit in Python

**Sam:** Freeze immutable close snapshots, compute every KPI in deterministic SQL. Run a post-generation Financial Claim Verifier inspired by Shubham Saboo's `awesome-llm-apps`, and hide unresolved drivers cleanly!

**Clara:** Grab our Blueprint Eighteen Claim-Verifier Spec and `awesome-llm-apps` credit links in the guide! Next in Episode Three, we build a Sandboxed Executive Dashboard and Generative UI Canvas using shared AG-UI state, MCP Apps iframes, and isolated E2B sandboxes!
