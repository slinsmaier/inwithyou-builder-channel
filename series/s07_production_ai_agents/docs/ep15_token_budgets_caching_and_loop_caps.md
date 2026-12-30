# S07 Ep 15: Token Budgets, Prompt Caching & Runaway Loop Caps

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 3 · Cost, Observability, Privacy & Launch Gates)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An autonomous agent retries a broken vendor tool 47 times inside a loop while re-sending a 60,000-token handbook prefix on every single turn; one weekend bug burns $4,800 before Monday morning.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run unbounded while-loops for tool-calling agents, paste dynamic timestamps at the start of prompts breaking prompt caching, return raw megabyte API responses into context, and skip hard daily/monthly dollar caps.
- **Production Rule:** Place static instructions and shared handbooks at the top of prompts to unlock 75% to 90% prompt caching discounts, cap tool responses and per-turn step counts (max_steps <= 8), enforce per-user daily and org monthly hard spend circuit breakers with 50/80/100% alerts, and halt cleanly on repeated identical tool errors.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Add four FinOps and loop-safety controls to our agent runtime: (1) order prompts with static instructions and docs first so provider prompt caching hits, (2) truncate tool outputs and enforce hard max_steps <= 8 plus identical-error circuit breakers, (3) enforce per-user daily and org monthly hard token/dollar budgets in Redis or Postgres, and (4) alert at 50%, 80%, and 100%.
```

### Architecture / InfoSec Review Question

> If an external API starts returning 500 errors at 2 AM Saturday, how many times will your agent loop before halting, and what hard dollar circuit breaker stops an invoice spike?

### Drop-In `AGENTS.md` Rule

- **S07-15:** Bound every agent loop and token spend in deterministic code: place static context first for prompt caching, cap tool output sizes and max_steps (<= 8), break immediately on repeated tool errors, and enforce per-user and monthly hard dollar circuit breakers with 50/80/100% alerts.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [openai_remote_mcp_bridge](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/openai_remote_mcp_bridge) — Hard per-turn tool-call budgets and bounded model-safe tool output truncation
- [ai_agent_governance](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/ai_agent_governance) — Declarative per-session rate limits and budget caps enforced deterministically

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 47-Turn Weekend Retry Loop That Cost $4,800

**Sam:** Every corporate builder dreads this Monday email from Finance! On Saturday night, a vendor CRM endpoint went down with HTTP 500. An internal sales agent sitting inside an unbounded loop retried that broken tool forty-seven times in a row. Re-sending a sixty-thousand-token product catalog on every single retry! Across dozens of queued jobs, one bug burned four thousand eight hundred dollars!

**Clara:** That is Universal Invariant Six from Shubham Saboo's Awesome LLM Apps playbook: hard bounds on EVERY loop and payload! On our analyst floor, no junior analyst keeps dialing a dead phone number forty-seven times while FedExing a binder every call. Four simple mechanical limits stop runaway bills cold!

**Sam:** Walk me through all four guards: how does prompt caching slash base bills, and how do we kill runaway loops on strike two?

### Act 2: Prompt Caching: Put Static Docs First, Dynamic Text Last

**Clara:** Major model providers offer seventy-five to ninety percent discounts on repeated input tokens through Prompt Caching, YET one tiny ordering mistake breaks it completely! Caches match strictly from the very first token forward. If your code puts today's timestamp or the user's name on line one, every single call misses the cache!

**Sam:** Put all unchanging content at the TOP: system instructions, tool schemas, and shared company handbooks. Put changing details like current time, user ID, and live question strictly at the BOTTOM! That one ten-minute reorder slashes repeated input costs dramatically without changing a single word of output.

**Clara:** Always inspect provider cache-hit token counts in your Staging logs before launch! If cached tokens read zero, look at line one of your prompt and move the dynamic variable straight to the bottom.

### Act 3: Hard Step Caps, Bounded Payloads & Dollar Circuit Breakers

**Clara:** Now add three hard execution caps straight from Remote MCP Bridge and AI Agent Governance in Awesome LLM Apps! First, hard-cap max steps per request at six or eight, plus a wall-clock timeout. Second, truncate every tool output to a bounded size so one giant database dump never bloats context to a hundred thousand tokens. Third, if the SAME tool fails twice with the same error, break immediately and tell the user cleanly!

**Sam:** Fourth, add a real dollar circuit breaker tracked in Redis or Postgres! Set a per-user daily token quota AND an org-wide monthly hard cap with automated Slack alerts at fifty percent, eighty percent, and one hundred percent. At one hundred percent, requests fail gracefully with a friendly quota banner instead of quietly running up a twenty-thousand-dollar credit card bill!

### Act 4: AI Default Trap vs. Cached & Circuit-Broken Runtime

**Clara:** Check input sizes BEFORE invoking any model too! Reject a surprise five-hundred-page PDF upload right at the API border with a clean fifty-page limit. Never shove half a million tokens into one expensive prompt.

**Sam:** When Finance asks 'what is our absolute worst-case monthly spend on this tool? ' you point straight to your enforced monthly ceiling and say: 'Mathematically capped at five hundred dollars, impossible to exceed! '

**Clara:** Set max output tokens on every API call too! Never let a runaway completion ramble for eight thousand output tokens when your UI only needs a three-hundred-word summary.

### Act 5: Cache Static Prefixes And Cap Every Step, Byte & Dollar

**Sam:** Put static docs at the top for prompt caching, bound tool outputs and max steps, break on duplicate errors, and enforce hard dollar ceilings.

**Clara:** Cost is locked down! Next in Episode Sixteen: Golden Evaluation Datasets so one tiny prompt tweak never silently breaks production quality!
