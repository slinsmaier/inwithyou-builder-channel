# S09 Ep 12: Defending a Generative UI & Code-Running App Builder at AppSec Review

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Glass Chemistry Hood With Remote Robotic Gloves  
> **Target Runtime:** ~6.2 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Sam pitches DashForge, an internal Generative UI workspace where Ops managers prompt live interactive charts and custom micro-apps. Playing Principal AppSec Architect, Clara audits six security traps distilled from Shubham Saboo's awesome-llm-apps (executing generated code on the host server, missing BUILDER_ACCESS_TOKEN & quota caps, raw dangerouslySetInnerHTML XSS, generating arbitrary code where shared AG-UI state suffices, mutating user docs unasked, and missing sandbox escape tests), issues a Hold, and clears Pass Two.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run LLM-generated JavaScript or Python directly on their Node/Python web host, inject generated HTML via dangerouslySetInnerHTML without CSP or iframe sandboxing, skip sandbox auth tokens, and silently overwrite user canvases.
- **Production Rule:** Layer Generative UI strictly by blast radius: use Shared-State AG-UI/CopilotKit over pre-built React components for 80% of boards, mount server-owned MCP Apps (SEP-1865) inside sandboxed iframes with strict CSP, execute any custom generated code strictly inside ephemeral E2B sandboxes behind BUILDER_ACCESS_TOKEN + zero VPC egress, and require explicit clicks before mutating user work.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit our Generative UI workspace like a Principal AppSec Architect using patterns from Shubhamsaboo/awesome-llm-apps: (1) eliminate host-side eval/exec in favor of isolated E2B sandboxes with zero internal network routes, (2) require BUILDER_ACCESS_TOKEN + per-user VM quotas, (3) eliminate dangerouslySetInnerHTML XSS using sandboxed SEP-1865 iframes + strict CSP, (4) downgrade routine dashboard widgets to safe Shared-State AG-UI components, and (5) enforce click-to-apply mutations.
```

### Architecture / InfoSec Review Question

> If an attacker tricks the LLM into generating a snippet that reads process.env or calls our internal metadata IP 169.254.169.254, what VM and browser boundary physically stops data exfiltration?

### Drop-In `AGENTS.md` Rule

- **S09-12:** Never execute LLM-generated code on a production host or inject raw HTML into the parent DOM: use pre-built Shared-State AG-UI components first, isolate custom widgets in sandboxed CSP iframes, run generated code strictly inside E2B micro-VMs behind server access tokens with zero VPC egress, and require explicit user clicks to mutate saved work.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai-dashboard-canvas-agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-dashboard-canvas-agent) — Shared-state Next.js + CopilotKit / AG-UI canvas requiring zero untrusted code execution
- [mcp-apps-generative-ui-showcase](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/mcp-apps-generative-ui-showcase) — MCP Apps (SEP-1865) sandboxed iframe widgets communicating strictly via postMessage
- [ai-mcp-app-builder](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/generative_ui_agents/ai-mcp-app-builder) — Isolated E2B sandbox execution gated behind BUILDER_ACCESS_TOKEN
- [needle](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_llm_apps/needle) — Highlight-first semantic assistant that never mutates user documents without explicit clicks

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Opens: The DashForge Live Prompt-To-App Pitch

**Clara:** Welcome back to The ARB Room, Episode Twelve! Today we stress-test one of the fastest-growing patterns in modern apps: Generative UI and live prompt-to-app builders! Every security pattern we test today draws straight from Shubham Saboo's Generative UI showcase inside Awesome LLM Apps on GitHub. Sam is pitching DashForge; I am Principal AppSec Architect.

**Sam:** Thanks Clara! Operations managers are tired of waiting weeks for custom charts! In DashForge, they type 'plot warehouse backlog by region and build a shift calculator. ' Our LLM generates Python data transforms and custom HTML/JavaScript widgets on the fly, runs them on our backend server. Renders live charts right inside the browser!

**Clara:** Awesome productivity vision, Sam! Picture our mental model: A Reinforced Glass Chemistry Hood With Remote Robotic Gloves! Untrusted AI-generated code IS an unverified chemical reaction! You NEVER mix it on your kitchen counter next to production credentials. Let us audit six security cracks in Pass One!

### Act 2: Traps 1 & 2: Host-Side Code Execution & Missing Sandbox Access Token

**Clara:** Blocker One is instant remote code execution! Running LLM-generated Python or Node directly on your production web server lets ONE prompt-injected CSV tell Python to print process dot env. Steal your Postgres password, or query the cloud metadata IP 169. 254. 169. 254! And Blocker Two: your builder endpoint lacks a server access token and per-user VM cap, letting one runaway loop burn thousands of compute dollars!

**Sam:** Copy straight from Shubham Saboo's AI MCP App Builder! Fix One: ZERO host-side code execution! Spin up ephemeral isolated E2B cloud sandboxes with sixty-second idle timeouts, zero access to our internal corporate VPC, and zero production secrets mounted! Fix Two: gate every sandbox spawn behind BUILDER_ACCESS_TOKEN verified from Okta SSO plus a hard cap of five sandboxes per user per hour!

### Act 3: Trap 3: Raw dangerouslySetInnerHTML XSS Inside The Parent Page

**Clara:** Blocker Three sits inside the browser! DashForge renders AI-generated HTML and JavaScript directly inside the main React page using dangerouslySetInnerHTML! That means generated JavaScript shares your app's exact browser origin and can silently call authenticated corporate APIs using the manager's live session!

**Sam:** Fix Three straight from Shubham Saboo's MCP Apps Showcase! NEVER inject generated HTML into the parent page! Mount every custom widget inside a tightly SANDBOXED iframe with unique origin isolation, strict Content-Security-Policy headers blocking outbound beacons. Typed JSON-RPC postMessage communication only!

**Clara:** Validate every single postMessage payload coming out of a sandboxed MCP App iframe against a strict action allowlist! Never let an iframe trigger arbitrary backend mutations outside its approved widget contract.

### Act 4: Traps 4 & 5: Generating Code For Routine Charts & Silent Edits

**Clara:** Blockers Four and Five! Why are you generating raw React code at all for eighty percent of routine bar charts, KPI cards, and kanban boards?! Plus, when a manager asks DashForge to tweak an executive board report, your agent immediately overwrites their saved layout without asking!

**Sam:** Fix Four straight from AI Dashboard Canvas Agent. Handle eighty percent of standard charts and boards using pre-built audited React components synced over ONE shared CopilotKit. AG-UI state object with ZERO arbitrary code execution! Reserve E2B sandboxes strictly for advanced custom calculators! Fix Five from Needle: preview and highlight proposed edits first, and NEVER mutate a user's saved report without an explicit Apply click!

### Act 5: Trap 6: Missing Sandbox Escape & CSP Verification Tests

**Clara:** Final blocker! Before AppSec signs off on ANY sandboxed code runner, prove your chemistry glass does not crack! Add three automated red-team tests in CI: a malicious snippet trying to read host secrets or 169. 254. 169. 254 fails inside E2B, an XSS script inside a widget iframe cannot reach parent DOM or APIs. An unauthenticated request without BUILDER_ACCESS_TOKEN returns 401!

**Sam:** All three red-team tests go straight into GitHub Actions so nobody ever accidentally weakens our CSP header or sandbox egress rules later!

### Act 6: Pass One Verdict: Conditional Hold Pending Glass-Hood Isolation

**Clara:** Pass One verdict: CONDITIONAL HOLD! Move standard dashboards to Shared-State AG-UI, lock custom widgets into sandboxed CSP iframes. Run generated code strictly in E2B sandboxes behind BUILDER_ACCESS_TOKEN, add click-to-apply mutations. Bring green red-team CI proofs to Pass Two!

**Sam:** Moving eighty percent of charts to Shared-State AG-UI actually makes DashForge three times faster AND cuts sandbox costs by eighty percent! See you at Pass Two!

### Act 7: Pass Two Return: Shared State, Sandboxed Iframes & E2B Proofs Green

**Sam:** Welcome to Pass Two, Clara! Host-side eval and dangerouslySetInnerHTML are 100 percent deleted from the codebase! Eighty percent of DashForge charts now run through pre-built React components over ONE shared AG-UI state stream. Custom MCP App widgets mount strictly inside sandboxed CSP iframes!

**Sam:** Advanced calculators execute strictly inside ephemeral E2B micro-VMs gated by BUILDER_ACCESS_TOKEN. Capped at five runs per hour with zero corporate VPC routes! Our automated red-team suite verified metadata-IP probes blocked, iframe XSS blocked, and zero silent overwrites without explicit Apply clicks!

**Clara:** Chemistry glass sealed, robotic gloves responsive, and eighty percent of traffic needs zero code generation at all! Pass Two verdict: APPROVED FOR PRODUCTION!

### Act 8: Pass Two Approved: Rich Generative UI With Zero Host Exposure

**Sam:** Shared-state AG-UI first, sandboxed CSP iframes second, isolated E2B sandboxes behind access tokens third, and explicit click-to-apply mutations! Huge credit again to Shubham Saboo and Awesome LLM Apps on GitHub.

**Clara:** Grab our Episode Twelve GenUI AppSec Checklist! Next in Episode Thirteen: defending a Multi-Agent M and A Due Diligence Team before General Counsel and the Investment Committee!
