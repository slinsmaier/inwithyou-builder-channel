# S10 Ep 06: Picking AI Agent Frameworks Without Hype (ADK, OpenAI SDK, LangGraph, PydanticAI or Zero)

> **Series:** Decode Engineering: Executive Tech Fluency (Season 1 · Bridging Business & Engineering)  
> **Mental Model:** Renting A Tower Crane vs. Picking Up A Torque Wrench  
> **Target Runtime:** ~5.8 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Every quarter an AI architecture meeting stalls for three weeks debating Google ADK vs. OpenAI Agents SDK vs. LangGraph vs. PydanticAI vs. zero framework. Clara decodes all seven options using real empirical evidence from 155+ working apps in Shubham Saboo's awesome-llm-apps repo and gives executives a 5-question rubric to cut through framework hype in ten minutes.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Leadership and builders spend weeks debating viral AI agent frameworks or standardizing the whole company on one heavy abstraction even for thin bridges, cron scripts, or typed RAG jobs where simpler stacks excel.
- **Production Rule:** Match each agent workload to its proven fit across 7 options (Zero-Framework stdlib, Google ADK, OpenAI Agents SDK, PydanticAI, LangGraph, Agno, CopilotKit+AG-UI), isolate core business rules in plain framework-free Python modules, and evaluate stacks on testability, lock-in, and the 12 enduring invariants.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Evaluate our AI agent architecture before choosing a framework: compare Zero-Framework raw SDK vs Google ADK vs OpenAI Agents SDK vs PydanticAI vs LangGraph vs CopilotKit+AG-UI strictly on our workload shape, show how core business rules stay in plain Python outside the framework, and prove offline unit tests run with zero live API keys.
```

### Architecture / InfoSec Review Question

> Why does this app need a full agent framework instead of plain SDK plus standard library code, and how cleanly can we swap models or frameworks in six months without rewriting business rules?

### Drop-In `AGENTS.md` Rule

- **S10-06:** Never pick an AI agent framework from social-media hype: choose the narrowest workload fit (including Zero-Framework stdlib for thin cron/MCP/WebRTC services), keep business logic in plain framework-free modules, and evaluate every stack against offline testability and the 12 production invariants.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [awesome-llm-apps (155+ Production Reference Builds)](https://github.com/Shubhamsaboo/awesome-llm-apps) — Empirical framework usage across 155+ working agent apps by Shubham Saboo
- [ai_agent_framework_crash_course](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/ai_agent_framework_crash_course) — Side-by-side curriculum covering Google ADK (9 modules) and OpenAI Agents SDK (11 modules)
- [openai_remote_mcp_bridge](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/openai_remote_mcp_bridge) — Canonical proof that Zero-Framework raw SDK + stdlib excels for thin protocol bridges

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Three-Week Framework Debate That Shipped Zero User Value

**Clara:** Welcome to Episode Six of Decode Engineering! Today we decode the loudest, most confusing debate inside corporate tech meetings right now: which AI agent framework should we pick? To cut through vendor marketing, we analyzed real empirical usage across over one hundred fifty working builds inside Shubham Saboo's open-source Awesome LLM Apps repository on GitHub. Huge credit to Shubham Saboo for building a real-world benchmark anyone can inspect!

**Sam:** Picture Tuesday's architecture meeting! One engineer argues for Google ADK, another pushes OpenAI Agents SDK, a data scientist insists on LangGraph, a contractor prefers PydanticAI. A Staff Engineer says 'use zero framework at all! ' Every non-technical leader sits there drowning in acronyms while the project slips three weeks!

**Clara:** Picture our mental model: Renting A Tower Crane vs. Picking Up A Torque Wrench. Nobody asks 'which single construction tool should our company standardize on forever? ' You pick a torque wrench for tight bolts, a forklift for pallets, and a tower crane only when lifting steel girders!

### Act 2: The Core Enterprise Frameworks: ADK, OpenAI SDK & LangGraph

**Sam:** Translate the big four frameworks observed across Shubham Saboo's one hundred fifty-five modules into plain executive English! What is each one genuinely best at?

**Clara:** First, Google ADK, powering thirty-four apps plus a nine-module course inside Awesome LLM Apps. Best fit for multi-agent pipelines, Gemini Live voice and multimodal apps, and dual-surface FastAPI services thanks to native callbacks, plugins, and clean sequential or parallel teams! Second, OpenAI Agents SDK, powering fifteen apps plus an eleven-module course. Best fit for guardrailed single or multi-step assistants, structured handoffs, built-in tracing, and TTS voice pipelines!

**Clara:** Third, LangGraph: best fit when you explicitly need cyclic state machines with conditional loops, like Corrective RAG grading chunks, rewriting weak queries, and retrying cleanly! Fourth, Agno, seen in twenty-two apps: great for rapid internal Streamlit prototypes and testing local Ollama models in one afternoon!

### Act 3: The Precision Specialists: PydanticAI, CopilotKit & Zero-Framework

**Sam:** Now decode the three surgical options that often beat the big platforms: PydanticAI, CopilotKit plus AG-UI, and Zero-Framework!

**Clara:** Fifth, PydanticAI: unbeatable for strict-schema RAG and verification agents where typed dependency injection and Pydantic model validators force verbatim citations or deterministic refusals! Sixth, CopilotKit plus AG-UI, powering nine apps in the repo. The cleanest standard when humans and agents co-edit a live React canvas, kanban board, or MCP App iframe! And seventh, ZERO FRAMEWORK, just the raw model SDK plus plain standard library code!

**Sam:** Look at where Awesome LLM Apps deliberately chose ZERO framework. Thin WebRTC token minters like Excaliflow Live, remote MCP bridges like OpenAI Remote MCP Bridge, and deterministic scheduled cron pipelines like Release Radar! When latency, protocol visibility, and minimal dependencies come first, adding a giant framework only slows you down!

### Act 4: The Real Secret: Isolate Business Logic From Every Framework

**Clara:** Want to know why senior architects stop stressing over framework wars? Keep ninety percent of your company's real value, your ranking math, YAML policy checks, claim verifiers, and SQL queries, inside plain framework-free Python modules! Let the agent framework stay a thin outer shell that calls those plain modules!

**Sam:** If a framework goes stale or your company switches cloud vendors twelve months from now, you swap a two-hundred-line adapter shell in two days. While keeping every business rule and every offline unit test untouched!

### Act 5: AI Default Trap vs. Calm Executive Stack Selection

**Sam:** Give every VP and PM five plain questions they can ask in any AI architecture meeting to settle a framework debate in ten minutes!

**Clara:** Ask these five questions! One: what exact feature in this framework would we otherwise have to write by hand, and does Zero-Framework already cover it? Two: do our core business rules and verifiers live in plain code outside the framework? Three: can our full unit, refusal, and dry-run safety suite run offline with ZERO API keys?

**Clara:** Four: does our engineering team already operate this language and runtime in production with logging and SSO? And five: how cleanly does this stack enforce our twelve production invariants like citation refusal, least-privilege MCP routing, and declarative tool governance?

### Act 6: Why The 12 Invariants Matter 10x More Than Any SDK Name

**Sam:** Read that slip aloud for every steering committee! Almost ZERO corporate AI incidents happen because a team picked Google ADK instead of OpenAI Agents SDK! Ninety-nine percent happen because nobody built post-generation numeric checks, YAML tool governance, ephemeral voice tokens, or offline refusal tests!

**Clara:** Spend ten minutes picking the narrowest stack that fits your workload, and spend ninety percent of your review time verifying the twelve architectural invariants!

### Act 7: Pick Narrow, Keep Core Plain, And Audit Invariants

**Sam:** Pick the torque wrench when you need a torque wrench, keep your business logic in plain Python, and audit every agent against the twelve invariants. Big thanks to Shubham Saboo and the Awesome LLM Apps open-source community for grounding this guide in one hundred fifty-five real apps!

**Clara:** Grab our Decode Engineering Episode Six study guide with direct GitHub links and the five-question framework rubric to bring into your very next architecture review!
