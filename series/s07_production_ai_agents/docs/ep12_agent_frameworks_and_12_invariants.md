# S07 Ep 12: Choosing An Agent Framework & The 12 Production Invariants

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 2 · Governance, Voice, GenUI & Fleets)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A builder spends four weeks rewriting one internal workflow across three trending agent frameworks after social-media threads, while still shipping zero offline tests, zero spend caps, and zero refusal checks.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders chase weekly framework hype on social media, lock latency-critical services into heavy abstractions, and ship AI agents with zero offline sample tests, refusal checks, or side-effect mocks.
- **Production Rule:** Pick frameworks strictly by workload fit (Google ADK for multi-agent/multimodal services, OpenAI Agents SDK for guardrailed handoffs, PydanticAI for strict typed RAG, LangGraph for cyclic state graphs, CopilotKit+AG-UI for live canvases, Zero-Framework stdlib for thin latency-critical bridges/cron), design offline deterministic sample modes from day one, and verify all 5 testing layers before launch.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Justify our agent framework choice against Zero-Framework raw SDK, Google ADK, OpenAI Agents SDK, PydanticAI, LangGraph, and CopilotKit+AG-UI. Then build our 5-layer test suite: (1) offline unit tests with zero API keys, (2) contract and refusal fail-closed tests, (3) mocked dry-run/policy-deny side-effect tests, (4) skill evals if applicable, and (5) one bounded live smoke test.
```

### Architecture / InfoSec Review Question

> Can your entire unit, refusal, and side-effect safety test suite run offline in CI with zero live LLM API keys, and what hard spend cap bounds any paid tool or x402 API calls?

### Drop-In `AGENTS.md` Rule

- **S07-12:** Pick the narrowest agent framework (or Zero-Framework stdlib) that fits the workload, build offline deterministic sample modes from day one, cap all paid loops and x402 spend on testnet first, and pass all 5 verification layers before shipping.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai_agent_framework_crash_course](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/ai_agent_framework_crash_course) — Side-by-side production courses for Google ADK, OpenAI Agents SDK, and multi-framework patterns
- [ai_x402_paying_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/starter_ai_agents/ai_x402_paying_agent) — HTTP 402 per-call USDC negotiation via x402 developed against testnet + mock seller with spend caps
- [awesome-llm-apps (155+ Production Modules)](https://github.com/Shubhamsaboo/awesome-llm-apps) — Empirical framework usage and 12 universal production invariants distilled across 155 real builds

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Four Weeks Of Framework Churn And Still Zero Offline Tests

**Sam:** Every Monday a new AI agent framework trends online! I watched a sharp PM burn four weeks chasing three different framework rewrites for one internal research app. On launch week, it STILL had zero offline tests, zero citation checks, and zero spend caps!

**Clara:** What makes Shubham Saboo's Awesome LLM Apps repo so rare is empirical evidence across over one hundred fifty working builds! Instead of guessing from hype threads, we can see exactly which tool fits which job, and when ZERO framework wins!

**Sam:** Give me the 60-second executive cheat sheet across Google ADK, OpenAI Agents SDK, PydanticAI, Agno, LangGraph, CopilotKit, and Zero-Framework!

### Act 2: The 7-Option Framework Fit Map (Including Zero-Framework)

**Clara:** Each option owns a clear sweet spot! Pick Google ADK for multi-agent pipelines, Gemini Live multimodal apps, and dual-surface FastAPI services. Pick OpenAI Agents SDK for guardrailed assistants, crisp handoffs, and TTS voice pipelines. Pick PydanticAI whenever strict typed RAG citations and deterministic refusals come first!

**Sam:** Pick Agno for super fast Streamlit prototypes and local Ollama tests. Pick LangGraph when you need explicit cyclic loops like Corrective RAG grading and query rewrites. Pick CopilotKit plus AG-UI for live co-edited React canvases. And pick ZERO framework, just raw SDK plus standard library, for WebRTC token minters, remote MCP bridges, and deterministic cron!

**Clara:** Here is my favorite lock-in check: keep your ranking logic, SQL queries, YAML policy checks, and numeric verifiers inside plain Python files! Let the framework stay a thin shell around plain code so switching SDKs takes two days instead of two months.

### Act 3: Agent Economics (x402) & Offline-First Testability

**Clara:** Now notice two forward-looking invariants from Awesome LLM Apps! First, Universal Invariant Eleven: build offline deterministic sample modes from day one! Every agent should run demos, tool discovery, and unit tests with ZERO network calls and ZERO paid API keys. Second, watch emerging x402 agent economics like his x402 Paying Agent, where agents pay per API call via HTTP 402! Always develop paid agent loops against a testnet and local mock seller with strict dollar spend caps!

**Sam:** Suppose my builder team says our agent is done and ready for corporate users! What five test layers prove it is actually production-grade?

**Sam:** Testing x402 against Base Sepolia testnet plus a local mock seller script lets Finance. Security watch exact HTTP 402 price negotiation and hard dollar caps work end-to-end before a single real cent ever moves!

### Act 4: The 5-Layer Production Agent Verification Checklist

**Clara:** Five clean layers! One: offline unit tests with zero API keys catching regressions like negated phrases and date flips. Two: contract and refusal tests proving missing citations or out-of-policy tool calls fail closed. Three: mocked side-effect tests proving dry-run or missing auth triggers ZERO outbound sends.

**Clara:** Four: skill lint, security scan, and negative-prompt trigger evals whenever shipping reusable skills. Five: one bounded live smoke test verifying real tool calling, timeout recovery, and token budgets! Print those twelve production invariants on one page inside your team wiki and check every single new AI proposal against them before picking a framework.

### Act 5: Frameworks Rotate; The 12 Production Invariants Endure

**Sam:** Frameworks will keep rotating every six months, yet these twelve architectural invariants endure! Huge thanks again to Shubham Saboo and the entire Awesome LLM Apps open-source community on GitHub.

**Clara:** Grab our Series Seven AGENTS. md pack and full episode study guides with direct links to every canonical repo build! Next in Phase Three, we go deep on model routing, prompt caching, observability, and Enterprise AI launch gates!
