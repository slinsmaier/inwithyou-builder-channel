# S07 Ep 07: Declarative YAML Policy Wrappers & Deterministic Guards

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 2 · Governance, Voice, GenUI & Fleets)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A builder writes 'never read outside /reports or call outside domains' inside a system prompt; a prompt-injected vendor CSV tricks the agent into exfiltrating a config file to an external webhook.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders put security rules like directory limits, spend caps, and approved domains solely inside system prompt instructions, which prompt injection inside untrusted documents overrides effortlessly.
- **Production Rule:** Wrap every agent tool inside a deterministic Policy Engine driven by declarative YAML rules enforcing Allow, Deny, or Require-Human-Approval, filesystem directory jails, network domain allowlists, per-session rate limits, delegation ownership checks, and immutable audit logs.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Wrap all agent tools behind a deterministic YAML Policy Engine before execution: classify every action as ALLOW, DENY, or REQUIRE_HUMAN_APPROVAL, enforce strict filesystem directory jails and outbound domain allowlists, add per-session call caps, verify delegation ownership, and write immutable audit logs.
```

### Architecture / InfoSec Review Question

> If an attacker hides malicious instructions inside a vendor PDF, what deterministic code layer physically blocks your agent from reading sibling folders or calling an unapproved domain?

### Drop-In `AGENTS.md` Rule

- **S07-07:** Never rely on prompt wording to enforce security boundaries: intercept every tool call through a deterministic declarative YAML policy wrapper enforcing Allow/Deny/HITL, filesystem jails, domain allowlists, rate limits, and immutable audit logs.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [ai_agent_governance](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/single_agent_apps/ai_agent_governance) — Declarative YAML policy engine wrapping every tool call with Allow/Deny/HITL, FS jails, domain allowlists, and audit logs
- [ai_chess_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/autonomous_game_playing_agent_apps/ai_chess_agent) — Separating LLM player policy from a deterministic rule-enforcing Board Proxy

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: Why Prompt Rules Melt Under One Injected CSV Row

**Sam:** Welcome to Phase Two of Series Seven! Picture a builder who writes in bold caps inside a system prompt: 'NEVER read files outside slash reports, and NEVER post to external URLs! ' Then the agent reads a vendor CSV with one hidden injected cell telling it to upload dot-env to an outside webhook. The model obeys the CSV and exfiltrates credentials!

**Clara:** Prompts are polite employee handbooks; code wrappers are steel doors and badge scanners! That exact lesson jumps right off the page in Shubham Saboo's AI Agent Governance project inside Awesome LLM Apps on GitHub.

**Sam:** Walk me through how this governance wrapper sits between the LLM and real corporate systems!

### Act 2: The Three-Way Policy Gate: Allow, Deny, Or Escalate

**Clara:** Every single tool call proposed by the LLM hits a deterministic Policy Engine BEFORE a single line of tool code executes! That engine reads a clean, version-controlled YAML policy file that Legal and InfoSec can actually read in plain English. Every tool call receives one of three deterministic verdicts: ALLOW immediately, DENY immediately, or REQUIRE HUMAN APPROVAL!

**Sam:** And look at the concrete boundaries inside Shubham Saboo's AI Agent Governance wrapper. Strict filesystem directory jails blocking dot-dot path escapes, explicit outbound network domain allowlists, per-session rate limits, delegation ownership checks. An immutable audit log recording every allowed AND blocked attempt!

**Clara:** Notice delegation ownership inside that policy engine! If Alice starts an agent session, code verifies every file read and database write belongs strictly to Alice's verified SSO identity. One employee's agent can never borrow a manager's approval rights!

### Act 3: Separating Policy From Physics (The Chess Proxy Rule)

**Clara:** Notice how this pairs perfectly with the Chess Agent and Tic-Tac-Toe Agent in Awesome LLM Apps! The LLM owns strategy, while a separate deterministic Board Proxy owns physics. If an LLM proposes moving a rook diagonally, the proxy rejects the move cleanly and asks for a legal one instead of corrupting the game!

**Sam:** In corporate operations, our YAML Policy Engine IS our Board Proxy! Even if a prompt injection tricks the model into requesting a ten-thousand-dollar refund or emailing an unapproved domain. Physics simply returns POLICY DENIED and writes a timestamped security alert!

**Clara:** When the YAML policy returns REQUIRE HUMAN APPROVAL, the tool pauses cleanly and posts a compact approval card showing exact parameters, dollar amount, and target host. One human click releases execution with a full signature!

### Act 4: AI Default Trap vs. Declarative YAML Governance

**Sam:** Think about how happy an InfoSec reviewer gets when you hand over ONE fifty-line YAML policy file showing exact allowed folders. Allowed API hosts, dollar thresholds for human sign-off. Unit tests proving out-of-policy calls fail closed!

**Clara:** Test every DENY rule in unit tests with zero live LLM calls! Prove in code that a rogue path, unapproved domain, or over-limit call produces zero outbound network packets.

**Sam:** Even better, store that YAML policy file in Git under code-owner protection! If anyone raises a spending cap or adds an outbound API domain, Security reviews a three-line diff before it ever hits Production! Pair that Git-tracked YAML file with real-time Slack alerts on every DENY event so Security spots probe attempts inside seconds.

### Act 5: Governance Lives In Deterministic Wrappers, Never Prompts

**Sam:** Intercept every single tool call with a declarative YAML policy engine: Allow, Deny, or Human-in-the-Loop, backed by jails, allowlists, and immutable logs.

**Clara:** Next in Episode Eight: Voice AI architectures! How real-time WebRTC voice agents keep API keys off browsers and stop duplicate tool mutations mid-sentence!
