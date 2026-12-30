# S07 Ep 14: Model Routing: Fast Cheap Models vs. Frontier Reasoning

> **Series:** Production AI & Agentic Systems Deep Dive (Phase 3 · Cost, Observability, Privacy & Launch Gates)  
> **Mental Model:** The Supervised Junior Analyst Floor  
> **Target Runtime:** ~4.0 min
> **Open-Source Reference & Credit:** Distilled from [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) by **Shubham Saboo**

---

## 1. The Workplace Incident

A Customer Ops classifier sends 120,000 simple ticket-tagging requests a month to the priciest frontier reasoning model; the bill hits $9,600 monthly when a fast Flash-tier model gets 99.2% identical accuracy for $180.

## 2. AI Default Trap vs. Production Rule

- **AI Default Trap:** Builders hardcode the single most expensive frontier reasoning model across every task in an app, including intent routing, JSON extraction, and simple support tagging.
- **Production Rule:** Split every AI workflow into explicit model tiers: route high-volume classification, extraction, and intent routing to fast low-cost models (Flash/mini tier), escalate only low-confidence edge cases or complex multi-step synthesis to frontier reasoning models, and prove parity on a Golden Eval Set before switching.

### Copy-Paste Prompt to Probe Your AI Before Generating Code

```text
Audit every LLM call in our codebase and classify each by cognitive difficulty: move simple classification, extraction, and routing calls to our fast low-cost model tier, reserve our frontier reasoning model strictly for complex synthesis or escalated edge cases, expose model IDs via config rather than hardcoded strings, and benchmark both tiers on 50 golden examples.
```

### Architecture / InfoSec Review Question

> Why are high-volume classification and extraction prompts calling a frontier reasoning model, and how do you benchmark accuracy before downgrading a model tier?

### Drop-In `AGENTS.md` Rule

- **S07-14:** Never hardcode one frontier model for every step: route extraction, classification, and intent routing to fast low-cost models, reserve frontier reasoning strictly for complex synthesis or confidence-triggered escalations, and keep model IDs config-driven and eval-verified.

### Open-Source Attribution & Canonical Implementations

Patterns in this episode are adapted from the open-source repository **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** created by **Shubham Saboo**.
- [advisor-orchestrator-worker](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/agent_skills/advisor-orchestrator-worker) — Fast parallel worker fan-out paired with stronger frontier advisor escalation on hard blockers
- [ai_vc_due_diligence_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/advanced_ai_agents/multi_agent_apps/agent_teams/ai_vc_due_diligence_agent_team) — Dedicated fast Flash models for extraction paired with strong Pro models strictly for synthesis

---

## 3. Clean Transcript (Clara & Sam)

### Act 1: The $9,600 Monthly Bill For Sorting Five Support Tags

**Sam:** Our Support Ops team built an AI ticket router that reads incoming customer emails and assigns one of five queue tags: Billing, Login, Bug, Feature, or Security. During prototyping, the builder hardcoded the company's priciest frontier reasoning model. At one hundred twenty thousand tickets a month, the invoice hit nine thousand six hundred dollars!

**Clara:** Picture hiring a senior law firm partner billing nine hundred dollars an hour strictly to sort incoming mail into five plastic trays! When that team benchmarked a fast Flash-tier model on the exact same tickets, accuracy hit ninety-nine point two percent, speed jumped four times faster. The bill fell to one hundred eighty dollars!

**Sam:** How do production systems decide cleanly which calls go to cheap fast models and which earn a frontier reasoning model?

### Act 2: Task-Split Routing & Advisor-Orchestrator-Worker

**Clara:** Look at two clean patterns in Shubham Saboo's Awesome LLM Apps repo: VC Due Diligence Agent Team and Advisor-Orchestrator-Worker! In a pipeline, assign fast cheap models like Gemini Flash to extraction, formatting, OCR cleanup, and intent classification. Reserve strong reasoning models strictly for final executive synthesis, legal trade-off memos, and hard plan review!

**Sam:** And for classification or Q and A, add confidence escalation! Let the fast model handle eighty-five percent of clean routine requests in half a second. Whenever confidence drops below a threshold or two policies conflict, automatically escalate that remaining fifteen percent straight to the frontier advisor!

**Clara:** Notice you do NOT only save ninety percent on tokens! Fast models reply three to five times snappier, which makes live voice, search reranking, and multi-MCP intent routers feel instantaneous to employees!

### Act 3: Keep Model IDs In Config & Prove Parity With Evals

**Sam:** Wait, how do we stop an eager builder from blindly downgrading a tricky legal clause extractor to a tiny model that silently misses liability caps?

**Clara:** NEVER swap a model on gut feeling! Run both models side by side across fifty real golden test cases measuring exact accuracy, refusal rate, and latency. Downgrade ONLY when the fast tier meets your accuracy floor. Keep every model name inside ONE central config file so future upgrades take five minutes instead of hunting across forty files!

**Sam:** Track your escalation percentage every single week! If frontier escalations suddenly jump from fifteen percent to forty percent after a product launch, your fast tier prompt needs fresh examples.

**Clara:** Remember that multi-step pipelines often call models five times per user click. Making four of those five calls cheaper Flash models saves far more than tweaking a single prompt!

### Act 4: AI Default Trap vs. Eval-Backed Model Routing

**Sam:** Centralizing model tiers in config gives you outage resilience too! If one primary model endpoint hits rate limits or degrades during quarter-end close. Ops flips ONE config variable to a pre-tested fallback model in sixty seconds without deploying new code.

**Clara:** Show your FinOps reviewer the exact percentage of calls hitting Fast versus Frontier plus the golden benchmark table, and your budget gets rubber-stamped! Review model pricing tables once a quarter too, because newer fast models routinely match last year's frontier accuracy at one-tenth the cost without changing your architecture. Track cost per thousand routed calls weekly so savings stay real.

### Act 5: Use Fast Models For Volume, Frontier Models For Judgment

**Sam:** Route classification and extraction to fast models, escalate hard judgment to frontier models, keep IDs in config, and prove every switch with golden evals.

**Clara:** Next in Episode Fifteen: Token Budgets, Prompt Caching, and Circuit Breakers that stop a single weekend retry loop from burning five thousand dollars!
