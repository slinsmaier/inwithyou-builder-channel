# S07 Ep 06: MCP Architecture: Bounded Bridges & Least-Privilege Routers

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 1 · Routing, Grounding & Verification)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.1 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An IT team plugs six MCP servers into one Company Super-Agent; 120 tool schemas bloat every prompt, stretch replies to 18 seconds, and let a code-review question accidentally invoke a billing tool.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders attach every corporate MCP server (Jira, GitHub, Billing, Slack, Browser) to one all-access mega-agent, bloating prompts with 100+ tool schemas and expanding security blast radius.
- **Production Rule:** Route intent first into narrow specialists mounting only their required MCP servers; on remote bridges, paginate list_tools(), enforce explicit --tools allowlists, cap tool outputs and per-turn tool-call budgets, support keyless --list-tools discovery, and keep secrets separate from topology config.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Replace our single all-tool MCP agent with a Least-Privilege Multi-MCP Router: classify user intent first, mount only the specialist's allowlisted MCP tools, paginate list_tools(), cap tool output payload sizes and per-turn tool-call budgets, expose a keyless --list-tools command, and split secrets from server config.
```

### Architecture / InfoSec Review Question

> Why does a read-only Research specialist have access to Billing or Production GitHub MCP tools, and what hard cap stops a runaway tool-calling loop?

### Drop-In `AGENTS.md` Rule

- **S07-06:** Never mount all MCP servers on one mega-agent: use an intent router to attach least-privilege MCP servers per specialist, enforce --tools allowlists, bounded outputs, hard per-turn tool-call budgets, and separate secrets from MCP config.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [openai_remote_mcp_bridge](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/openai_remote_mcp_bridge) — Framework-free Streamable HTTP MCP bridge with list_tools pagination, --tools allowlist, bounded outputs, and call budget
- [multi_mcp_agent_router](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/multi_mcp_agent_router) — Least-privilege intent router mounting only the MCP servers required by each specialist role
- [browser_mcp_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/browser_mcp_agent) — Separating mcp_agent.secrets.yaml from mcp_agent.config.yaml with explicit runtime dependencies

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 120-Tool Mega-Agent That Poked Billing During A Code Review

**Sam:** Model Context Protocol, or MCP, makes plugging tools into AI agents feel effortless! So an IT team hooks Jira, GitHub, Billing, HR, Slack, and a browser into ONE mega-agent. Suddenly one hundred twenty tool schemas flood every single prompt! Latency jumps to eighteen seconds, accuracy drops, and a code-review prompt accidentally queries a customer billing tool!

**Clara:** On our analyst floor, you NEVER hand one intern the master key ring to HR, Treasury, and the server room! Look at the MCP AI Agents folder in Shubham Saboo's Awesome LLM Apps repo on GitHub. Three clean builds show how production MCP actually works.

**Sam:** Start with the Multi-MCP Agent Router! How does it break up the mega-agent without making the user pick menus manually?

### Act 2: Least-Privilege Multi-MCP Intent Routing

**Clara:** A tiny lightweight Intent Router reads the user request first and classifies the lane: Code Review, Security, Research, or Finance. Only THEN does it spin up that narrow specialist carrying ONLY the MCP servers for that lane! Prompt schemas shrink by eighty percent, tool choice gets laser accurate, and a research prompt physically CANNOT see billing tools!

**Sam:** Notice the security upgrade: instead of begging an LLM in English not to touch billing tools, those tools physically do not exist in the specialist's tool list!

**Clara:** Look at the speed win too! Loading one hundred twenty MCP tool definitions burns over fifteen thousand input tokens before the user even types hello. Mounting just six scoped tools cuts input tokens and slashes response time in half!

### Act 3: Five Rules For Clean Remote MCP Bridges

**Sam:** Now suppose we connect directly to a remote Streamable HTTP MCP server without a giant framework. What production guards did Shubham Saboo's Remote MCP Bridge bake in?

**Clara:** Five crisp engineering habits! First, always paginate list-tools because large MCP servers split catalogs across pages. Second, enforce an explicit tools allowlist so you expose three approved actions instead of forty. Third, truncate oversized tool responses into bounded model-safe payloads so one giant JSON dump never blows your context window!

**Clara:** Fourth, set a hard per-turn tool-call budget so a confused agent cannot loop forever, plus a keyless list-tools mode for offline debugging. Fifth, just like his Browser MCP Agent, ALWAYS separate secrets in a gitignored secrets YAML from server topology in config YAML!

**Sam:** And if a specialist needs live browser automation like Shubham Saboo's Browser MCP Agent, pin Playwright. Node versions explicitly in Docker and isolate that browser inside a locked container with zero access to internal intranet cookies!

### Act 4: AI Default Trap vs. Scoped & Bounded MCP

**Sam:** A keyless discovery flag lets security teams inspect every exact MCP tool schema a service exposes during CI without needing live LLM API keys!

**Clara:** Scoping tools shrinks what an agent can see. Now we still need a hard policy guard around what an agent can DO when it calls an allowed tool!

**Sam:** When an agent hits its five-call per-turn tool budget, halt cleanly and explain what it checked so far. Never let an infinite retry loop drain API quotas while the user stares at a spinner! Review your MCP tool allowlist once a quarter with InfoSec so unused permissions drop off before they turn into attack surface.

### Act 5: Route Narrow, Allowlist Tools, And Bound Every Loop

**Sam:** Route intent before mounting MCP servers, allowlist exact tools, bound outputs and call budgets, and keep secrets out of config files.

**Clara:** Phase One is complete! Next in Episode Seven, we open Phase Two with Declarative YAML Policy Wrappers that intercept every dangerous tool call before it fires!
