# S11 Ep 05: The Runaway Multi-Agent Loop That Burned $48,000 Over a Holiday Weekend

> **Series:** Outage Autopsies: Corporate Software & AI Meltdowns (Season 2 · Agent Loops, Tool Caps & FinOps Blowups)  
> **Mental Model:** NTSB Black-Box Investigation of a Self-Driving Delivery Truck Circling a Closed Roundabout Until Empty  
> **Target Runtime:** ~5.9 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

On Friday evening before a 3-day holiday weekend, a newly launched multi-agent research workflow hits a 429 rate-limit error on an external data MCP tool. Because the Builder Agent and Reviewer Agent have no max-turn cap, no per-run token budget, no tool-output truncation, and an unlimited corporate credit card tied to the API key, the two agents politely bounce growing 120K-token error transcripts back and forth 41,000 times, burning $48,200 by Monday 8 AM. Crediting governance patterns from Shubham Saboo's awesome-llm-apps, Clara and Sam show the 4 hard circuit breakers every agent needs.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Launching autonomous or multi-agent loops wired to uncapped corporate LLM API keys with `while not done:` retry logic, unbounded context histories, and zero per-run token or dollar ceilings.
- **Production Rule:** Enforce four hard non-LLM circuit breakers: (1) hard `max_steps` (e.g., 8) and `max_tool_calls` per run, (2) hard per-run and per-user dollar/token budgets in a declarative YAML governance wrapper, (3) bounded tool-output truncation plus duplicate-error circuit breaker (abort after 2 identical errors), and (4) hard monthly spend caps + webhook kill alerts on the LLM provider account.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our multi-agent workflow for infinite loops and bill-shock failure modes. Wrap every LLM and MCP tool call in a deterministic governance layer enforcing max steps, max tool calls, bounded tool outputs, duplicate-error termination, per-run dollar caps, and provider billing limits.
```

### Architecture / InfoSec Review Question

> If an upstream MCP server returns HTTP 429 or malformed JSON all weekend, what exact hard dollar limit and max-step circuit breaker stops our agent loop inside 30 seconds?

### Drop-In `AGENTS.md` Rule

- **S11-05:** Never run an agent loop without hard deterministic bounds: enforce `max_steps`, `max_tool_calls`, duplicate-error circuit breakers, truncated tool outputs, declarative YAML per-session budgets, and provider-level hard monthly spend caps.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai_agent_governance](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/ai_agent_governance) — Declarative YAML policy engine enforcing tool allow/deny lists, per-session rate limits, and immutable audit trails
- [openai_remote_mcp_bridge](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/openai_remote_mcp_bridge) — Hard per-turn tool-call budgets, tool allowlisting, and bounded model-safe tool output truncation

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Black Box Monday 08:00 AM: Finance Calls About a $48,200 API Charge

**Clara:** Welcome to Autopsy Five! Today we open the black box on the fastest-growing surprise invoice in enterprise AI: the Holiday-Weekend Runaway Multi-Agent Loop.

**Sam:** Black-box timestamp: Friday five PM before a three-day holiday weekend! A Strategy team deploys a two-agent market-research crew. A Researcher pulls vendor filings via MCP, while a Reviewer rejects drafts until every table is complete! At six twelve PM, the external vendor API returns a temporary rate-limit error. Nobody checks Slack until Tuesday morning, when Finance flags a forty-eight-thousand-two-hundred-dollar LLM bill for ONE unfinished report!

**Clara:** Even worse than looping forty-one thousand times, every single retry appended the previous failed tool dump onto the conversation history! Context size snowballed to one hundred twenty thousand tokens per call, burning twenty cents on every single polite 'sorry, let me try again' message!

### Act 2: The Mental Model: A Self-Driving Truck Circling a Closed Roundabout

**Clara:** Picture our mental model: A Self-Driving Delivery Truck Circling a Closed Roundabout With an Unlimited Fuel Card! The Researcher sees a blocked gate and hands back an incomplete draft. The Reviewer's system prompt says, 'Never approve an incomplete draft; politely ask the Researcher to try again!' Neither agent realizes the bridge is closed, and nobody set a ten-mile fuel gauge!

**Sam:** Notice the classic prompt trap! The builder actually wrote inside the prompt, 'do not repeat yourself if a tool fails.' Asking an LLM inside English prose to police its own budget is like taping a sticky note to a runaway accelerator pedal!

### Act 3: Forensic Evidence: `while not approved` Plus an Uncapped Credit Card

**Sam:** Opening the orchestrator revealed three lines straight out of a weekend demo: `while not draft.approved`, run Researcher, pass the full growing history to Reviewer, repeat! Zero `max_turns` counter, zero tool output truncation, zero duplicate-error detector, and a production API key linked straight to an unlimited corporate billing tier!

**Clara:** Again, huge credit to Shubham Saboo and `awesome-llm-apps`! Look at `ai_agent_governance` and `openai_remote_mcp_bridge` in that repository! Both prove that deterministic code wrappers, never polite prompt sentences, must own tool budgets, rate limits, and output caps.

### Act 4: The 4 Non-Negotiable Circuit Breakers Every Agent Needs

**Clara:** Wire all four deterministic circuit breakers outside the LLM before any agent ever runs unattended! Breaker One: enforce hard `max_steps=8` and a hard `max_tool_calls` budget per run; on Step Nine, exit cleanly with a `BLOCKED` status! Breaker Two: track consecutive tool errors in code, and trip a Duplicate-Error Circuit Breaker the instant the same tool fails twice in a row!

**Sam:** Breaker Three: truncate raw MCP tool outputs to bounded token limits! Then enforce a declarative YAML policy wrapper setting a hard per-run dollar ceiling, like two dollars max per report. Breaker Four: configure a hard monthly spend ceiling AND automated twenty-four-hour anomaly alerts directly inside your OpenAI, Anthropic, or Google Cloud billing console, separate for staging versus production!

### Act 5: Why 'Graceful BLOCKED Status' Beats Stubborn Autonomy

**Sam:** Replay that exact Friday six twelve PM API hiccup with all four breakers installed! The MCP tool hits HTTP 429 twice inside twelve seconds. Breaker Two trips immediately, logs a clean `BLOCKED: upstream_rate_limit` verdict, alerts Ops Slack, and shuts down cleanly! Total weekend spend: fourteen cents instead of forty-eight thousand two hundred dollars!

**Clara:** Test this offline with a mock broken tool in unit tests! Force your tool mock to return `429` forever and assert that your orchestrator halts in under three calls with a `BLOCKED` status!

### Act 6: Uncapped Multi-Agent Loops vs. Bounded Policy Wrappers

**Sam:** Never let probabilistic AI models hold an unguarded loop or an unlimited fuel card! Deterministic code holds the stopwatch, the error counter, and the dollar ceiling.

**Clara:** Before approving any autonomous agent, ask one CFO-saving question: if an API returns errors all weekend, what exact hard cap stops this agent under two dollars?

### Act 7: Autopsy Closed: Cap Turns, Cap Outputs, Cap Dollars in Code

**Sam:** Enforce `max_steps`, duplicate-error circuit breakers, bounded MCP outputs, declarative YAML budgets inspired by Shubham Saboo's `awesome-llm-apps`, and hard provider spend caps on every single agent!

**Clara:** Grab our Case 05 Agent Circuit-Breaker Checklist in the guide. Next in Autopsy Six, we open the black box on ONE routine employee offboarding click that silently triggered `ON DELETE CASCADE` and vaporized five years of SOX invoice history!
