# S07 Ep 02: Dual-Surface Always-On Agents: Zero-Token Cron & Safe Chat

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 1 · Routing, Grounding & Verification)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A Product Ops team wires a scheduled LLM agent to wake up at 6 AM, scrape release notes, and email 400 customers; on week two it misreads 'no breaking changes' and blasts a false outage alert.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders run an LLM inside a cron loop with direct email or Slack send tools, burning recurring tokens, hallucinating links, and risking accidental customer blasts during preview chats.
- **Production Rule:** Adopt the Dual-Surface pattern: keep the LLM strictly on the interactive read-only chat surface, run a deterministic Python pipeline on the scheduled HTTP endpoint, lock outbound sends behind two gates (dry_run=false plus server credentials) and constant-time X-Trigger-Key auth, and filter negated phrases.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Architect our always-on briefing as a Dual-Surface system: an interactive read-only chat agent with zero send-email tools, plus a deterministic cron endpoint authenticated via constant-time X-Trigger-Key, server-owned config paths, two-gate dry_run=false delivery, and unit tests for negated phrases and no_false_delivery.
```

### Architecture / InfoSec Review Question

> Can an interactive chat user trick your briefing agent into emailing external customers, and how do you guarantee scheduled jobs cannot be triggered without server authentication?

### Drop-In `AGENTS.md` Rule

- **S07-02:** Separate observation from delivery on always-on agents: run deterministic code on cron with zero LLM token spend, strip send tools from interactive chat, enforce X-Trigger-Key via compare_digest, and require both dry_run=false and server credentials before sending.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [release_radar_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/always_on_agents/release_radar_agent) — Dual-surface ADK chat + deterministic FastAPI cron, X-Trigger-Key auth, and negation-aware ranking
- [always_on_hn_briefing_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/always_on_agents/always_on_hn_briefing_agent) — Two-gate delivery safety (dry_run=false + provider creds) and no_false_delivery eval assertions
- [ai_pr_review_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_pr_review_agent_team) — Read-only external permissions and shared verdict store for weekly bot teams

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The 6 AM Automated Alert That Panicked 400 Customers

**Sam:** Every Ops leader wants an always-on agent that wakes up at six in the morning, reads vendor release notes, and emails a crisp digest! So a team puts an LLM on a daily timer with Gmail write access. One Tuesday, a vendor writes 'no breaking changes in this patch. ' The LLM panics, flags a critical break, and blasts four hundred customers!

**Clara:** That exact failure is why Shubham Saboo's Release Radar Agent and Always-On Briefing Agent inside Awesome LLM Apps are gold! Instead of waking up an unpredictable LLM with an email cannon every morning, they use a Dual-Surface Architecture.

**Sam:** Walk me through the two surfaces on our analyst floor! Who handles the morning timer, and who talks to humans?

### Act 2: Dual-Surface Design: Interactive Chat vs. Deterministic Cron

**Clara:** At the center sits ONE deterministic Python core pipeline using plain standard library code. Surface One is the interactive chat agent, where humans ask questions and preview drafts using read-only tools. Surface Two is a FastAPI scheduler endpoint that calls that deterministic core directly on cron. Result: ZERO cron token spend, zero hallucinated URLs, and 100 percent repeatable unit tests!

**Sam:** And inside Release Radar's deterministic ranker, plain code explicitly strips negated phrases like 'non-breaking'. 'no breaking changes,' and checks whether a warning applies to the current version instead of an old footnote!

**Clara:** Only when scheduled work truly requires diagnosis, like Shubham Saboo's weekly PR Review Agent Team cloning branches and debugging failed tests, do you put LLMs on a schedule. Even then, keep external permissions strictly read-only so bots write into a shared verdict store instead of spamming GitHub comments!

**Sam:** Think about reliability at six in the morning! Model APIs occasionally slow down or change formatting. Because your scheduled digest runs pure standard library code, your morning email lands on time without flaky model timeouts or 3 AM pages.

### Act 3: Four Non-Negotiable Safety Locks On Scheduled Delivery

**Sam:** How do we lock down outbound email so neither a stray chat prompt nor a rogue HTTP call ever fires a live broadcast accidentally?

**Clara:** Four mechanical locks! First, strip every send-email tool out of the interactive chat agent and assert a no-false-delivery test in CI. Second, require TWO gates before sending: explicit dry-run equals false in the payload AND live provider credentials in server environment variables.

**Clara:** Third, check a secret X-Trigger-Key header using constant-time compare-digest on any live call, and freeze those boolean flags before dispatching to a worker thread. Fourth, read manifest file paths strictly from server environment variables, NEVER from an incoming HTTP request body!

### Act 4: AI Default Trap vs. Dual-Surface Always-On Safety

**Sam:** Think about testing this before launch! Because the core pipeline is deterministic Python, we can patch outbound HTTP calls. Prove offline with zero API keys that dry-run mode or a missing trigger key sends zero emails.

**Clara:** InfoSec signs off on Dual-Surface designs in ten minutes because observation and delivery never share the same trigger!

**Clara:** Keep your monitored vendor list inside a version-controlled Git manifest! Every time Procurement adds a new SaaS vendor, they open a tiny Pull Request. You get a clean audit trail with zero dynamic file paths accepted over HTTP.

### Act 5: Keep Cron Boring, Free, And Two-Gate Locked

**Sam:** Put the LLM on read-only human chat, run deterministic code on cron, and keep every outbound send behind two gates plus server auth.

**Clara:** Next in Episode Three: climbing the eight-stage RAG ladder and forcing models to cite verbatim chunks or say 'I do not know'!
