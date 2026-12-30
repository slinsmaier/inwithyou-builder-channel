# S09 Ep 07: Defending a Live Voice + Multi-MCP Agent at Architecture Review

> **Series:** The ARB Room: Mock InfoSec & Architecture Reviews (Season 1 · Boardroom Stress-Tests)  
> **Mental Model:** The Live Air-Traffic Radio Inside A Locked Vault  
> **Target Runtime:** ~8.3 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

Sam walks into Architecture Review pitching FieldVoice, a real-time WebRTC voice copilot connected to six corporate MCP servers for field technicians. Playing Principal AI Security Architect, Clara stress-tests the pitch against six production invariants from Shubham Saboo's awesome-llm-apps (browser API key leaks, 120-tool mega-agent blast radius, duplicate live voice mutations, prompt-only security, unverified invoice numbers, and zero offline tests), issues a Conditional Hold, and approves a hardened Pass Two.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders ship voice-plus-MCP prototypes with raw API keys in browser JS, 6 MCP servers plugged into one mega-agent, unguarded duplicate live tool calls, prompt-only safety rules, unverified financial quotes, and zero offline tests.
- **Production Rule:** Pass ARB cleanly by fixing all six invariants: mint short-lived ephemeral interaction tokens server-side, route intent into least-privilege per-role MCP specialists with --tools allowlists and call budgets, expose <= 6 coarse tools with 6s per-turn deduplication, enforce declarative YAML Allow/Deny/HITL tool governance, run deterministic post-generation numeric verification, and verify all 5 offline/refusal/dry-run test layers.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Stress-test our live voice + MCP agent like a Principal AI Security Architect against six production traps from Shubhamsaboo/awesome-llm-apps: (1) browser API key exposure vs server-minted ephemeral tokens, (2) single all-MCP mega-agent vs scoped intent router + call budget, (3) duplicate live voice mutations vs 6s dedup + coarse tools, (4) prompt-only rules vs declarative YAML policy wrapper, (5) unverified financial quotes vs deterministic post-verifier, and (6) missing offline refusal and side-effect tests.
```

### Architecture / InfoSec Review Question

> Where are your model API keys stored during a browser voice call, how do you stop a live voice barge-in from firing duplicate refund or dispatch mutations, and what deterministic code enforces tool permissions outside the prompt?

### Drop-In `AGENTS.md` Rule

- **S09-07:** Never take a live Voice + MCP agent to ARB with browser API keys, an all-MCP mega-agent, un-deduped voice mutations, or prompt-only safety: require server-minted ephemeral tokens, least-privilege MCP routing, 6s tool dedup, YAML policy wrappers, deterministic claim verification, and offline refusal tests.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [excaliflow_live](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/voice_ai_agents/excaliflow_live) — Server-minted ephemeral tokens, 6s per-turn tool deduplication, coarse tools, and silent state grounding
- [multi_mcp_agent_router](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/multi_mcp_agent_router) — Intent router isolating least-privilege MCP servers per specialist role
- [openai_remote_mcp_bridge](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/mcp_ai_agents/openai_remote_mcp_bridge) — --tools allowlisting, list_tools pagination, bounded outputs, and per-turn tool-call budgets
- [ai_agent_governance](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/ai_agent_governance) — Declarative YAML policy wrapper enforcing Allow/Deny/HITL, FS jails, domain allowlists, and audit logs
- [financial_claim_verifier](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/rag_tutorials/financial_claim_verifier) — Post-generation deterministic numeric verifier catching wrong columns and miscalculated quotes

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Pass One Opens: The Flashy FieldVoice Live Copilot Pitch

**Clara:** Welcome back to The ARB Room, Episode Seven! Today we stress-test the hottest and riskiest AI build hitting corporate review boards: a live real-time Voice Copilot wired to multiple MCP tool servers. Every single security check in today's review comes straight from battle-tested patterns in Shubham Saboo's Awesome LLM Apps repo on GitHub. Sam is our Field Ops builder; I am Principal AI Security Architect.

**Sam:** Thanks Clara! Our two hundred HVAC field technicians work on rooftops with both hands full! FieldVoice runs right inside their tablet browser using live Gemini WebRTC audio. Technicians speak naturally, look up equipment manuals, quote replacement part prices, create Jira repair tickets, and trigger customer billing credits through six corporate MCP servers. The live demo blew executives away!

**Clara:** Great user value, Sam! Picture our mental model for this review: A Live Air-Traffic Radio Inside A Locked Vault. Voice feels effortless, yet one open microphone connected straight to six production systems can leak secrets or trigger rogue actions in two seconds. Let us inspect six exact surfaces in your Pass One design!

### Act 2: Trap 1: Raw Model API Key Shipped Inside Browser JavaScript

**Clara:** Question One: how does the tablet browser authenticate to Gemini Live over WebRTC? I noticed NEXT_PUBLIC_GEMINI_KEY inside your frontend config!

**Sam:** Yeah, we put the key in the browser bundle so WebRTC connected directly without bouncing audio through our backend! We figured it is only used by internal tablets.

**Clara:** Blocker One! Any API key inside frontend JavaScript is a public secret that any lost tablet or browser DevTools tab exposes forever. Copy the exact architecture from Excaliflow Live inside Awesome LLM Apps. Run a thin server endpoint that mints short-lived, interaction-scoped ephemeral tokens, tracks server-minted interaction IDs, and restricts refreshes strictly to known IDs. Audio STILL flows direct browser-to-model over WebRTC, with ZERO long-lived keys on the tablet!

### Act 3: Trap 2: The 120-Tool Mega-Agent With All Six MCP Servers

**Clara:** Question Two: your diagram wires Jira, Equipment Manuals, Inventory, CRM, Email, and Billing MCP servers straight into ONE single agent! That loads over one hundred twenty tool schemas on every spoken turn. Why can a technician asking for a compressor wiring diagram physically invoke a Billing Credit tool?

**Sam:** Honestly, dumping all six MCP servers onto one agent was fastest in our hackathon! Plus our response latency got weirdly sluggish whenever we added another server. What is the clean production pattern?

**Clara:** Blocker Two! Replace the mega-agent with a Least-Privilege Multi-MCP Intent Router from Awesome LLM Apps. Classify intent first into Diagnostics, Dispatch, or Billing, then mount ONLY that lane's allowlisted MCP tools! Plus apply Remote MCP Bridge hygiene: paginate list-tools, enforce an explicit tools allowlist, cap tool response sizes, and enforce a hard per-turn tool-call budget!

### Act 4: Trap 3: Duplicate Live Voice Tool Calls & 40 Micro-Tools

**Clara:** Question Three: rooftop HVAC units are LOUD! When wind noise interrupts a technician mid-sentence saying 'create a dispatch ticket. Order part four-oh-two,' live voice models frequently emit the EXACT same mutating tool call twice in two seconds! What stops FieldVoice from shipping two four-hundred-dollar motors to the same job site?

**Sam:** Oh! That literally happened twice during our pilot test last Thursday and we blamed tablet Wi-Fi! How do we stop duplicate voice tool calls deterministically?

**Clara:** Blocker Three! Three fixes from Excaliflow Live: first, collapse forty micro-tools into five coarse, self-checking tools that return verified post-edit state so voice never narrates imaginary actions. Second, add a six-second per-turn tool deduplication cache inside your tool runner that resets cleanly on barge-in or idle. Third, send silent text state notes when technicians tap parts on screen so voice resolves 'order this one' without triggering unsolicited chatter!

### Act 5: Trap 4: Prompt-Only Security Rules Instead Of YAML Policy Governance

**Clara:** Question Four: your spec says technicians can only issue billing credits under five hundred dollars, and FieldVoice must only query approved vendor manuals. Where is that rule enforced?

**Sam:** Right now we wrote 'NEVER issue a credit over five hundred dollars' in all caps inside the system prompt, and we trusted the model!

**Clara:** Blocker Four! Prompts are advice, NEVER enforcement! Wrap every single tool call inside a deterministic declarative YAML Policy Engine just like AI Agent Governance in Awesome LLM Apps! Every call hits code first: ALLOW read lookups, REQUIRE HUMAN APPROVAL for any credit above two hundred fifty dollars. DENY any credit above five hundred or any unapproved domain, enforce per-session rate limits. Write every attempt to an immutable audit log!

### Act 6: Trap 5 & 6: Unverified Part Pricing Math & Zero Offline Tests

**Clara:** Two final blockers before my Pass One verdict! Blocker Five: when technicians ask for replacement part pricing from a multi-column PDF catalog. What stops the LLM from reading last year's wholesale column and quoting the wrong price aloud? And Blocker Six: can your security and safety tests run offline in CI without burning live Gemini calls?

**Sam:** Both are wide open in Pass One! To fix Blocker Five, we will add typed citation refusal plus a deterministic post-generation numeric verifier modeled on Financial Claim Verifier. Every quoted price and part number matches the current catalog column in Python BEFORE the voice speaks it! And for Blocker Six, we will build an offline deterministic test suite with zero API keys!

### Act 7: Pass One Verdict: Conditional Hold With Six Crisp Remediations

**Clara:** Pass One verdict: CONDITIONAL HOLD! We love the field technician impact, and none of these six fixes require throwing away your app. Come back next week with ephemeral tokens, scoped MCP routing, six-second voice dedup. A declarative YAML policy wrapper, post-generation price verification, and offline refusal plus policy-deny tests!

**Sam:** Crystal clear punch list! Give my team five days to wire all six invariants and run the offline proof suite. See you at Pass Two!

### Act 8: Pass Two Return: Six Invariants Verified & Offline Suite Green

**Sam:** Welcome to Pass Two, Clara! Every single fix is live and green in CI. First, zero keys in the browser bundle: our backend mints short-lived ephemeral WebRTC tokens scoped to server-tracked interaction IDs. Second, our Intent Router isolates Diagnostics, Dispatch, and Billing MCPs with allowlisted tools, bounded outputs, and a hard five-call per-turn budget!

**Sam:** Third, we trimmed forty micro-tools down to five coarse self-checking tools with a six-second dedup guard reset on barge-in. Fourth, every tool call runs through our versioned YAML policy file enforcing HITL above two hundred fifty dollars, hard DENY above five hundred, and immutable audit logs. Fifth, Python audits every quoted price column post-generation! And sixth, all forty-two offline unit, refusal, and policy-deny tests pass in three seconds with ZERO API keys!

**Clara:** Every single blocker closed with verifiable code instead of prompt promises! Plus notice your latency actually DROPPED because scoped MCP schemas and five coarse tools cut prompt overhead in half. Pass Two verdict: APPROVED FOR PRODUCTION PILOT!

### Act 9: Pass Two Approved: Live Voice + MCP Done Right

**Sam:** Walking into ARB with ephemeral tokens, scoped MCP routing, six-second voice dedup, declarative YAML governance. Offline tests turns a scary AI review into a twenty-minute approval! Huge shoutout to Shubham Saboo and the Awesome LLM Apps open-source playbook on GitHub.

**Clara:** Grab our Episode Seven study guide for direct links to all five canonical open-source implementations and our drop-in ARB security prompt! See you in the next review room!
