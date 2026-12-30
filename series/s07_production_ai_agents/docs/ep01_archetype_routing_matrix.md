# S07 Ep 01: Choosing the Narrowest AI Architecture First

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 1 · Routing, Grounding & Verification)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An Ops Director asks a coding tool for an autonomous multi-agent platform to automate a weekly status check; two weeks later it burns $900 a month and hallucinates numbers a 40-line script computes for free.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ask coding tools to wire autonomous multi-agent swarms for every workflow, adding latency, token cost, and non-deterministic failures to jobs plain code handles reliably.
- **Production Rule:** Route every requirement through an Archetype Routing Matrix first: give deterministic code all math, rules, permissions, and scheduled scrapes, and pick the single narrowest AI archetype for ambiguity, extraction, or synthesis.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Before writing any agent code, map our workflow against the 11 agent archetypes (deterministic cron, typed RAG, scoped MCP, voice WebRTC, shared-state GenUI, blind panel, governance wrapper). Identify every step plain deterministic code should own instead of an LLM.
```

### Architecture / InfoSec Review Question

> Why does this workflow require an LLM or multi-agent loop instead of deterministic code, and which narrow architecture limits blast radius and token spend?

### Drop-In `AGENTS.md` Rule

- **S07-01:** Pick the narrowest AI archetype that satisfies the job before scaffolding code: deterministic code always owns math, rules, permissions, and cron loops, while LLMs handle ambiguity, extraction, and synthesis.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [awesome-llm-apps (155+ open-source implementations)](https://github.com/Shubhamsaboo/awesome-llm-apps) — Master open-source reference repository spanning 11 production agent archetypes
- [release_radar_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/always_on_agents/release_radar_agent) — Deterministic cron pipeline paired with an interactive chat surface
- [ai_chess_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/autonomous_game_playing_agent_apps/ai_chess_agent) — Separating LLM policy decisions from deterministic rule enforcement

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $900 Autonomous Swarm Doing A 40-Line Script's Job

**Clara:** Welcome to Series Seven: Production AI and Agentic Systems Deep Dive! For this entire season, we studied over one hundred fifty real open-source agent builds inside Shubham Saboo's Awesome LLM Apps repository on GitHub. Big credit to Shubham Saboo for building one of the clearest public pattern libraries anywhere.

**Sam:** I needed this series last quarter! An Ops team built a five-agent autonomous swarm to read weekly invoice totals and flag late vendors. Two weeks in, the bill hit nine hundred dollars a month, and the swarm miscalculated three totals that a forty-line Python script solves for free!

**Clara:** Picture Series Seven as The Supervised Junior Analyst Floor. You never hire a five-person debate committee to stamp receipts at the front desk. You hire the single narrowest specialist for the task, and you hand calculators to software instead of guessing in prose!

### Act 2: The First Split: Deterministic Code vs. Probabilistic LLM

**Sam:** Before I pick a framework or prompt an agent, how do I draw the clean boundary between plain code and an LLM?

**Clara:** Write this rule at the top of every spec: deterministic code owns rules, math, permissions, and cron schedules. Look at the Chess Agent inside Shubham Saboo's Awesome LLM Apps repo. Two LLMs pick chess strategy, yet a separate deterministic Board Proxy validates every single move. Illegal moves never touch the board!

**Sam:** So LLMs handle messy ambiguity like reading PDFs, classifying customer emails, and drafting plain summaries. Plain code enforces arithmetic, database writes, approval caps, and nightly schedules every single time.

**Clara:** Try this thirty-second litmus test on every feature ticket! Ask yourself: if I feed the exact same input twice, must the output match down to the penny? If yes, write plain code. Use an LLM only when human wording changes every day.

### Act 3: The Archetype Routing Matrix: 11 Proven Shapes

**Clara:** Across all eleven archetypes in Awesome LLM Apps, winning teams always start at the bottom rung and climb only when forced! Need a recurring briefing? Pick Dual-Surface Cron like the Release Radar Agent. Need accurate document answers? Pick Typed RAG plus post-verification.

**Sam:** And when do heavier architectures like MCP routers, Generative UI canvases, live WebRTC voice, or multi-model panels actually earn their keep?

**Clara:** Only when the business trigger demands it! Use Scoped MCP Routers when specialists need separate external tools. Use Shared-State Generative UI when humans and agents co-edit a live board. Use Blind Multi-Model Panels only for high-stakes reviews where one model's blind spot costs real money!

**Sam:** That routing table saves budget immediately! Instead of pitching a vague enterprise AI platform, you point straight to one specific pattern from Awesome LLM Apps. Finance sees exact token costs, and Engineering sees exact boundaries on page one!

### Act 4: AI Default Trap vs. Narrow-First Routing

**Sam:** If I tell my coding tool to build an AI agent without naming the archetype. It drops in a generic chat loop with twenty loose tools and zero guardrails!

**Clara:** Stop your coding agent first and ask: which steps belong in plain Python or SQL, and what is the narrowest archetype for the remaining ambiguity? That single five-minute check cuts latency, token bills, and InfoSec review time in half!

**Sam:** Every study guide in Series Seven links directly to the exact canonical implementation in Shubham Saboo's GitHub repo, so you can inspect working production code alongside our blueprint.

### Act 5: Start Narrow, Prove Value, Climb Only On Evidence

**Sam:** Give plain code every rule, calculation, and schedule. Pick the narrowest archetype for the messy human text left over.

**Clara:** Next in Episode Two: how Dual-Surface Always-On Agents run recurring briefings with zero cron token spend and ironclad email safety!
