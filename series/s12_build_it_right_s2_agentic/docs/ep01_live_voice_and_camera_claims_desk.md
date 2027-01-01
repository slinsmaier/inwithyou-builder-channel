# S12 Ep 01: Blueprint 17: Live Voice & Camera Insurance / Warranty Intake Desk

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Voice & Multimodal Field Operations)  
> **Mental Model:** Emergency Room Triage Nurse Handing a Structured Chart to the Claims Back Office  
> **Target Runtime:** ~8.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Insurance, warranty, and equipment-rental teams lose millions in slow manual phone intake and blurry emailed photos. Clara and Sam architect a real-time Voice & Camera Intake Desk inspired by Shubham Saboo's awesome-llm-apps (`insurance_claim_live_agent_team` & `excaliflow_live`): thin backend ephemeral WebRTC token minting, live voice + throttled camera frame grounding, per-turn tool deduplication, shared Postgres field notebook, and an async ADK compliance team compiling a human-adjuster packet.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Shipping API keys to the mobile browser, blocking live phone conversation while running slow 15-second policy checks inline, and letting live voice models fire duplicate mutating tool calls on choppy audio.
- **Production Rule:** Split the architecture into Two Speeds: (1) a thin server minting short-lived interaction-scoped WebRTC tokens with 5 coarse-grained tools and 6-second per-turn deduplication writing structured facts plus encrypted S3 photo keys to a Postgres field notebook, and (2) an asynchronous Google ADK background worker team verifying policy coverage, checking fraud signals, and queuing a human-adjuster review packet.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Architect our Live Voice & Camera Intake Desk using the Two-Speed pattern from Shubhamsaboo/awesome-llm-apps: (1) Node/FastAPI server minting ephemeral interaction-scoped WebRTC tokens (zero browser API keys), (2) <= 5 coarse voice tools with 6s duplicate-call caching reset on interruption, (3) Postgres `claim_notebooks` + presigned encrypted S3 photo storage, and (4) an async ADK compliance crew producing a human-reviewable adjuster packet with zero auto-payout authority.
```

### Architecture / InfoSec Review Question

> Where are our Gemini Live API keys stored during browser WebRTC calls, how do we prevent duplicate claim writes when callers interrupt mid-sentence, and can the voice bot ever approve a payout without a licensed human adjuster?

### Drop-In `AGENTS.md` Rule

- **S12-01:** Architect live voice + camera workflows at Two Speeds: mint ephemeral interaction-scoped WebRTC tokens server-side with coarse deduplicated tools, and decouple all slow policy, fraud, and compliance assembly into an async background team behind a human approval gate.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [insurance_claim_live_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/insurance_claim_live_agent_team) — Decouples real-time Gemini Live voice+camera intake from an async Google ADK background compliance and packet-assembly team
- [excaliflow_live](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/excaliflow_live) — Ephemeral server-minted v1beta WebRTC tokens, silent state grounding notes, animation-aware snapshots, and 6-second per-turn tool deduplication

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Replacing 45-Minute Hold Queues & Blurry Photos

**Clara:** Welcome to Season Two of Build It Right: Agentic and Vertical AI Apps! Today we build Blueprint Seventeen: a Live Voice and Camera Claims Intake Desk! This blueprint adapts two standout patterns from Shubham Saboo's open-source `awesome-llm-apps` repository: `insurance_claim_live_agent_team` and `excaliflow_live`.

**Sam:** Walk into any auto insurer, home warranty company, or heavy-equipment fleet! A customer breaks a windshield or cracks a loader axle. Today they sit on hold for forty-five minutes, read a seventeen-digit serial number twice. Email six blurry dark photos that adjusters bounce back three days later! Operations wants a mobile web link where the customer talks naturally, points their camera at the damage, and walks away in four minutes with a complete claim file!

**Clara:** Picture our mental model: An Emergency Room Triage Nurse Handing a Structured Chart to the Claims Back Office! The triage nurse keeps calm, natural, sub-second conversation while snapping crisp photos and logging vital facts. Meanwhile, doctors in the back office inspect coverage policies, run fraud checks, and assemble the final legal packet without making the patient wait in dead silence!

### Act 2: The Core Architecture Split: Real-Time WebRTC vs. Async Background Team

**Sam:** Watch what happens when an AI coding tool builds this naively! It connects a voice bot directly to a twelve-second policy RAG search and a five-second CRM lookup! Every time the customer says 'my left headlight cracked,' the voice bot freezes in twelve seconds of awkward dead silence while tools churn!

**Clara:** That is why we decouple the architecture cleanly into Two Speeds! Speed One is the Live Front Desk. The customer's browser streams audio and throttled camera snapshots directly over WebRTC to Gemini Live for ultra-natural barge-in conversation under four hundred milliseconds! Its ONLY job is capturing clear photos and writing structured facts into a shared Postgres Field Notebook! Speed Two is an asynchronous Google ADK background agent team watching that Field Notebook: checking policy exclusions, estimating parts. Building the adjuster packet calmly after each saved fact!

**Sam:** The caller never hears a single awkward pause! The voice nurse guides them: 'Tilt the phone slightly left so I can read the VIN plate cleanly. Got it! Saved to your claim notebook. ' Seconds after they hang up, the back-office ADK team has already compiled the full adjuster brief!

### Act 3: Security Gate 1: Never Ship LLM API Keys to the Browser

**Clara:** Now inspect Security Gate One! Direct browser-to-model WebRTC cuts voice latency in half, yet beginners often embed their long-lived `GEMINI_API_KEY` straight into frontend JavaScript! One attacker opening Chrome DevTools steals your corporate AI billing key in five seconds! Following `excaliflow_live`, our thin backend exposes `POST /api/live/session`: it verifies the claimant's one-time SMS link. Mints a short-lived ephemeral interaction token, records the server-minted `interaction_id`, and gates every token refresh strictly to known server IDs!

**Sam:** Cap every voice intake session cleanly at fifteen minutes maximum and throttle camera uploads to one crisp JPEG every two seconds only while the customer taps 'Inspect Damage'! Zero wasted video tokens, zero runaway open tabs!

### Act 4: Voice Tool Physics: 5 Coarse Tools + 6-Second Per-Turn Deduplication

**Sam:** Here is a hard-won production secret straight from `excaliflow_live`! Real-time voice models frequently fire DUPLICATE mutating tool calls two seconds apart when background road noise triggers an interruption! And giving a voice model forty micro-tools destroys response latency!

**Clara:** Give the live voice agent at most FOUR coarse-grained tools: `save_claim_fact`, `capture_verified_photo`, `get_missing_checklist`, and `submit_intake_packet`! Wrap every tool call in a six-second per-turn deduplication cache that resets cleanly on barge-in interruption or turn idle! Return a self-checking `{ saved, missing_fields }` summary from every tool so the voice agent only confirms facts actually written to Postgres! And when the user taps a screen button, send a compact `mode: silent` note so the model stays grounded without randomly interrupting speech!

### Act 5: Data Vault: Postgres Field Notebook + Encrypted Object Storage Photos

**Sam:** Look at the durable vault behind the scenes! Four normalized Postgres tables: `claims`, `claim_facts`, `claim_media`, and `adjuster_packets`! Every captured damage photo uploads directly to encrypted Object Storage via a presigned URL, storing ONLY the `s3_key`, capture timestamp. SHA-256 content hash inside Postgres for fraud chain-of-custody!

**Clara:** Before WebRTC audio opens, require one explicit screen tap confirming voice and camera recording consent, logged with timestamp in Postgres! And auto-expire raw audio recordings per state insurance law while preserving structured facts and photos under `ON DELETE RESTRICT`!

### Act 6: The Async ADK Back Office & Human Adjuster Authority Gate

**Clara:** The moment the caller taps Finish, Postgres commits `status = 'intake_complete'` and enqueues one idempotent background job! Our async Google ADK team wakes up with three specialized roles: Role One checks the exact policy effective dates and deductible in deterministic SQL! Role Two inspects photo sharpness, VIN match, and duplicate image hashes! Role Three assembles a crisp 1-page Adjuster Review Packet with clickable photo timestamps and verbatim transcript quotes!

**Sam:** Notice the iron compliance boundary: neither the live voice bot nor the background ADK team holds payment credentials or authority to deny a claim! A licensed human adjuster reviews the pre-built packet in ninety seconds instead of forty-five minutes and clicks Approve or Request Info!

### Act 7: Blocking Demo Voice Bot vs. Two-Speed Enterprise Claims Desk

**Sam:** Before running live calls, prove all five safety layers offline! Unit-test duplicate tool calls firing inside six seconds, test expired token refreshes returning `403`, test blurry photo rejection. Verify zero outbound payout APIs exist anywhere in the agent container!

**Clara:** Customers get a zero-hold, empathetic four-minute intake right from the roadside. Human adjusters handle five times more claims with higher fraud accuracy and spotless audit trails!

### Act 8: Blueprint 17 Approved: Live Triage Front Desk, Async Compliance Vault

**Sam:** Mint ephemeral WebRTC tokens server-side, keep live voice to four coarse deduplicated tools writing a Postgres Field Notebook. Offload policy checks to an async ADK team behind a licensed human adjuster!

**Clara:** Grab our Blueprint Seventeen Schema, Ephemeral Token Spec, and `awesome-llm-apps` credit links in the guide! Next in Episode Two, we build a Month-End Finance Close and Earnings Claim Verifier where deterministic Python verifies every single LLM number before the CFO ever sees it!
