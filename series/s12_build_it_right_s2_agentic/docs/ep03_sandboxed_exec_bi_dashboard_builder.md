# S12 Ep 03: Blueprint 19: Sandboxed Executive Dashboard & Generative UI Canvas

> **Series:** Build It Right S2: Agentic & Vertical AI Apps (Season 2 · Generative UI & Sandboxed Execution)  
> **Mental Model:** Architects Co-Drawing on a Glass Whiteboard Behind an Armored Sandbox Wall  
> **Target Runtime:** ~8.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Executives hate waiting three weeks for BI analysts to modify a chart filter, yet letting an LLM generate and execute arbitrary Python/JS visualization code on your host server is an instant Remote Code Execution (RCE) disaster. Inspired by Shubham Saboo's awesome-llm-apps (`ai-dashboard-canvas-agent`, `mcp-apps-generative-ui-showcase`, and `ai-mcp-app-builder`), Clara and Sam build a safe co-edited Generative UI Executive Canvas.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Rendering LLM-generated HTML via `dangerouslySetInnerHTML` in the main authenticated browser origin or running AI-written Python/JS chart scripts directly on the Node/FastAPI host server.
- **Production Rule:** Use a 3-Tier Generative UI Safety Ladder: (1) default 85% of charts to Shared-State AG-UI / CopilotKit typed JSON tiles rendered by vetted React components, (2) mount tool-owned rich widgets via MCP Apps (`SEP-1865`) inside origin-isolated sandboxed iframes (`sandbox='allow-scripts'`, zero `allow-same-origin` cookie access), and (3) run ad-hoc generated Python/JS strictly inside ephemeral E2B micro-VM sandboxes with zero prod network egress and read-only semantic SQL data.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Architect our Executive BI Generative UI Canvas using the 3-tier patterns from Shubhamsaboo/awesome-llm-apps: (1) Next.js + CopilotKit AG-UI shared state synchronized with a Python ADK agent over vetted typed chart specs, (2) read-only semantic warehouse SQL role with row-level tenant filtering, (3) MCP Apps SEP-1865 sandboxed iframes for custom tool widgets, and (4) ephemeral E2B micro-VM execution gated by server auth for custom generated analysis code (never exec on host).
```

### Architecture / InfoSec Review Question

> If an executive asks our BI copilot to run custom Python analysis or render a bespoke interactive widget, what guarantees generated code can never read host environment variables, steal session cookies, or mutate warehouse tables?

### Drop-In `AGENTS.md` Rule

- **S12-03:** Never execute LLM-generated code on your app server or inject raw AI HTML into your authenticated DOM. Prefer typed AG-UI shared state, isolate custom widgets in cookie-less MCP Apps iframes, and run dynamic scripts strictly inside ephemeral E2B sandboxes.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai-dashboard-canvas-agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-dashboard-canvas-agent) — Shared-state Next.js + CopilotKit / AG-UI canvas where human clicks and Python ADK agent calls mutate one unified state object
- [mcp-apps-generative-ui-showcase](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/mcp-apps-generative-ui-showcase) — MCP Apps extension (SEP-1865) mounting tool-owned interactive HTML/JS widgets inside sandboxed chat iframes over postMessage
- [ai-mcp-app-builder](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-mcp-app-builder) — Executing LLM-generated custom charts/apps strictly inside ephemeral E2B sandboxes behind a server access token gate

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Napkin Request: Killing the 3-Week BI Dashboard Ticket Queue

**Clara:** Welcome to Episode Three of Build It Right Season Two! Today we build Blueprint Nineteen: a Sandboxed Executive Dashboard and Generative UI Canvas! This architecture synthesizes three standout projects from Shubham Saboo's open-source `awesome-llm-apps` repository. `ai-dashboard-canvas-agent`, `mcp-apps-generative-ui-showcase`, and `ai-mcp-app-builder`.

**Sam:** Watch every Monday executive staff meeting! The CRO looks at a static Looker chart and asks, 'Can we split EMEA churn by contract size and plot cohort retention side by side? ' That tiny change goes into a three-week BI Jira backlog! So teams try giving executives a chat-to-chart AI tool. InfoSec kills it on Day One because running LLM-generated JavaScript or Python on your server is an instant security breach!

**Clara:** Picture our mental model: Architects Co-Drawing on a Shared Glass Whiteboard Behind an Armored Sandbox Wall! Both the executive's mouse clicks and the AI agent's updates draw onto the EXACT same live canvas simultaneously. While any custom generated code runs inside a disposable concrete bunker that self-destructs after rendering!

### Act 2: Tier 1 (85% of Needs): Shared-State AG-UI Typed Canvas (Zero Raw Code!)

**Clara:** First rule of safe Generative UI: do NOT generate raw HTML or JavaScript when typed JSON specs already work! Following `ai-dashboard-canvas-agent`, our Next. js frontend pairs CopilotKit and the AG-UI protocol with a Python Google ADK backend sharing ONE typed canvas state! When the CRO says 'add an EMEA cohort tile,' the agent outputs structured JSON like `{ chart_type: 'bar', metric: 'net_retention', region: 'EMEA' }`! Pre-vetted React components render it crisply with zero `dangerouslySetInnerHTML` and zero XSS risk!

**Sam:** And because both human clicks and agent edits mutate that EXACT same shared state, when the CRO manually clicks the Q4 dropdown on screen. A compact silent state update keeps the agent synced without triggering an annoying unsolicited monologue!

### Act 3: Tier 2 (Rich Tool Widgets): MCP Apps (SEP-1865) Sandboxed Iframes

**Sam:** What if Supply Chain or Finance needs a rich custom interactive widget, like a live interactive pricing slider or warehouse map. Owned by their own internal MCP server instead of our core frontend repo?

**Clara:** Use Tier Two from `mcp-apps-generative-ui-showcase`: the MCP Apps extension (`SEP-1865`)! The MCP server registers tools linked to a self-contained HTML/JS bundle via `_meta['ui/resourceUri']`. Our chat host mounts that widget strictly inside an origin-isolated sandboxed iframe (`sandbox='allow-scripts'`, NEVER `allow-same-origin`! ), communicating only over strict JSON-RPC `postMessage`! Even a buggy widget can NEVER read corporate session cookies or touch the parent DOM!

### Act 4: Tier 3 (Ad-Hoc Custom Scripts): Ephemeral E2B Micro-VM Sandboxes

**Clara:** Now handle Tier Three: when an analyst asks for a custom statistical Monte Carlo chart that requires executing brand-new LLM-written Python! Iron law from `ai-mcp-app-builder`: NEVER run `exec()` or `eval()` on your own web server! Provision an ephemeral, hardware-isolated E2B micro-VM sandbox per run with ZERO outbound internet access, zero AWS/GCP metadata access, a 20-second hard timeout. An explicit server-side access gate (`BUILDER_ACCESS_TOKEN` plus Okta RBAC)!

**Sam:** Notice how tiny the blast radius stays! We pass ONLY the user's authorized 5,000-row CSV slice into that disposable bunker, collect the output PNG or JSON series, and destroy the micro-VM instantly! Even malicious code inside the bunker finds zero secrets, zero database keys, and zero network doors!

### Act 5: The Data Layer: Read-Only Semantic SQL + Tenant RLS (No Raw Table Soup!)

**Sam:** Wait: even with safe UI sandboxing, how do we stop our BI agent from joining five messy raw tables and inventing a bogus ARR number that disagrees with Finance?

**Clara:** Never point a BI agent at raw messy application tables! Grant the agent a strictly READ-ONLY Postgres or Snowflake role reading ONLY certified semantic views like `mart_certified_arr_daily`! Enforce the executive's exact RLS region permissions automatically. A five-second `statement_timeout`, and a hard ten-thousand-row cap! Display the exact SQL query and timestamp inside a collapsible 'Inspect Lineage' drawer on every tile!

### Act 6: Saving, Sharing & Exporting Boards Without Breaking Permissions

**Sam:** Look at a super sneaky security catch on 'Share Dashboard'! Never save raw row data inside the shared canvas URL! Save ONLY the layout and metric definition in Postgres! When a European manager opens a board created by the Global CFO. The canvas automatically re-runs every tile under the European manager's OWN RLS permissions so they see only EMEA rows!

**Clara:** Tag every AG-UI turn and E2B sandbox second to the user's department cost center with a clean daily sandbox quota so finance dashboards stay pennies per meeting.

### Act 7: Host `eval()` Chaos vs. 3-Tier Sandboxed Executive Canvas

**Sam:** Prove all three tiers in CI: assert zero host `exec()` calls, assert every MCP Apps iframe omits `allow-same-origin`. Test a poisoned SQL injection attempt failing against the read-only role, and verify an E2B script trying to reach `169. 254. 169. 254` or outbound DNS fails completely!

**Clara:** Executives answer live boardroom follow-ups in fifteen seconds instead of three weeks, while InfoSec sleeps soundly knowing every byte stays inside its sandbox!

### Act 8: Blueprint 19 Approved: Typed AG-UI First, Sandboxed Iframes & E2B Only

**Sam:** Render 85% of BI over typed AG-UI shared state, isolate custom widgets in cookie-less MCP Apps iframes. Jail dynamic code in network-less E2B sandboxes inspired by Shubham Saboo's `awesome-llm-apps`, and read only certified RLS views!

**Clara:** Grab our Blueprint Nineteen GenUI Security Spec and `awesome-llm-apps` credit links in the guide! Next in Episode Four, we build a Blind-Panel M&A and Legal Data Room! Three independent AI models review sealed binders blindly and cross-examine every contradiction.
