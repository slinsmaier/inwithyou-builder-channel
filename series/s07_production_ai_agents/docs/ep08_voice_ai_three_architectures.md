# S07 Ep 08: Voice AI Systems: Direct WebRTC, Live Teams & Pipeline TTS

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 2 · Governance, Voice, GenUI & Fleets)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A Field Service team ships a browser voice assistant holding a raw Gemini API key and 40 tiny tools; attackers scrape the key in days, and live voice repeats duplicate ticket updates mid-sentence.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ship long-lived LLM keys directly into browser voice apps, expose 40 tiny tools that stall audio latency, forget per-turn tool deduplication, and block live conversation waiting on slow backend document workflows.
- **Production Rule:** Pick among 3 Voice AI tiers (Turn-based TTS, Live Voice + Async ADK Team, or Direct Browser-to-Model WebRTC); mint short-lived ephemeral interaction tokens strictly from a server, keep live voice decoupled from slow background teams, use 5 coarse tools with 6-second per-turn deduplication, and send silent state notes plus animation-aware snapshots.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Design our Voice AI app using the narrowest tier (TTS pipeline vs Live+Async Team vs Direct WebRTC): mint short-lived ephemeral interaction tokens on the server (zero keys in browser), gate token refreshes to server-minted IDs, expose <= 6 coarse tools with 6s per-turn deduplication reset on interruption, and return verified post-edit state from every tool.
```

### Architecture / InfoSec Review Question

> Are any long-lived model API keys exposed to the browser in your voice client, and what prevents a live voice model from firing the same mutating tool call twice in two seconds?

### Drop-In `AGENTS.md` Rule

- **S07-08:** Never ship API keys to voice browser clients: mint short-lived server-tracked ephemeral tokens, decouple live voice from slow async compliance teams, design <= 6 coarse self-checking tools, sync UI silently, and deduplicate mutating voice tool calls per turn (~6s) with reset on interruption.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [excaliflow_live](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/excaliflow_live) — Direct WebRTC voice + ephemeral tokens, silent state grounding, 6s tool dedup, and 5 coarse tools
- [insurance_claim_live_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/insurance_claim_live_agent_team) — Live voice/camera intake decoupled from async Google ADK background compliance packet assembly
- [customer_support_voice_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/customer_support_voice_agent) — Classic turn-based RAG + OpenAI TTS pipeline when barge-in latency is unnecessary

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Scraped Browser Key & The Double-Booked Field Ticket

**Sam:** Voice AI demos look pure magic! Until a Field Service team ships a browser voice app to technicians. First, they put their raw API key in frontend JavaScript so audio felt fast, and attackers scraped the key in forty-eight hours! Second, during noisy calls, the live model fired the 'create dispatch ticket' tool TWICE in three seconds!

**Clara:** Shubham Saboo's Awesome LLM Apps repo breaks Voice AI into three crystal-clear tiers, and his Excaliflow Live build documents the exact production fixes! First, pick the simplest tier you need.

**Sam:** Tier One is classic Turn-Based TTS like his Customer Support Voice Agent. Prompt to RAG to spoken audio, awesome for tours or async voice notes when instant barge-in is not needed! Tier Two is Live Voice plus Camera feeding a slow async Google ADK background team, like his Insurance Claim Live Agent Team. Real-time chat stays snappy while background agents assemble compliance packets!

### Act 2: Tier 3: Direct WebRTC & Server-Minted Ephemeral Tokens

**Clara:** And Tier Three is Direct Browser-to-Model WebRTC, shown brilliantly in Excaliflow Live! Notice Universal Invariant Eight: NEVER ship long-lived API keys to browsers! A tiny backend server mints short-lived, interaction-scoped ephemeral tokens, tracks server-minted interaction IDs, and restricts refreshes strictly to known IDs. The browser streams audio straight to Gemini Live at sub-second latency with zero exposed secrets!

**Sam:** And when a user clicks a box on screen. Says 'make this red,' how does the voice model know what 'this' is without interrupting the human every time they move the mouse?

**Clara:** Dual-channel grounding! When a human clicks or selects something, the browser sends a tiny SILENT text note that updates context without triggering unsolicited speech, paired with throttled, animation-aware snapshots. The model never sees half-drawn frames!

**Sam:** How short should an ephemeral WebRTC token live? Keep each token tight, measured in minutes, tied strictly to ONE server-minted interaction ID. Even if someone inspects network traffic on a laptop, that token expires rapidly and cannot open new unauthorized sessions!

### Act 3: Three Hard-Won Tool Rules For Live Voice Models

**Sam:** Now tell me how Excaliflow Live stopped duplicate ticket mutations and kept voice response speed snappy!

**Clara:** Three battle-tested rules! First, five coarse high-level tools beat forty micro-tools for voice latency every single time. Second, cache mutating tool-call keys for six seconds inside your tool runner to drop duplicate live calls. Reset that cache immediately when the user barges in or goes idle!

**Clara:** Third, return a compact verified summary plus any layout problems from EVERY tool edit, so the voice agent only narrates what actually succeeded on screen!

**Sam:** Picture a technician tapping a pump valve on a tablet diagram and asking 'what bolt size fits here? ' Because the silent state note already told the model which valve is selected, the voice replies cleanly in under a second!

### Act 4: AI Default Trap vs. Production Voice Architecture

**Sam:** For insurance, healthcare, or field service, pairing snappy live voice intake with a separate async ADK compliance team gives customers instant conversation AND gives Legal an audited packet!

**Clara:** Real-time audio never blocks on slow compliance checks, and slow compliance checks never rush just to keep a voice call moving!

### Act 5: Ephemeral Auth, Silent Sync, Coarse Deduped Tools

**Sam:** Pick the simplest voice tier, mint ephemeral tokens server-side, sync clicks silently, expose coarse tools, and deduplicate mutations for six seconds.

**Clara:** Next in Episode Nine: moving beyond plain chat boxes with Generative UI! Shared-state canvases, sandboxed MCP App iframes, and E2B code sandboxes!
