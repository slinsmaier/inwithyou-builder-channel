# S07 Ep 09: Generative UI: Shared State, MCP Apps & E2B Sandboxes

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 2 · Governance, Voice, GenUI & Fleets)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

An Operations team builds an AI dashboard generator that runs LLM-written React and Node code straight on its own host server; one buggy generated script leaks environment secrets and freezes every active session.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders execute LLM-generated UI or app code directly on their production host server, or trap rich workflows like kanban boards and dashboards inside walls of linear chat bubbles.
- **Production Rule:** Choose among three Generative UI architectures: Shared-State AG-UI/CopilotKit canvases co-edited by human and agent, MCP Apps (SEP-1865) sandboxed iframes owned by the tool server, or isolated E2B sandboxes behind a server access token for generated code; never mutate user docs without explicit clicks.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Select the right Generative UI pattern for our app: (1) Shared-State AG-UI/CopilotKit over one typed state object for live co-editing, (2) MCP Apps SEP-1865 sandboxed iframes for server-owned widgets, or (3) isolated E2B sandboxes gated by BUILDER_ACCESS_TOKEN if executing generated code. Never execute LLM-generated code on the host server.
```

### Architecture / InfoSec Review Question

> Where does LLM-generated JavaScript or Python execute at runtime, and what iframe or VM sandbox isolates it from your production credentials and other users?

### Drop-In `AGENTS.md` Rule

- **S07-09:** Never execute LLM-generated UI or app code on the host server: isolate generated code inside E2B sandboxes behind server access tokens, render MCP Apps widgets inside sandboxed iframes, sync co-edited canvases via one shared AG-UI state object, and never mutate user documents without an explicit click.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai-dashboard-canvas-agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-dashboard-canvas-agent) — Shared-state Next.js + CopilotKit / AG-UI frontend synced live with a Python ADK/LangGraph agent
- [mcp-apps-generative-ui-showcase](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/mcp-apps-generative-ui-showcase) — MCP Apps (SEP-1865) rendering tool-owned HTML/JS widgets inside sandboxed chat iframes
- [ai-mcp-app-builder](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-mcp-app-builder) — Isolated E2B sandbox execution gated behind BUILDER_ACCESS_TOKEN
- [needle](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_llm_apps/needle) — Embedded semantic evaluator highlighting passages first without mutating user documents unasked

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The AI Dashboard Builder That Ran Generated Code On Prod

**Sam:** Nobody in Finance or Ops wants to manage a quarterly budget inside endless text chat bubbles! Teams want live kanban cards, interactive charts, and generated micro-apps. Yet last month an Ops builder let an LLM write and run live dashboard code straight on their main web server. One bad script dumped environment variables and froze every user!

**Clara:** Shubham Saboo's Generative UI Agents showcase inside Awesome LLM Apps solves this cleanly with THREE distinct front-end architectures! Picking the right tier keeps user experience magical AND keeps InfoSec completely calm.

**Sam:** Walk me through all three Generative UI patterns on our analyst floor! When do we share state, when do we embed iframes, and when do we spin up sandboxes?

### Act 2: Tier 1 & Tier 2: Shared-State Canvases & MCP Apps Iframes

**Clara:** Pattern One is Shared-State Generative UI, seen in Shubham Saboo's AI Dashboard Canvas Agent and Deep Research Agent! A Next. js front end talks over AG-UI and CopilotKit to a Python ADK or LangGraph agent. Both user clicks AND agent tool calls mutate ONE typed state object, updating kanban cards, chart tiles, and research steps live with zero untrusted code execution!

**Sam:** Pattern Two is the MCP Apps extension in his MCP Apps Showcase! Here, the MCP tool server ships its own HTML and JavaScript widget, and the chat host mounts it inside a tightly SANDBOXED iframe talking over postMessage. The server owns widget logic, while the host enforces strict browser isolation!

**Clara:** Notice why Shared-State canvases feel so responsive! When a manager drags a budget card manually, the Python agent sees that exact change immediately through the single shared state stream. Zero stale chat history, zero fighting over the mouse!

### Act 3: Tier 3: E2B Sandboxes & Never Mutating User Docs Unasked

**Clara:** Pattern Three is a full Code and App Builder like Shubham Saboo's AI MCP App Builder! Here is the non-negotiable law: NEVER execute LLM-generated code on your host server! Provision an ephemeral isolated E2B cloud sandbox for every run, and gate every builder endpoint behind a server access token so strangers cannot burn your sandbox budget!

**Sam:** And if you embed an AI writing or review helper inside an existing document tool, steal the UX rule from Shubham Saboo's Needle and Ripple micro-apps. Wait for a typing pause, highlight affected passages FIRST, stream suggested fixes, and NEVER silently overwrite a user's document without an explicit click!

**Clara:** Remember that isolated sandboxes still cost real compute per minute! Put a server access token plus per-user rate limits in front of your E2B builder. That stops anonymous bots from spinning up five hundred micro-VMs and torching your quota.

### Act 4: AI Default Trap vs. Isolated Generative UI

**Clara:** Eighty percent of corporate apps never need arbitrary code generation! Pre-built React components wired to ONE shared AG-UI state object give executives gorgeous interactive dashboards with zero sandbox overhead.

**Sam:** Shared state for fixed widgets, sandboxed iframes for MCP Apps, and E2B micro-VMs whenever code is generated on the fly. InfoSec understands that ladder instantly! Keep every E2B sandbox strictly ephemeral with short idle timeouts, zero inbound SSH, and zero access to internal corporate subnets or databases.

### Act 5: Rich Interactive Surfaces Without Host Exposure

**Sam:** Share one typed state object for co-edited boards, isolate MCP Apps in iframes, run generated code strictly in E2B sandboxes, and never mutate user text unasked.

**Clara:** Next in Episode Ten: Multi-Agent Topologies! How blind multi-model debate eliminates single-model blind spots, and how Elastic Snapshot Fleets pack one hundred idle agents onto twenty workers!
