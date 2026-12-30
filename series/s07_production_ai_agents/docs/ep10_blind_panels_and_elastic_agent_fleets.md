# S07 Ep 10: Multi-Agent Topologies: Blind Panels & Elastic Fleets

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 2 · Governance, Voice, GenUI & Fleets)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A Risk team feeds one LLM's vendor review straight into a second LLM to 'double check it'; the second model blindly agrees with the first model's mistake, while 100 idle employee agents burn compute overnight.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders chain two LLMs sequentially so the second anchors on the first model's error, or reserve one dedicated always-on worker VM per stateful agent even though agents sit idle 90% of wall-clock time.
- **Production Rule:** For critical reviews, run 3 vendors blindly in parallel in Round 1 and strip model identities during Round 2 debate (UPHOLD/REJECT/CONCEDE/MISSED); for large fleets of idle stateful agents, snapshot sandbox filesystems and conversations on pause so compute scales with active concurrency, not total agent count.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Match our multi-agent workflow to the right topology: (1) Blind 3-vendor Panel + Anonymized Round 2 Debate (UPHOLD/REJECT/CONCEDE/MISSED) for high-stakes reviews, (2) Role-Specialized fast-extraction plus strong-synthesis pipeline with typed handoffs, or (3) Elastic Snapshot Actor Fleet multiplexing idle agents onto fewer active workers.
```

### Architecture / InfoSec Review Question

> Why are you running multiple agents here, how do you prevent reviewer anchoring bias across models, and do idle stateful agents consume dedicated server compute overnight?

### Drop-In `AGENTS.md` Rule

- **S07-10:** Only add multi-agent complexity when justified by blind-spot elimination, role specialization, or elasticity: run critical multi-model reviews blindly in parallel before anonymized debate, route extraction vs synthesis to fast vs strong models, and snapshot idle stateful actors onto shared worker pools.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [llm_panel_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/llm_panel_agent_team) — Parallel 3-vendor blind Round 1 + anonymized Round 2 debate (UPHOLD/REJECT/CONCEDE/MISSED)
- [agent_substrate_fleet](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_substrate_fleet) — Multiplexing 100 stateful idle agents onto 20 workers via pause snapshots and resume restore
- [ai_vc_due_diligence_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_vc_due_diligence_agent_team) — Role-specialized fast/strong model pipelines with typed stage handoffs
- [ai_legal_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_legal_agent_team) — Human final decision gate + local Ollama option for sensitive corporate documents

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The Rubber-Stamp Reviewer & The 100 Idle Agent Servers

**Sam:** Teams reach for multi-agent teams for two huge reasons: higher accuracy on risky reviews, and running dozens of dedicated personal assistants! Yet two traps wreck both. First, if Agent Two reads Agent One's draft before thinking, it turns into a polite rubber stamp and misses the exact same defect! Second, keeping one hundred stateful employee agents warm burns five times too much cloud compute!

**Clara:** Shubham Saboo's Multi-Agent Apps collection inside Awesome LLM Apps demonstrates four crystal-clear production topologies that fix both traps! Let us start with the sharpest accuracy pattern: the Blind Panel!

**Sam:** How does his LLM Panel Agent Team get real cross-examination instead of polite agreement?

### Act 2: Blind Panel + Anonymized Round 2 Debate

**Clara:** In Round One, you send the exact same security spec or contract in parallel to three different model vendors with ZERO visibility into each other! In Round Two, deterministic code strips all vendor names so Reviewer A cannot defer to a famous model name. Forces every model to label every conflicting finding as UPHOLD, REJECT, CONCEDE, or MISSED!

**Sam:** That beats naive two-out-of-three voting hands down! Even if ONE sharp model spots a subtle SQL injection bug, the other two models see the concrete proof in Round Two and explicitly concede!

**Clara:** Think of M and A contract red-flagging, security architecture reviews, or clinical policy checks! One model might gloss over a subtle indemnification loophole. Running three blind reviewers followed by anonymized cross-examination surfaces defects that actually survive tough scrutiny.

### Act 3: Elastic Snapshot Fleets & Fast/Strong Pipelines

**Sam:** Now flip to compute cost! Suppose one hundred employees each have a stateful coding or research agent running throughout the week. How does Agent Substrate Fleet avoid paying for one hundred live containers?

**Clara:** Agents spend most wall-clock time sitting idle waiting on humans or slow APIs! Agent Substrate Fleet multiplexes one hundred stateful agents onto twenty shared workers. Whenever an agent pauses, code snapshots its sandbox filesystem and conversation state to storage, and restores it onto ANY free worker the instant work resumes. Compute scales with ACTIVE concurrency, not total agent count!

**Clara:** And for sequential pipelines like VC Due Diligence or Legal Review in Awesome LLM Apps. Pair cheap fast models like Gemini Flash for extraction with stronger models strictly for final synthesis. Keeping a human decision gate plus a local Ollama option for sensitive documents!

**Sam:** Look at Shubham Saboo's Recruitment and Legal Agent Teams too! Agents extract facts, score rubrics, and draft crisp comparisons, while humans keep 100 percent authority over every interview invite, rejection, or legal sign-off. Liability boundaries stay crystal clear!

### Act 4: AI Default Trap vs. Purpose-Built Multi-Agent Topologies

**Sam:** Remember our narrow-first rule: a three-vendor blind debate triples model calls. Reserve it for high-stakes reviews like security audits, M and A due diligence, or executive risk checks where missing one flaw is expensive!

**Clara:** Give every agent stage one crisp typed JSON handoff contract so you can test each stage independently instead of debugging one giant mystery chat log! Start every multi-agent design by writing down the exact single-agent failure that proves you need a second agent. Keep handoffs small, typed, and easy to replay offline.

### Act 5: Debate Blindly For Precision, Snapshot Idle Fleets For Cost

**Sam:** Run critical reviewers blindly in parallel before anonymized concede-or-uphold debate, split extraction from synthesis, and snapshot idle agents onto elastic worker pools.

**Clara:** Next in Episode Eleven: packaging reusable team workflows as Agent Skills and Plugins, protected by the Five-Tier Eval Pyramid!
